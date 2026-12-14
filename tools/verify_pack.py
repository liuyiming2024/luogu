#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""小号发布包自检（类对拍纪律：不光证明「生成过了」，还要证明检查点有分辨力）。

检查点：
  1. 每份发布用 STD 剥掉注释后，与验证链 tools/std/std/ 的源码逐字一致（不污染对拍证据）
  2. 难度从难到易单调不增；同档题号升序
  3. 全库四类内容齐全：std / 专栏文章 / 主题题单 / 主题讲解
  4. 原文链接、内容签名、题面证据无缺项
  5. 发布队列 confirmed 全 false，且不出现凭据明文
  6. 难度顺序.md 与 难度顺序.json 一致
  7. **每题难度逐字等于洛谷官方台账 difficulty**（防止又滑回自定分档）；变异必须抓到
"""
# === luogu 分库适配：数据根（sibling luogu-data / LUOGU_DATA 环境变量）===
import os, sys
_C = os.path.dirname(os.path.abspath(__file__))
while not os.path.isfile(os.path.join(_C, "luogu_data.py")):
    _P = os.path.dirname(_C)
    if _P == _C: break
    _C = _P
if _C not in sys.path: sys.path.insert(0, _C)
from luogu_data import data_root as _dr
import json
import os
import re
import sys

ROOT = _dr()  # 分库
PACK = os.path.join(ROOT, "06_小号发布包")


def strip_leading_comments(text):
    """剥掉发布包注入的题解注释块，返回剩余正文（STD 源码）。

    C++ 是开头连续的 /* ... */ 块；Python 是带显式起止标记的 # 注释块，
    按标记精确剥离，避免误删 Python 源码自身的头部注释。
    """
    s = text.lstrip()
    if s.startswith("# ===== PACK 题解"):
        marker = "# ===== PACK 题解结束 ====="
        i = s.find(marker)
        return "" if i < 0 else s[i + len(marker):].lstrip("\n")
    while s.startswith("/*"):
        end = s.find("*/")
        if end < 0:
            return ""
        s = s[end + 2:].lstrip("\n")
    return s


def check():
    idx = json.load(open(os.path.join(PACK, "难度顺序.json"), encoding="utf-8"))
    rows = idx["顺序"]
    _, errs = _check_rows(idx)
    if len(rows) != idx["题目数"]:
        errs.append("题目数不一致")
    # 2. 单调
    prev = None
    for r in rows:
        if prev is not None:
            if r["难度"] > prev["难度"]:
                errs.append("难度非单调: %s" % r["pid"])
            elif r["难度"] == prev["难度"] and int(r["pid"][1:]) < int(prev["pid"][1:]):
                errs.append("同档题号非升序: %s" % r["pid"])
        prev = r
    # 1/3/4
    for r in rows:
        pid = r["pid"]
        sp = os.path.join(ROOT, r["std"])
        ap = os.path.join(ROOT, r["专栏文章"])
        if not os.path.exists(sp):
            errs.append("缺 std: " + pid); continue
        if not os.path.exists(ap):
            errs.append("缺专栏文章: " + pid)
        src = os.path.join(ROOT, r["验证STD"])
        if not os.path.exists(src):
            errs.append("缺验证链源码: " + pid); continue
        a = strip_leading_comments(open(sp, encoding="utf-8").read())
        b = open(src, encoding="utf-8").read().lstrip()
        if a.strip() != b.strip():
            errs.append("STD 去注释后与验证链不一致: " + pid)
        if not r["原文链接"].startswith("https://www.luogu.com.cn/problem/"):
            errs.append("原文链接异常: " + pid)
        if len(r["代码签名"]) != 64:
            errs.append("签名异常: " + pid)
        art = open(ap, encoding="utf-8").read()
        if "## 从部分分到满分" not in art or "第 0 级" not in art:
            errs.append("专栏文章缺递进阶梯: " + pid)
        if r["原文链接"] not in art or r["代码签名"] not in art:
            errs.append("专栏文章缺引用/签名: " + pid)
        st = open(sp, encoding="utf-8").read()
        if "【题解 · 逐层递进】" not in st or "第 3 级 · 最终 STD" not in st:
            errs.append("std 注释里缺题解: " + pid)
    # 3 主题覆盖
    themes = {r["主题"] for r in rows}
    for th in themes:
        tag = re.sub(r"[^\w\u4e00-\u9fff]", "_", th)
        if not os.path.exists(os.path.join(PACK, "主题题单", tag + ".md")):
            errs.append("缺主题题单: " + th)
        if not os.path.exists(os.path.join(PACK, "主题讲解", tag + ".md")):
            errs.append("缺主题讲解: " + th)
    # 5 队列
    ob = json.load(open(os.path.join(PACK, "发布队列", "outbox.json"), encoding="utf-8"))
    if len(ob["条目"]) != len(rows):
        errs.append("队列条目数不符")
    if any(x.get("confirmed") is not False for x in ob["条目"]):
        errs.append("队列出现 confirmed=true")
    dump = json.dumps(ob, ensure_ascii=False)
    for bad in ("LUOGU_COOKIE", "csrf-token", "ghp_", "Bearer "):
        if bad in dump:
            errs.append("队列疑似凭据明文: " + bad)
    # 6 md 与 json 一致
    md = open(os.path.join(PACK, "难度顺序.md"), encoding="utf-8").read()
    for r in rows:
        if "| %s | %s |" % (r["前缀"], r["pid"]) not in md:
            errs.append("难度顺序.md 缺行: " + r["pid"])
    return rows, errs


def mutation_check():
    """类对拍：故意改坏几个检查点，自检必须抓到；抓不到说明是空跑。"""
    idx = json.load(open(os.path.join(PACK, "难度顺序.json"), encoding="utf-8"))
    caught = []
    # 变异①：把某题难度调高破坏单调
    backup = idx["顺序"][30]["难度"]
    idx["顺序"][30]["难度"] = 5
    rows, errs = _check_rows(idx)
    caught.append(any("难度非单调" in e or "同档题号非升序" in e for e in errs))
    idx["顺序"][30]["难度"] = backup
    # 变异②：伪造一个签名长度
    backup2 = idx["顺序"][0]["代码签名"]
    idx["顺序"][0]["代码签名"] = "deadbeef"
    rows, errs = _check_rows(idx)
    caught.append(any("签名异常" in e for e in errs))
    idx["顺序"][0]["代码签名"] = backup2
    # 变异④：把某题难度伪装成自定值（与官方台账不符）
    backup3 = idx["顺序"][0]["难度"]
    idx["顺序"][0]["难度"] = 3
    _, errs = _check_rows(idx)
    caught.append(any("难度不等于官方" in e for e in errs))
    idx["顺序"][0]["难度"] = backup3
    # 变异③：队列里塞一个 confirmed=true
    obp = os.path.join(PACK, "发布队列", "outbox.json")
    ob = json.load(open(obp, encoding="utf-8"))
    ob["条目"][0]["confirmed"] = True
    json.dump(ob, open(obp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    _, errs = check()
    caught.append(any("confirmed=true" in e for e in errs))
    ob["条目"][0]["confirmed"] = False
    json.dump(ob, open(obp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return caught


def _check_rows(idx):
    rows = idx["顺序"]
    errs = []
    official = json.load(open(os.path.join(ROOT, "site", "data", "official_difficulty.json"),
                              encoding="utf-8"))["题目"]
    for r in rows:
        o = official.get(r["pid"])
        if o is None:
            errs.append("官方台账缺题: " + r["pid"])
        elif r.get("难度") != o["官方难度"]:
            errs.append("难度不等于官方 difficulty: %s (%r ≠ %r)" %
                        (r["pid"], r.get("难度"), o["官方难度"]))
        elif r.get("难度名") != o["难度名"]:
            errs.append("难度名不符: " + r["pid"])
    prev = None
    for r in rows:
        if prev is not None and r["难度"] > prev["难度"]:
            errs.append("难度非单调: %s" % r["pid"])
        prev = r
    for r in rows:
        if len(r["代码签名"]) != 64:
            errs.append("签名异常: %s" % r["pid"])
    return rows, errs


if __name__ == "__main__":
    rows, errs = check()
    if "--check" in sys.argv:
        mut = mutation_check()
        print("[pack] 自检 %d 题 | 错误 %d | 变异抓到 %d/4" % (len(rows), len(errs), sum(mut)))
        for e in errs[:20]:
            print("  ✗", e)
        ok = not errs and all(mut)
        print("[pack] 结论：", "PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)
    else:
        print("[pack] 自检 %d 题 | 错误 %d" % (len(rows), len(errs)))
        for e in errs[:20]:
            print("  ✗", e)
        sys.exit(0 if not errs else 1)
