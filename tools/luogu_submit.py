#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""待推队列 → luogu 的低频代提交器（GitHub Actions / 本机运行态共用）。

凭据全部从环境变量读，**绝不写进仓库、绝不打印、绝不硬编码**：
  LUOGU_COOKIE / LUOGU_CSRF / LUOGU_UID / LUOGU_SUBMIT_ENDPOINT / LUOGU_IDE_ENDPOINT

接口适配（对齐真实浏览器请求，非编造内部 API）：
  - 新建文章 POST /article/_newSubmit；编辑文章 POST /article/<lid>/editSubmit
    真实 body 仅 6 字段：title / category / content / solutionFor / status / top
    必带头：x-csrf-token、x-requested-with: XMLHttpRequest、Origin、Referer、Cookie
  - captcha 不属于这个 body；验证码由 GET /lg4/captcha 单独校验（图与会话 Cookie
    绑定、一次性、有时效）。仅服务端返回验证码挑战时才按 --captcha/--apply-captcha
    补入，避免污染编辑接口的真实 body。
  - 提交遇 400 CaptchaChallengeException → 标记「待验证码」并停止，不轰炸重试
  - 不做 OCR 自动破解（可选 --ocr 仅实验，失败回退人工）

本地批量流程（配合 tools/captcha_panel.html）：
  1) --fetch-captcha        批量取图到 outbox/captcha/<条目id>.png
  2) 浏览器打开 captcha_panel.html 选目录、肉眼填、导出 captcha_answers.json
  3) --apply-captcha        读答案清单，批量带 captcha 提交

可选（第 15 条 · 默认关闭）：本人自行把值存进数据库，由 tools/token_store.py
从库补入空键；`LUOGU_TOKEN_STORE` 未开启时本文件行为与原来完全一致。
**库只放值，consent 仍留 Secret，对话不收明文。**

端点**不写死**：洛谷接口会变，按你当前登录后的页面填写到
Settings → Secrets / Variables。留空时只预览，不编造接口、不发请求。

纪律：
  - 只处理 confirmed=true 且未成功的条目（前端由本人显式确认写入）
  - 2.0~3.5s 随机抖动、每 20 次小憩 ~30s、每日 2000 上限
  - 403/429/5xx/「队列堵塞 / Request denied / 降级」→ 立即停止，失败不轰炸重试
  - 未确认 / 无凭据 / 无端点 → 强制 dry-run
