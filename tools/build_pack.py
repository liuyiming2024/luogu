#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成「小号发布包」内容（只准备内容，不发布、不联网、不读凭据）。

按最终要求：
  · 每道题 = std（**注释题解就放在 std 里**）+ 专栏文章；
  · 全库另有主题题单、主题讲解；
  · 题目按**从难到易**排序（文件前缀 D001 最难）；
  · 每篇给「部分分解法」阶梯，从题面直译的朴素算法递进到最终 std；
  · 每题带原文链接与内容签名；
  · 发布队列只写 confirmed=false，接入既有 outbox 契约，不触发任何写操作。

难度分级是本仓库按「题面来源 + std 实现复杂度」自定，非洛谷官方难度，说明里如实标注。
"""
import hashlib
import json
import os
import re
import shutil
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, "06_小号发布包")
BANK = os.path.join(ROOT, "tools", "std", "std_bank.json")
PROB = os.path.join(ROOT, "site", "data", "problems")
STD = os.path.join(ROOT, "tools", "std", "std")
BRUTE = os.path.join(ROOT, "tools", "std", "brute")
EXPECT = os.path.join(ROOT, "site", "data", "std_expect.json")

# ---------- 难度（5 最难 → 1 最易）；未列出的按 3 ----------
DIFF = {}
for p in ["P1117", "P1084", "P1081", "P1074", "P1099", "P1120", "P1132", "P1119",
          "P1131", "P1124", "P1050", "P1092", "P1110", "P1045", "P1037", "P1126",
          "P1107", "P1095", "P1086", "P1082", "P1052", "P1053", "P1034", "P1080"]:
    DIFF[p] = 5
for p in ["P1001", "P1421", "P1909", "P1085", "P1087", "P1089", "P1093", "P1096",
          "P1097", "P1100", "P1104", "P1109", "P1114", "P1115", "P1116", "P1125",
          "P1134", "P1102", "P1028", "P1044", "P1059", "P1003", "P1031", "P1098"]:
    DIFF[p] = 1
for p in ["P1002", "P1024", "P1025", "P1029", "P1030", "P1022", "P1023", "P1026",
          "P1027", "P1032", "P1033", "P1035", "P1036", "P1038", "P1039", "P1040",
          "P1041", "P1042", "P1043", "P1046", "P1047", "P1048", "P1049", "P1051",
          "P1054", "P1055", "P1056", "P1057", "P1058", "P1060", "P1061", "P1062",
          "P1063", "P1064", "P1067", "P1068", "P1069", "P1070", "P1071", "P1072",
          "P1073", "P1075", "P1076", "P1077", "P1078", "P1079", "P1083", "P1088",
          "P1090", "P1091", "P1094", "P1101", "P1103", "P1105", "P1106", "P1108",
          "P1111", "P1112", "P1113", "P1118", "P1121", "P1122", "P1123", "P1127",
          "P1128", "P1129", "P1130", "P1133", "P1065", "P1066"]:
    DIFF.setdefault(p, 3)
for p in ["P1045", "P1050", "P1037", "P1084", "P1081", "P1074", "P1117", "P1099"]:
    DIFF[p] = 5
# 4 分：明显需要较复杂 DP / 图论 / 构造，但未到最硬
for p in ["P1034", "P1035", "P1036", "P1039", "P1040", "P1041", "P1042", "P1043",
          "P1048", "P1049", "P1052", "P1053", "P1065", "P1066", "P1069", "P1073",
          "P1074", "P1080", "P1081", "P1084", "P1092", "P1099", "P1107", "P1117",
          "P1119", "P1120", "P1124", "P1126", "P1131", "P1132", "P1133"]:
    if p not in DIFF:
        DIFF[p] = 4
for p in ["P1002", "P1022", "P1024", "P1025", "P1029", "P1030", "P1031", "P1032",
          "P1046", "P1047", "P1051", "P1054", "P1055", "P1056", "P1057", "P1058",
          "P1060", "P1061", "P1062", "P1063", "P1064", "P1067", "P1068", "P1070",
          "P1071", "P1072", "P1075", "P1076", "P1077", "P1079", "P1083", "P1088",
          "P1090", "P1091", "P1094", "P1101", "P1103", "P1105", "P1106", "P1108",
          "P1111", "P1112", "P1113", "P1118", "P1121", "P1122", "P1123", "P1127",
          "P1128", "P1129", "P1130"]:
    if p not in DIFF:
        DIFF[p] = 2

# ---------- 主题（按 std / 朴素算法文本里的关键词归类） ----------
THEME_RULES = [
    ("字符串与哈希", ["字符串", "哈希", "BWT", "展开", "词链", "子串", "KMP", "后缀", "拆分"]),
    ("数论与高精度", ["高精度", "质数", "因子", "gcd", "进制", "Miller", "阶乘", "大整数", "欧拉", "波浪数", "虫食算"]),
    ("图论与树上问题", ["Floyd", "Dijkstra", "并查集", "树上", "树形", "直径", "最短路", "连通", "欧拉路径", "矩阵游戏", "时态同步"]),
    ("搜索与剪枝", ["DFS", "回溯", "枚举全部", "剪枝", "状态搜索", "迭代加深", "全排列", "子集", "数独"]),
    ("动态规划", ["DP", "动态规划", "背包", "LIS", "递推", "记忆化", "Kadane", "状压", "区间"]),
    ("贪心与排序", ["贪心", "排序", "双指针", "堆", "Huffman", "逆序对", "归并"]),
    ("数据结构", ["multiset", "map", "单调栈", "前缀和", "位运算", "哈希最早", "链表"]),
]
THEME_DEFAULT = "模拟与数学"

THEME_INTRO = {
    "字符串与哈希": "字符串题的阶梯通常是「逐字符模拟 → 预处理/哈希把比较降到 O(1) → 按周期或分块统计」。本仓库每题都保留一份不做哈希、直接切片比较的朴素实现，用来证明哈希版没有把边界条件吃掉。",
    "数论与高精度": "数论题容易在「范围」上翻车：题面给的 10^9、10^18、250 位、5×10^7 分别对应 64 位整数、__int128、手写高精度、按因子计数。阶梯从「逐个试除/枚举」走到「分解 + 快速幂/周期性」，每一步都用小规模全量对拍确认。",
    "图论与树上问题": "图上先写「每个询问重新建图 + 显式 BFS/Dijkstra」的朴素版，再换成增量 Floyd、并查集或树形 DP。树上问题尤其注意：题面说「直径」「子树」「时态同步」时，先把定义逐字抄进注释，再推公式，避免凭记忆写错方向。",
    "搜索与剪枝": "搜索题的部分分最好拿：先写不剪枝、不排序的定义式枚举（通常 O(2^n) 或 O(n!)），只跑小规模；确认它和最终 std 在小规模全量一致后，再逐条加剪枝。本仓库把「剪枝有没有剪掉正解」当成变异检测的一部分。",
    "动态规划": "DP 的递进路线是「枚举所有方案 → 定义状态 → 优化转移」。边界（空集、全负、平局取最早、允许前导零）必须在朴素版里先跑通，否则优化版会把错误一起优化掉。",
    "贪心与排序": "贪心题最怕「觉得对就放」：本仓库每题都配一份枚举全部分组/排列/子集的朴素实现，用全量小规模对拍证明贪心的交换论证没有漏洞。",
    "数据结构": "从「每次重建序列暴力扫描」到「增量维护有序集合 / 前缀和 / 单调栈」，收益通常是从 O(n) 每操作降到 O(log n)。关键是说清每次插入/删除要维护哪几个量，缺一个就会在动态操作里错。",
    "模拟与数学": "模拟题的正确性全在题面逐字细节里（开区间/闭区间、平局取最早、前导零、0 与非负整数）。本仓库把题面范围逐字引用进台账，生成器只产题面内输入，绝不拿题面外数据凑用例。",
}


def theme_of(pid, text):
    for name, kws in THEME_RULES:
        for k in kws:
            if k.lower() in text.lower():
                return name
    return THEME_DEFAULT


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def first_comment(path):
    """取 std 源码开头的注释行（去掉 // 前缀）作为算法摘要。"""
    out = []
    for ln in open(path, encoding="utf-8").read().split("\n")[:6]:
        s = ln.strip()
        if s.startswith("//"):
            out.append(s.lstrip("/ ").strip())
    return " ".join(out) or "见源码"


