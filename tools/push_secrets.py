#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 HAR 提取 LUOGU_COOKIE / LUOGU_CSRF 并一键写入 GitHub Secret。

用途：本人已明确授权代填 Secret，但敏感值只在本人本机出现（不进对话、不进仓库）。
用法：
    python3 tools/push_secrets.py --har /本机路径/导出.har --token <你的PAT>
    # 或先从环境变量读 PAT： export GH_PAT=ghp_xxx
    python3 tools/push_secrets.py --har /本机路径/导出.har

行为：
  1. 解析 HAR，取 X-CSRF-TOKEN 与 Cookie 的值
  2. 用仓库 public key 做libsodium sealed box 加密（值永不明文出本机）
  3. PUT 写入 luogu-data 的 Actions Secrets：LUOGU_COOKIE / LUOGU_CSRF
  4. 顺带写入固定值 LUOGU_SUBMIT_ENDPOINT / LUOGU_UID（幂等）

纪律：
  - 不打印 Cookie/CSRF/token 明文，只打印 Secret 名与 HTTP 状态
  - 不写任何文件（除非 --save-extracted 显式要求，且写本机受控路径）
  - 需要 PyNaCl：sudo pip3 install pynacl
"""
import argparse, base64, json, os, re, subprocess, sys

REPO = "liuyiming2024/luogu-data"
FIXED = {
    "LUOGU_SUBMIT_ENDPOINT": "https://www.luogu.com.cn/article/_newSubmit",
    "LUOGU_UID": "2415604",
}

def log(*a): print("[push-secrets]", *a, flush=True)

def parse_har(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    # 容错：跳过前导非 JSON 字符，截取最外层 {...}
    a, b = raw.find("{"), raw.rfind("}")
    if a < 0 or b <= a:
        raise SystemExit("HAR 文件里找不到 JSON 对象")
    har = json.loads(raw[a:b+1])
    entries = har.get("log", har).get("entries", [])
    csrf = cookie = uid = ""
    for e in entries:
        req = e.get("request", {}) if isinstance(e, dict) else {}
        url = req.get("url", "")
        if "luogu.com.cn" not in url:
            continue
        headers = req.get("headers", [])
        names = {str(h.get("name", "")): str(h.get("value", "")) for h in headers if isinstance(h, dict)}
        for k, v in names.items():
            lk = k.lower()
            if "csrf" in lk and not csrf: csrf = v
            if lk == "cookie" and len(v) > len(cookie): cookie = v
            if lk in ("x-luogu-uid", "uid") and v: uid = v
    if not csrf or not cookie:
        raise SystemExit(f"未提取到完整凭据：CSRF={'✓' if csrf else '✗'} Cookie={'✓' if cookie else '✗'}"
                         "\n请确认导出的是登录后的 HAR，且包含 request headers")
    return csrf, cookie, uid

def gh_api(method, url, token, data=None):
    cmd = ["curl", "-s", "-w", "\n__HTTP__%{http_code}", "-X", method,
           "-H", f"Authorization: token {token}",
           "-H", "Accept: application/vnd.github+json"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "-d", json.dumps(data)]
    cmd.append(url)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    out = r.stdout.strip()
    if "\n__HTTP__" in out: body, code = out.rsplit("\n__HTTP__", 1)
    else: body, code = out, "?"
    return code, body

def put_secret(token, name, value):
    code, body = gh_api("GET", f"https://api.github.com/repos/{REPO}/actions/secrets/public-key", token)
    if code != "200": return code, body
    key = json.loads(body)
    try:
        from nacl.public import SealedBox, PublicKey
    except ImportError:
        raise SystemExit("缺少 PyNaCl，请先：sudo pip3 install pynacl")
    enc = SealedBox(PublicKey(base64.b64decode(key["key"]))).encrypt(value.encode())
    payload = {"encrypted_value": base64.b64encode(enc).decode(), "key_id": key["key_id"]}
    return gh_api("PUT", f"https://api.github.com/repos/{REPO}/actions/secrets/{name}", token, payload)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--har", required=True, help="登录状态下导出的 HAR 文件路径")
    ap.add_argument("--token", default=os.environ.get("GH_PAT", ""), help="有 repo 权限的 PAT（或环境变量 GH_PAT）")
    ap.add_argument("--only", choices=["all", "sensitive", "fixed"], default="all")
    a = ap.parse_args()
    if not a.token:
        raise SystemExit("未提供 PAT：用 --token 或 export GH_PAT=ghp_xxx")

    todo = dict(FIXED)
    if a.only in ("all", "sensitive"):
        csrf, cookie, uid = parse_har(a.har)
        log("已从 HAR 提取：CSRF ✓ / Cookie ✓（值不打印）")
        todo["LUOGU_CSRF"] = csrf
        todo["LUOGU_COOKIE"] = cookie
        if uid and a.only == "all": todo["LUOGU_UID"] = uid

    for name, value in todo.items():
        code, body = put_secret(a.token, name, value)
        status = "写入成功" if code in ("201", "204") else f"失败(HTTP {code})"
        log(f"  {name:28} {status}")
        if code not in ("201", "204"):
            log("    响应:", body[:200])
    log("完成。敏感值全程未打印、未落盘。")

if __name__ == "__main__":
    main()
