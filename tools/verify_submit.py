#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""代提交链路的「类对拍」验证 · **零外网**。

用 127.0.0.1 上的假端点模拟 luogu，验证 `tools/luogu_submit.py`：

  1. confirmed=false → 跳过
  2. confirmed=true + dry-run → 只预览、不 POST、不改原条目
  3. confirmed=true + 假端点 → POST 成功、状态「已提交」、回写无内部字段污染
  4. 再跑一次 → 幂等，已提交条目不重复发
  5. 文章 payload 字段对齐真实 _newSubmit（title/category/content/solutionFor/status/top）
  6. 验证码挑战 400 → 标记「待验证码」、立即停、不轰炸重试
  7. 带 captcha 重发 → 成功
  8. cookie 清单轮换：多账号各带自己的凭据
  9. 全程不打印 cookie，凭据不落仓库

跑法：python3 tools/verify_submit.py
临时文件用完即删；不向 luogu.com 发任何请求。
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
import os, sys, json, time, threading, subprocess, tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(_dr(), "site", "data", "outbox")  # 分库
CAP_DIR = os.path.join(OUT, "captcha")
STATE = os.path.join(OUT, "_状态.json")
TEST = os.path.join(OUT, "verify_tmp.json")
COOKIES = os.path.join(OUT, "verify_cookies_tmp.json")
ANSWERS = os.path.join(CAP_DIR, "captcha_answers.json")
SCRIPT = os.path.join(R, "tools", "luogu_submit.py")
received = []
challenge_seen = {"n": 0}


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(n).decode("utf-8"))
        rec = {"path": self.path, "body": body,
               "cookie": self.headers.get("Cookie", ""),
               "csrf": bool(self.headers.get("x-csrf-token")),
               "xrw": self.headers.get("X-Requested-With", ""),
               "origin": self.headers.get("Origin", "")}
        received.append(rec)
        # 挑战端点：第一次（无 captcha）返回 400，带 captcha 返回 200
        if self.path.startswith("/challenge") and not body.get("captcha"):
            challenge_seen["n"] += 1
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"errorCode": 400,
                "errorType": "LuoguWeb\\Spilopelia\\Exception\\CaptchaChallengeException",
                "errorMessage": "图形验证码错误"}).encode())
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')