"""
# === luogu 分库适配：数据根（sibling luogu-data / LUOGU_DATA）===
import os, sys
_C = os.path.dirname(os.path.abspath(__file__))
while not os.path.isfile(os.path.join(_C, "luogu_data.py")):
    _P = os.path.dirname(_C)
    if _P == _C: break
    _C = _P
if _C not in sys.path: sys.path.insert(0, _C)
from luogu_data import data_root as _dr
import os, sys, json, glob, time, random, hashlib, argparse, urllib.request, urllib.error
from datetime import datetime, timezone

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(_dr(), "site", "data", "outbox")  # 分库
CAP_DIR = os.path.join(OUT, "captcha")
STATE = os.path.join(OUT, "_状态.json")
STOP_MARK = ["队列堵塞", "Request denied", "policy_default_denied", "服务降级", "503", "429"]
# 验证码挑战特征（命中即停，绝不自动绕过）
CAPTCHA_MARK = ["CaptchaChallengeException", "图形验证码错误", "captcha challenge", "errorData"]
# 真实接口参考值（仅文档/取图用，提交端点仍从 Secrets 读，不写死）
CAPTCHA_ENDPOINT_DOC = "https://www.luogu.com.cn/lg4/captcha"
CAPTCHA_ENDPOINT = os.environ.get("LUOGU_CAPTCHA_ENDPOINT", CAPTCHA_ENDPOINT_DOC).strip()

def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")

def log(*a): print("[luogu-submit]", *a, flush=True)

def to_int(v, default=0):
    try: return int(v)
    except (TypeError, ValueError): return default

def load_items(kind):
    items = []
    for p in sorted(glob.glob(os.path.join(OUT, "*.json"))):
        if os.path.basename(p).startswith("_") or "示例" in os.path.basename(p):
            continue
        try: d = json.load(open(p, encoding="utf-8"))
        except Exception: continue
        for raw in (d if isinstance(d, list) else [d]):
            if not isinstance(raw, dict): continue
            if raw.get("confirmed") is not True: continue
            if raw.get("state") in ("已提交", "已推送"): continue
            if kind != "all" and raw.get("kind") != kind: continue
            # 拷贝一份：避免把 _file 等内部字段写回用户文件，也避免改到原数组引用
            it = dict(raw); it["_file"] = p
            items.append(it)
    return items

def load_cookie_pool(path):
    """多账号清单：数组，每项 {name,cookie,csrf,uid}。只返回结构，不打印值。"""
    if not path: return []
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        log("cookie 清单读取失败，回退到环境变量:", type(e).__name__); return []
    arr = d if isinstance(d, list) else [d]
    out = []
    for x in arr:
        if not isinstance(x, dict): continue
        if x.get("cookie"):
            out.append({"name": x.get("name", ""), "cookie": str(x.get("cookie", "")).strip(),
                        "csrf": str(x.get("csrf", "")).strip(), "uid": str(x.get("uid", "")).strip()})
    log(f"cookie 清单载入 {len(out)} 个账号（值不打印）")
    return out

def endpoint_for(it):
    if it.get("kind") == "judge":
        return os.environ.get("LUOGU_IDE_ENDPOINT", "")
    return os.environ.get("LUOGU_SUBMIT_ENDPOINT", "")

def is_article(it):
    """是否走真实文章发布 payload（_newSubmit）。"""
    return it.get("kind") in ("publish_article", "publish") or "title" in it

def build_payload(it, captcha=None):
    """按条目类型生成请求体：文章走真实字段，评论/判题保留旧格式（兼容既有队列）。"""
    if is_article(it):
        body = {
            "title":       str(it.get("title", "")),
            "category":    to_int(it.get("category"), 1),
            "content":     str(it.get("content", it.get("text", ""))),
            "solutionFor": str(it.get("solutionFor", "")),
            "status":      to_int(it.get("status"), 1),
            "top":         to_int(it.get("top"), 2),
        }
    else:
        # 旧格式保留：comment / judge，id 字段必须保留（验证脚本与幂等依赖它）
        body = {k: it.get(k) for k in
                ("kind", "lid", "pid", "text", "code", "lang", "id") if it.get(k) is not None}
    if captcha:
        body["captcha"] = captcha
    return body

def real_submit(it, ep, cookie, csrf, uid, captcha=None):
    body = build_payload(it, captcha)
    data = json.dumps(body, ensure_ascii=False).encode()
    h = {"Content-Type": "application/json; charset=utf-8",
         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0",
         "Referer": "https://www.luogu.com/",
         "Origin": "https://www.luogu.com.cn",
         "Accept": "application/json, text/plain, */*",
         "X-Requested-With": "XMLHttpRequest"}
    if cookie: h["Cookie"] = cookie
    if csrf: h["x-csrf-token"] = csrf
    if uid: h["x-luogu-uid"] = uid
    req = urllib.request.Request(ep, data=data, headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read().decode("utf-8", "replace")
        return r.status, raw[:800]

def fetch_captcha_image(item_id, cookie, csrf, uid):
    """GET /lg4/captcha 取验证码图片，存到 CAP_DIR/<id>.png。需与提交同会话 Cookie。"""
    os.makedirs(CAP_DIR, exist_ok=True)
    ts = int(time.time() * 1000)
    url = f"{CAPTCHA_ENDPOINT}?_t={ts}"
    h = {"User-Agent": "Mozilla/5.0 (local-archive-submit)",
         "Referer": "https://www.luogu.com/"}
    if cookie: h["Cookie"] = cookie
    if csrf: h["x-csrf-token"] = csrf
    if uid: h["x-luogu-uid"] = uid
    req = urllib.request.Request(url, headers=h, method="GET")
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read()
        ctype = r.headers.get("Content-Type", "")
        ext = ".png" if "png" in ctype else ".jpg" if "jpeg" in ctype else ".img"
    safe = "".join(ch for ch in str(item_id) if ch.isalnum() or ch in "-_")[:60] or "captcha"
    path = os.path.join(CAP_DIR, safe + ext)
    with open(path, "wb") as f: f.write(raw)
    return path, len(raw)

def try_ocr(path):
    """实验性 OCR：仅当显式 --ocr 时调用；任何异常都回退 None（交人工）。"""
    try:
        from PIL import Image
        import pytesseract
        txt = pytesseract.image_to_string(Image.open(path), config="--psm 7")
        val = "".join(ch for ch in txt if ch.isalnum()).lower()[:8]
        return val or None
    except Exception:
        return None

def load_answers():
    """读本地面板导出的 captcha_answers.json → {条目id: 验证码}。"""
    p = os.path.join(CAP_DIR, "captcha_answers.json")
    try:
        d = json.load(open(p, encoding="utf-8"))
        ans = d.get("答案", d) if isinstance(d, dict) else {}
        return {str(k): str(v) for k, v in ans.items() if v} if isinstance(ans, dict) else {}
    except Exception:
        return {}

def write_back(it, state):
    """回写原条目状态（不含凭据）。"""
    try:
        src = it["_file"]
        obj = json.load(open(src, encoding="utf-8"))
        arr = obj if isinstance(obj, list) else [obj]
        for x in arr:
            if x.get("id") == it.get("id"): x["state"] = state
        json.dump(obj, open(src, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    except Exception as e:
        log("  状态回写跳过:", type(e).__name__)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--kind", default="all", choices=["all", "comment", "publish", "judge", "publish_article"])
    ap.add_argument("--fetch-captcha", action="store_true", help="批量取验证码图片到 outbox/captcha/")
    ap.add_argument("--apply-captcha", action="store_true", help="读 captcha_answers.json 批量带答案提交")
    ap.add_argument("--captcha", default="", help="单条验证码值（调试用）")
    ap.add_argument("--cookies", default="", help="多账号 cookie 清单 JSON 路径")
    ap.add_argument("--ocr", action="store_true", help="实验性 OCR 识别，失败回退人工")
    a = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    # 可选令牌库：默认关闭；开启且失败也安全回退到 Secrets。只补空键，不打印值。
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from token_store import hydrate_environ
        _filled = hydrate_environ()
        if _filled:
            log("令牌库补入键名（值不打印）:", ",".join(_filled))
    except Exception as e:
        log("令牌库未启用/不可用，走 Secrets:", type(e).__name__)

    items = load_items(a.kind)
    cookie = os.environ.get("LUOGU_COOKIE", "").strip()
    csrf = os.environ.get("LUOGU_CSRF", "").strip()
    uid = os.environ.get("LUOGU_UID", "").strip()
    pool = load_cookie_pool(a.cookies)
    any_ep = bool(os.environ.get("LUOGU_SUBMIT_ENDPOINT", "").strip() or
                  os.environ.get("LUOGU_IDE_ENDPOINT", "").strip())

    # ---- 模式一：批量取验证码图片 ----
    if a.fetch_captcha:
        if not cookie and not pool:
            log("取验证码需要 LUOGU_COOKIE 或 --cookies 清单；当前无凭据，未发请求"); return 2
        log(f"批量取验证码：{len(items)} 条 | Cookie {'✓' if cookie else '清单'} | 图存 {os.path.relpath(CAP_DIR, R)}")
        got = fail = 0
        for it in items:
            c = cookie; t = csrf; u = uid
            if pool:
                acct = pool[got % len(pool)]; c = acct["cookie"]; t = acct["csrf"] or csrf; u = acct["uid"] or uid
            try:
                path, n = fetch_captcha_image(it.get("id"), c, t, u)
                got += 1; log(f"  取图 {it.get('id')} → {os.path.basename(path)} ({n} bytes)")
            except urllib.error.HTTPError as e:
                fail += 1; log(f"  取图失败 {it.get('id')}: HTTP {e.code}")
                if e.code in (403, 429) or e.code >= 500:
                    log("  降级/限流 → 停止取图"); break
            except Exception as e:
                fail += 1; log(f"  取图失败 {it.get('id')}: {type(e).__name__}")
            time.sleep(random.uniform(2.0, 3.5))
        log(f"取图完成：成功 {got} / 失败 {fail}")
        log("下一步：用 tools/captcha_panel.html 选 captcha 目录、肉眼填、导出 captcha_answers.json")
        return 0

    # ---- 常规提交 ----
    dry = a.dry_run or (not cookie and not pool) or not any_ep
    reasons = []
    if a.dry_run: reasons.append("显式 dry-run / 未确认")
    if not cookie and not pool: reasons.append("未配置 LUOGU_COOKIE（Settings → Secrets）或 --cookies 清单")
    if not any_ep: reasons.append("未配置端点（按洛谷当前页面填 Secrets/Variables，不编造接口）")

    log(f"待处理 {len(items)} 条 | kind={a.kind} | 模式={'预览' if dry else '真实低频提交'}"
        f" | 验证码={'面板清单' if a.apply_captcha else ('单值' if a.captcha else ('OCR实验' if a.ocr else '无'))}")
    if reasons:
        for r in reasons: log("  ·", r)

    answers = load_answers() if a.apply_captcha else {}
    if a.apply_captcha:
        log(f"验证码清单载入 {len(answers)} 条答案（值不打印）")

    results, sent, stopped = [], 0, False
    for i, it in enumerate(items):
        ep = endpoint_for(it)
        rec = {"id": it.get("id") or hashlib.sha256(
            json.dumps(it, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12],
               "kind": it.get("kind"), "lid": it.get("lid"), "pid": it.get("pid"),
               "confirmed": True, "checked_at": now()}
        if dry or not ep:
            rec["state"] = "预览（未提交）"
            rec["note"] = "；".join(reasons) or "端点未配置"
            results.append(rec); continue

        # 账号轮换：清单优先，否则用环境变量
        c, t, u = cookie, csrf, uid
        if pool:
            acct = pool[i % len(pool)]; c = acct["cookie"]
            t = acct["csrf"] or csrf; u = acct["uid"] or uid

        # 验证码来源：命令行单值 > 面板清单 > 实验 OCR > 无
        captcha = a.captcha.strip() or answers.get(str(it.get("id")), "")
        if not captcha and a.ocr:
            img = os.path.join(CAP_DIR, str(it.get("id")) + ".png")
            if os.path.isfile(img):
                captcha = try_ocr(img) or ""
                if captcha: log("  OCR 识别出验证码（不保证正确）")

        try:
            code, raw = real_submit(it, ep, c, t, u, captcha or None)
            if any(m in raw for m in CAPTCHA_MARK) or "CaptchaChallenge" in raw:
                rec["state"] = "待验证码"
                rec["note"] = "命中图形验证码挑战：先 --fetch-captcha 取图，面板识别后 --apply-captcha 提交"
                stopped = True
            else:
                rec["state"] = "已提交" if 200 <= code < 300 else "失败待重试"
                rec["http"] = code
                if any(m in raw for m in STOP_MARK) or code in (403, 429) or code >= 500:
                    rec["state"] = "失败待重试"; rec["note"] = "命中降级/限流特征，本轮立即停止"
                    stopped = True
            sent += 1
        except urllib.error.HTTPError as e:
            raw = ""
            try: raw = e.read().decode("utf-8", "replace")[:800]
            except Exception: pass
            rec["http"] = e.code
            if e.code == 400 and any(m in raw for m in CAPTCHA_MARK):
                rec["state"] = "待验证码"; rec["note"] = "图形验证码挑战，需人工识别后重发"
                stopped = True
            elif e.code in (403, 429) or e.code >= 500:
                rec["state"] = "失败待重试"; rec["note"] = "限流/服务端错误，本轮立即停止"; stopped = True
            else:
                rec["state"] = "失败待重试"
        except Exception as e:
            rec["state"] = "失败待重试"; rec["note"] = type(e).__name__

        results.append(rec)
        it["state"] = rec["state"]
        write_back(it, rec["state"])
        if stopped:
            log("  命中验证码/降级/限流 → 本轮停止，剩余条目留待下轮，不轰炸重试"); break
        if sent >= 2000:
            log("  触及每日 2000 上限 → 停止"); break
        time.sleep(random.uniform(2.0, 3.5))
        if sent and sent % 20 == 0:
            log("  每 20 次小憩 ~30s"); time.sleep(30)

    json.dump({"生成时间": now(), "模式": "预览" if dry else "真实提交",
               "处理": len(results), "实际发出": sent, "提前停止": stopped,
               "凭据来源": "Settings Secrets / --cookies 清单（本文件不含任何凭据）",
               "低频": "2.0~3.5s 抖动 / 每20次小憩30s / 降级即停 / 验证码即停 / 失败不轰炸重试",
               "结果": results},
              open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"完成：处理 {len(results)} / 实际发出 {sent} / 提前停止 {stopped}")
    log("状态文件:", os.path.relpath(STATE, R))
    return 0

if __name__ == "__main__":
    sys.exit(main())