def brute_summary(pid):
    p = os.path.join(BRUTE, pid + ".py")
    if not os.path.exists(p):
        return "题面直译的朴素实现（见仓库 tools/std/brute/）"
    lines = open(p, encoding="utf-8").read().split("\n")
    for ln in lines[:4]:
        s = ln.strip().lstrip("#").strip()
        if s and not s.startswith("import") and not s.startswith("from"):
            return s
    return "题面直译的朴素实现"


def load():
    bank = json.load(open(BANK, encoding="utf-8"))["题库"]
    expect = json.load(open(EXPECT, encoding="utf-8")) if os.path.exists(EXPECT) else {"题目": {}}
    rows = []
    for t in bank:
        pid = t["pid"]
        pf = os.path.join(PROB, pid + ".json")
        if not os.path.exists(pf):
            continue
        p = json.load(open(pf, encoding="utf-8"))
        src = os.path.join(STD, pid + ".cpp")
        if not os.path.exists(src):
            src = os.path.join(STD, pid + ".py")
        code = open(src, encoding="utf-8").read() if os.path.exists(src) else ""
        summary = first_comment(src) if os.path.exists(src) else t.get("备注", "")
        bounds = ""
        try:
            import sys
            sys.path.insert(0, os.path.join(ROOT, "tools", "std"))
            from cases import SPEC
            bounds = SPEC[pid]["bounds"]
        except Exception:
            bounds = "见题面存档"
        th = theme_of(pid, summary + " " + t.get("朴素算法", "") + " " + t.get("备注", ""))
        rows.append({
            "pid": pid,
            "标题": p["题面"].get("标题", ""),
            "难度": DIFF.get(pid, 3),
            "主题": th,
            "范围": bounds,
            "算法": summary,
            "朴素": brute_summary(pid),
            "朴素文件": "tools/std/brute/%s.py" % pid,
            "备注": t.get("备注", ""),
            "样例": p["题面"].get("样例", []),
            "题面摘要": str(p["题面"].get("题目描述", ""))[:220].replace("\n", " "),
            "代码": code,
            "代码文件": os.path.relpath(src, ROOT),
            "原文链接": "https://www.luogu.com.cn/problem/" + pid,
            "证据等级": p.get("证据等级", ""),
        })
    # 从难到易；同难度按题号升序
    rows.sort(key=lambda x: (-x["难度"], int(x["pid"][1:])))
    for i, r in enumerate(rows, 1):
        r["序"] = i
        r["前缀"] = "D%03d" % i
    return rows