def run(extra_env, *args):
    env = dict(os.environ)
    for k in ("LUOGU_COOKIE", "LUOGU_CSRF", "LUOGU_UID",
              "LUOGU_SUBMIT_ENDPOINT", "LUOGU_IDE_ENDPOINT", "LUOGU_CAPTCHA_ENDPOINT"):
        env.pop(k, None)
    env.update(extra_env)
    r = subprocess.run([sys.executable, SCRIPT, *args], cwd=R, env=env,
                       capture_output=True, text=True, timeout=60)
    return r


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(CAP_DIR, exist_ok=True)
    backups = {}
    for p in (STATE, ANSWERS):
        if os.path.exists(p): backups[p] = open(p, encoding="utf-8").read()

    srv = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
    port = srv.server_address[1]
    th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
    base = f"http://127.0.0.1:{port}"
    ok = True

    def check(label, cond):
        nonlocal ok
        print(("  ✓ " if cond else "  ✗ ") + label)
        if not cond: ok = False

    def write_items(spec):
        json.dump(spec, open(TEST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    def basic(ident, kind="comment", confirmed=True, state="本地已存 · 待推", **kw):
        d = {"id": ident, "kind": kind, "lid": "sfifnfaa", "text": "x",
             "confirmed": confirmed, "state": state}
        d.update(kw)
        return d

    try:
        # ---- 1+2 dry-run ----
        write_items([basic("v-false", confirmed=False), basic("v-true")])
        r = run({}, "--dry-run", "--kind", "all")
        st = json.load(open(STATE, encoding="utf-8"))
        d = json.load(open(TEST, encoding="utf-8"))
        ids = [x["id"] for x in st["结果"]]
        check("dry-run：confirmed=false 跳过", "v-false" not in ids)
        check("dry-run：confirmed=true 只预览", ids == ["v-true"] and
              st["结果"][0]["state"] == "预览（未提交）")
        check("dry-run：零 POST、零状态改写", len(received) == 0 and
              st["实际发出"] == 0 and d[1]["state"] == "本地已存 · 待推")
        check("dry-run：不打印 cookie", "FAKE_COOKIE" not in r.stdout + r.stderr)

        # ---- 3 真提交（假端点）----
        received.clear()
        write_items([basic("v-false", confirmed=False), basic("v-true")])
        env = {"LUOGU_COOKIE": "FAKE_COOKIE_NOT_REAL", "LUOGU_CSRF": "FAKE_CSRF",
               "LUOGU_UID": "0", "LUOGU_SUBMIT_ENDPOINT": base + "/submit"}
        r = run(env, "--kind", "all")
        st = json.load(open(STATE, encoding="utf-8"))
        d = json.load(open(TEST, encoding="utf-8"))
        check("真提交：POST 到假端点且带凭据头",
              len(received) == 1 and bool(received[0]["cookie"]) and received[0]["csrf"])
        check("真提交：状态「已提交」并回写",
              st["实际发出"] == 1 and st["结果"][0]["state"] == "已提交" and
              d[1]["state"] == "已提交")
        check("真提交：无内部字段污染", all("_file" not in x for x in d))
        check("真提交：不打印 cookie", "FAKE_COOKIE_NOT_REAL" not in r.stdout + r.stderr)

        # ---- 4 幂等 ----
        received.clear()
        r = run(env, "--kind", "all")
        st2 = json.load(open(STATE, encoding="utf-8"))
        check("幂等：已提交条目不重复 POST", len(received) == 0 and
              len(st2["结果"]) == 0 and st2["实际发出"] == 0)

        # ---- 5 文章 payload 对齐真实 _newSubmit ----
        received.clear()
        write_items([basic("art-1", kind="publish_article", title="测试标题",
                           category=1, content="正文内容", solutionFor="", status=1, top=2)])
        r = run(env, "--kind", "all")
        st = json.load(open(STATE, encoding="utf-8"))
        body = received[0]["body"] if received else {}
        need = {"title": "测试标题", "category": 1, "content": "正文内容",
                "solutionFor": "", "status": 1, "top": 2}
        check("文章 payload：真实字段齐全且取值正确",
              all(body.get(k) == v for k, v in need.items()))
        check("文章 payload：不带旧字段 kind/lid",
              "kind" not in body and "lid" not in body)
        check("文章提交：状态「已提交」",
              st["结果"][0]["state"] == "已提交")
        check("文章请求：带真实 XHR 头（X-Requested-With/Origin）",
              received[0].get("xrw") == "XMLHttpRequest" and
              received[0].get("origin") == "https://www.luogu.com.cn")

        # ---- 6 验证码挑战 → 待验证码、立即停 ----
        received.clear(); challenge_seen["n"] = 0
        write_items([basic("cap-1", kind="publish_article", title="T", content="C"),
                     basic("cap-2", kind="publish_article", title="T2", content="C2")])
        envc = dict(env); envc["LUOGU_SUBMIT_ENDPOINT"] = base + "/challenge"
        r = run(envc, "--kind", "all")
        st = json.load(open(STATE, encoding="utf-8"))
        check("验证码挑战：标记「待验证码」",
              st["结果"] and st["结果"][0]["state"] == "待验证码")
        check("验证码挑战：立即停，不轰炸第二条",
              len(received) == 1 and st["提前停止"] is True and len(st["结果"]) == 1)

        # ---- 7 带 captcha 重发 → 成功 ----
        received.clear()
        write_items([basic("cap-1", kind="publish_article", title="T", content="C")])
        r = run(envc, "--captcha", "2jfj", "--kind", "all")
        st = json.load(open(STATE, encoding="utf-8"))
        got_captcha = received[0]["body"].get("captcha") if received else None
        check("带 captcha 重发：payload 含 captcha 值", got_captcha == "2jfj")
        check("带 captcha 重发：状态「已提交」",
              st["结果"][0]["state"] == "已提交")

        # ---- 8 cookie 清单轮换 ----
        received.clear()
        json.dump([{"name": "A", "cookie": "COOKIE_A", "csrf": "CSRF_A", "uid": "1"},
                   {"name": "B", "cookie": "COOKIE_B", "csrf": "CSRF_B", "uid": "2"}],
                  open(COOKIES, "w", encoding="utf-8"), ensure_ascii=False)
        write_items([basic("ck-1"), basic("ck-2")])
        env2 = {"LUOGU_SUBMIT_ENDPOINT": base + "/submit"}
        r = run(env2, "--cookies", COOKIES, "--kind", "all")
        cookies = [x["cookie"] for x in received]
        check("cookie 清单：两个账号各带自己的凭据",
              cookies == ["COOKIE_A", "COOKIE_B"])
        check("cookie 清单：不打印任何 cookie 值",
              all(v not in r.stdout + r.stderr for v in ("COOKIE_A", "COOKIE_B")))
    finally:
        srv.shutdown(); srv.server_close()
        for p in (TEST, COOKIES):
            if os.path.exists(p): os.remove(p)
        for p, content in backups.items():
            open(p, "w", encoding="utf-8").write(content)

    print("\n结论：", "PASS · 代提交链路有分辨力、幂等、接口对齐、验证码即停（全程零外网）" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
