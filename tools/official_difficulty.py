#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从题库「原文」（洛谷 contentOnly 完整 JSON）逐字提取官方难度 difficulty。

不联网、不凭记忆、不手工填值：每题的 difficulty 直接来自
site/data/problems/<PID>.json 的「原文」字段里的 data.problem.difficulty。

档位名称按洛谷《题目难度体系》/《ACOI 出题要求》的 1~7 口径：
  1 入门（红）  2 普及−（橙）  3 普及/提高−（黄）  4 普及+/提高（绿）
  5 提高+/省选−（蓝）  6 省选/NOI−（紫）  7 NOI/NOI+/CTSC（黑）
  0 暂无评定（按题库当前题面数动态统计，若出现排在最末且不冒充任何档）
洛谷帮助中心更新日志提到新增「提高（青题）」档，但本题库取回的原文
difficulty 仍是 1~7，故按取回时口径如实登记，不臆造新档。

产物：site/data/official_difficulty.json（发布包、主题题单、pack.html 共用）。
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
import glob
import json
import os
import sys

ROOT = _dr()  # 分库
PROB = os.path.join(ROOT, "site", "data", "problems")
OUT = os.path.join(ROOT, "site", "data", "official_difficulty.json")

NAMES = {
    0: "暂无评定",
    1: "入门（红）",
    2: "普及−（橙）",
    3: "普及/提高−（黄）",
    4: "普及+/提高（绿）",
    5: "提高+/省选−（蓝）",
    6: "省选/NOI−（紫）",
    7: "NOI/NOI+/CTSC（黑）",
}
COLORS = {0: "#9aa0a6", 1: "#e74c3c", 2: "#e67e22", 3: "#f1c40f",
          4: "#2ecc71", 5: "#3498db", 6: "#9b59b6", 7: "#2c3e50"}


def extract():
    rows, errs = [], []
    for f in sorted(glob.glob(os.path.join(PROB, "P*.json"))):
        j = json.load(open(f, encoding="utf-8"))
        pid = j["pid"]
        try:
            raw = json.loads(j["原文"])
            pr = raw["data"]["problem"]
            d = pr["difficulty"]
            assert isinstance(d, int) and 0 <= d <= 7, "difficulty 越界: %r" % d
            assert pr.get("pid") == pid, "原文 pid 与文件名不一致"
        except Exception as e:
            errs.append("%s: %s" % (pid, e))
            continue
        rows.append({
            "pid": pid,
            "官方难度": d,
            "难度名": NAMES[d],
            "颜色": COLORS[d],
            "标题": pr.get("name", j["题面"].get("标题", "")),
            "满分": pr.get("fullScore"),
            "标签ID": pr.get("tags", []),
            "来源": "题库原文 data.problem.difficulty（逐字）",
            "原文链接": j.get("原文链接", "https://www.luogu.com.cn/problem/" + pid),
        })
    dist = {}
    for r in rows:
        dist[str(r["官方难度"])] = dist.get(str(r["官方难度"]), 0) + 1
    doc = {
        "说明": "洛谷官方难度，逐字取自题库 contentOnly 原文的 data.problem.difficulty；非本仓库自定分档。",
        "档位口径": NAMES,
        "口径来源": "洛谷帮助中心《题目难度体系》《ACOI 出题要求》1~7 档；帮助中心更新日志提到新增青题档，本题库原文未体现，不臆造。",
        "排序": "从难到易 = difficulty 降序（7→1）；同档按题号升序；0（暂无评定）排最末。",
        "题目数": len(rows),
        "档位分布": dist,
        "题目": {r["pid"]: r for r in rows},
    }
    return doc, errs


def main():
    doc, errs = extract()
    if errs:
        print("[official-difficulty] 解析失败 %d 题：" % len(errs))
        for e in errs[:10]:
            print("  ✗", e)
        return 1
    sys.path.insert(0, os.path.join(ROOT, "tools", "std"))
    from stable_write import stable_write
    stable_write(OUT, doc)
    print("[official-difficulty] %d 题 | 档位分布 %s" % (doc["题目数"], doc["档位分布"]))
    return 0


def check():
    """自检 + 类对拍：篡改一份题库原文的 difficulty，提取器必须报不一致。"""
    doc, errs = extract()
    problems = []
    expected = len(glob.glob(os.path.join(PROB, "P*.json")))
    if not errs and doc["题目数"] == expected:
        problems.append("提取 %d 题且零解析失败" % expected)
    if all(0 <= r["官方难度"] <= 7 for r in doc["题目"].values()):
        problems.append("全部 difficulty 在 0..7")
    # 与已落盘台账逐字比对
    on_disk = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    same = on_disk.get("题目", {}) == doc["题目"]
    if same:
        problems.append("落盘台账与原文逐字一致")
    # 变异：临时篡改 P1001 的 difficulty，看是否能抓到
    f = os.path.join(PROB, "P1001.json")
    backup = open(f, encoding="utf-8").read()
    j = json.loads(backup)
    raw = json.loads(j["原文"])
    raw["data"]["problem"]["difficulty"] = 7
    j["原文"] = json.dumps(raw, ensure_ascii=False)
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
    mutated, _ = extract()
    caught = mutated["题目"]["P1001"]["官方难度"] == 7 and doc["题目"]["P1001"]["官方难度"] != 7
    open(f, "w", encoding="utf-8").write(backup)
    if caught:
        problems.append("变异（篡改原文 difficulty）被抓到")
    ok = len(problems) == 4
    for p in problems:
        print("  ✓", p)
    print("[official-difficulty] 结论：", "PASS" if ok else "FAIL", "| 检查点", len(problems), "/4")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv else main())