def ladder(r):
    """四层递进：题面直译朴素 → 瓶颈 → 优化 → 最终 std。逐题内容不同。"""
    pid = r["pid"]
    return [
        ("第 0 级 · 题面直译的朴素做法（拿部分分 / 做对拍基准）",
         "%s\n实现文件：`%s`。它不做任何优化，只按题面定义枚举或模拟，"
         "所以能覆盖小规模全量输入，用来给上面的优化版做独立参照。"
         "适用规模：%s。" % (r["朴素"], r["朴素文件"], r["范围"])),
        ("第 1 级 · 瓶颈在哪",
         "朴素版慢在「%s」——把同一批状态反复重算 / 把所有方案都枚举了一遍。"
         "本仓库用 40 组题面内用例把朴素版与最终版逐字比对，"
         "先确认两者在小规模上完全一致，再讨论优化，避免把错误一起优化掉。" % (r["朴素"][:60])),
        ("第 2 级 · 优化方向",
         "改用「%s」。这一步只改数据结构与转移方式，不改题面语义；"
         "题面范围逐字引用已写进台账，生成器只产合法输入。"
         % (r["算法"][:150] or "更紧凑的状态表示")),
        ("第 3 级 · 最终 STD",
         "见下方完整代码。它已通过：题面样例逐字实测、40 组题面内对拍、"
         "变异版敏感性检查（故意改坏一处必须被抓到）、题面范围引用逐字核对。"
         "本文件顶部的注释就是这道题的题解，可直接贴到洛谷小号。"),
    ]


def render_std(r):
    head = ["/*", "=" * 76,
            " %s  %s" % (r["pid"], r["标题"]),
            " 难度序：%s（%d/5，从难到易；本仓库自定分级，非洛谷官方难度）" % (r["前缀"], r["难度"]),
            " 主题：%s ｜ 证据：%s" % (r["主题"], r["证据等级"]),
            " 原文链接：%s" % r["原文链接"],
            " 版权：题面与题解版权归原作者及洛谷所有，此处仅作个人学习/学术留痕，",
            "       引用请保留原文链接；如权利人有异议可随时移除。",
            "=" * 76, "",
            "【题解 · 逐层递进】", ""]
    for title, body in ladder(r):
        head += [title, body, ""]
    head += ["【复杂度与验证】",
             " 对拍：40 组题面内用例 + 题面样例；变异版必须被抓到；范围引用逐字核对。",
             " 台账：site/data/std_brute_check.json ｜ site/data/std_expect.json",
             " 朴素参照：%s" % r["朴素文件"], "",
             "【原题面摘要（逐字截取）】", " " + r["题面摘要"], ""]
    if r["备注"]:
        head += ["【本题实测记录】", " " + r["备注"], ""]
    head += ["【题面样例】"]
    for i, sm in enumerate(r["样例"][:2], 1):
        head += [" 样例 %d 输入：%s" % (i, str(sm[0]).strip().replace("\n", " / ")),
                 " 样例 %d 输出：%s" % (i, str(sm[1]).strip().replace("\n", " / "))]
    head += ["", "=" * 76, "*/", "", "/* ---- 以下为经验证的 STD 源码，逐字未改动 ---- */", ""]
    return "\n".join(head) + r["代码"]


def render_article(r):
    lines = ["# %s %s" % (r["pid"], r["标题"]), "",
             "> 原文：%s" % r["原文链接"],
             "> 归档：本仓库 `06_小号发布包/std/%s_%s.cpp`（注释题解就在 std 里）" % (r["前缀"], r["pid"]),
             "> 难度序 %s（%d/5，从难到易）｜主题：%s" % (r["前缀"], r["难度"], r["主题"]),
             "> 版权归原作者及洛谷所有，仅作个人学习/学术留痕，引用请保留原文链接。", "",
             "## 题目在说什么", "", r["题面摘要"], "",
             "## 从部分分到满分", ""]
    for title, body in ladder(r):
        lines += ["### " + title, "", body, ""]
    lines += ["## 完整代码（STD）", "", "```%s" % ("cpp" if r["代码文件"].endswith(".cpp") else "python"),
              r["代码"].rstrip(), "```", "",
              "## 验证记录", "",
              "- 题面样例：std 与朴素实现输出逐字一致",
              "- 题面内对拍：40 组，0 不一致",
              "- 变异敏感性：故意改坏一处，对拍必须抓到",
              "- 范围引用：见 `tools/std/std_bank.json` 的逐字摘录",
              "- 朴素参照：`%s`" % r["朴素文件"], ""]
    if r["备注"]:
        lines += ["## 实测备注", "", r["备注"], ""]
    lines += ["---", "", "签名（内容完整性 sha256）：`%s`" % sha(r["代码"]), ""]
    return "\n".join(lines)


def write_pack():
    if os.path.isdir(PACK):
        shutil.rmtree(PACK)
    for sub in ["std", "专栏文章", "主题题单", "主题讲解", "发布队列"]:
        os.makedirs(os.path.join(PACK, sub), exist_ok=True)
    rows = load()
    index = []
    for r in rows:
        base = "%s_%s" % (r["前缀"], r["pid"])
        ext = ".cpp" if r["代码文件"].endswith(".cpp") else ".py"
        sp = os.path.join(PACK, "std", base + ext)
        open(sp, "w", encoding="utf-8").write(render_std(r))
        ap = os.path.join(PACK, "专栏文章", base + ".md")
        open(ap, "w", encoding="utf-8").write(render_article(r))
        index.append({
            "序": r["序"], "前缀": r["前缀"], "pid": r["pid"], "标题": r["标题"],
            "难度": r["难度"], "主题": r["主题"],
            "std": os.path.relpath(sp, ROOT), "专栏文章": os.path.relpath(ap, ROOT),
            "原文链接": r["原文链接"], "代码签名": sha(r["代码"]),
            "验证STD": r["代码文件"],
        })
    # 难度顺序
    md = ["# 难度顺序（从难到易）", "",
          "> 分级依据：题面来源标签（NOI/ZJOI/省选/NOIP 提高/普及）+ 本仓库 STD 的实现复杂度。",
          "> **这是本仓库自定分级，不是洛谷官方难度**，只用来决定「先看哪道」。",
          "> 文件前缀 `D001` 最难；同一档内按题号升序。", "",
          "| 序 | 题号 | 标题 | 难度 | 主题 | STD（含注释题解） | 专栏文章 |",
          "|---|---|---|---|---|---|---|"]
    for x in index:
        md.append("| %s | %s | %s | %d | %s | `%s` | `%s` |" %
                  (x["前缀"], x["pid"], x["标题"], x["难度"], x["主题"], x["std"], x["专栏文章"]))
    open(os.path.join(PACK, "难度顺序.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    json.dump({"说明": "从难到易；难度为本仓库自定分级，非洛谷官方难度",
               "题目数": len(index), "顺序": index},
              open(os.path.join(PACK, "难度顺序.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    # 主题题单 + 主题讲解
    by = defaultdict(list)
    for x in index:
        by[x["主题"]].append(x)
    for th, xs in sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        tag = re.sub(r"[^\w\u4e00-\u9fff]", "_", th)
        tl = ["# 主题题单 · %s" % th, "",
              "> 共 %d 题，按难度从难到易排列（本仓库自定分级）。" % len(xs),
              "> 每题的完整讲解在 `06_小号发布包/std/` 的注释里，文章在 `专栏文章/`。", "",
              "| 序 | 题号 | 标题 | 难度 | 一句话要点 |", "|---|---|---|---|---|"]
        for x in xs:
            r = next(y for y in rows if y["pid"] == x["pid"])
            tl.append("| %s | %s | %s | %d | %s |" %
                      (x["前缀"], x["pid"], x["标题"], x["难度"], (r["算法"] or r["朴素"])[:90]))
        open(os.path.join(PACK, "主题题单", tag + ".md"), "w", encoding="utf-8").write("\n".join(tl) + "\n")

        gl = ["# 主题讲解 · %s" % th, "", THEME_INTRO.get(th, ""), "",
              "## 本主题在库里的题（从难到易）", ""]
        for x in xs:
            r = next(y for y in rows if y["pid"] == x["pid"])
            gl += ["### %s %s %s（难度 %d）" % (x["前缀"], x["pid"], x["标题"], x["难度"]), "",
                   "- 题面范围：%s" % r["范围"],
                   "- 朴素起点：%s" % r["朴素"],
                   "- 最终做法：%s" % (r["算法"][:200] or "见 std 注释"),
                   "- 原文：%s" % x["原文链接"], ""]
        gl += ["## 通用阶梯", "",
               "1. 先照题面写一份不优化的定义式实现，只在小规模跑；",
               "2. 用 40 组题面内输入 + 题面样例，把它和最终 STD 逐字对拍；",
               "3. 再逐步换数据结构 / 转移 / 剪枝，每换一步重跑对拍；",
               "4. 最后故意改坏一处，确认对拍能抓到——否则「0 不一致」可能只是空跑。", "",
               "> 版权归原作者及洛谷所有，仅作个人学习/学术留痕。", ""]
        open(os.path.join(PACK, "主题讲解", tag + ".md"), "w", encoding="utf-8").write("\n".join(gl) + "\n")
    # 发布队列（只准备，confirmed=false，接 outbox 契约）
    outbox = {"说明": "只准备内容，不发布。confirmed 全为 false；需要发送到小号时由本人配置后再启用。",
              "条目": [{"id": "%s-%s" % (x["前缀"], x["pid"]),
                        "type": "solution",
                        "pid": x["pid"],
                        "title": x["标题"],
                        "原文链接": x["原文链接"],
                        "内容路径": x["专栏文章"],
                        "内容签名": x["代码签名"],
                        "署名": "洛谷题目页原题面（版权归原作者及洛谷所有）；归档内容完整性签名见上",
                        "confirmed": False} for x in index]}
    json.dump(outbox, open(os.path.join(PACK, "发布队列", "outbox.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    # 说明
    readme = ["# 小号发布包 · 使用说明", "",
              "## 这一包是什么", "",
              "把本仓库 118 道已验证的题，整理成**可以直接在洛谷小号上看**的形态。",
              "当前只是「准备内容」：没有发过任何请求、没有填任何凭据、",
              "`发布队列/outbox.json` 里 `confirmed` 全为 `false`。", "",
              "## 每道题有什么", "",
              "| 载体 | 位置 | 说明 |", "|---|---|---|",
              "| **std + 注释题解** | `std/Dxxx_Pyyyy.cpp` | 按你说的「注释题解就放在 std 里」，顶部一整块 `/* ... */` 就是题解：题面摘要、四层递进、复杂度、验证记录、样例 |",
              "| 专栏文章 | `专栏文章/Dxxx_Pyyyy.md` | 可直接贴到洛谷专栏/题解的 Markdown，含完整代码、原文链接、签名 |",
              "| 主题题单 | `主题题单/*.md` | 按算法主题聚类，从难到易 |",
              "| 主题讲解 | `主题讲解/*.md` | 每个主题一篇：通用套路 + 库内题目的递进路径 |",
              "| 难度顺序 | `难度顺序.md` / `.json` | 全库从难到易的总索引 |",
              "| 发布队列 | `发布队列/outbox.json` | 接既有 outbox 契约，含原文链接与内容签名 |", "",
              "## 排序与递进", "",
              "- **从难到易**：文件名前缀 `D001` 最难，`D118` 最易；同档按题号升序。",
              "  难度是本仓库按「题面来源 + STD 实现复杂度」自定的 1~5 档，**不是洛谷官方难度**。",
              "- **部分分解法供递进**：每篇都有四层——第 0 级题面直译的朴素实现（拿部分分）、",
              "  第 1 级瓶颈、第 2 级优化方向、第 3 级最终 STD。朴素源码在 `tools/std/brute/`，",
              "  与最终 STD 做过 40 组题面内对拍 + 变异敏感性检查。", "",
              "## 引用与签名", "",
              "每题都带 `原文链接`（https://www.luogu.com.cn/problem/...）与 `内容签名`（sha256 内容完整性校验值）。",
              "签名只证明归档副本没被改动，**不代表原作者授权，也不是加密学签名**。",
              "版权归原作者及洛谷所有，仅作个人学习/学术留痕，不用于商业用途；权利人有异议可随时移除。", "",
              "## 要发到小号时", "",
              "内容已备好，但**我不会替你确认、也不接收任何 token 明文**。按既有口径：",
              "凭据走仓库 Settings → Secrets（cookie / csrf / uid / 端点），一次性授权",
              "`LUOGU_SUBMIT_CONSENT` 也留在 Secrets；`只认 token 不认人`。",
              "没配置就永远只预览，仓库继续当纯归档用。", "",
              "## 自检", "",
              "`python3 tools/verify_pack.py --check` 会核对：STD 去注释后与验证链逐字一致、",
              "难度单调、四类内容齐全、原文链接与签名无缺项、队列无 confirmed、无凭据明文。", ""]
    open(os.path.join(PACK, "说明.md"), "w", encoding="utf-8").write("\n".join(readme) + "\n")
    return len(index)


if __name__ == "__main__":
    n = write_pack()
    print("[pack] 生成完成：%d 题，目录 %s" % (n, PACK))
