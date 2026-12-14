#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""STD ↔ 朴素算法对拍（本地，零外网）。

用户口径：「你自己所谓的 STD 就相当于你自己的题面进度，你也要对朴素算法进行对拍」。
即：每有一份可核对的题面 → 配一份独立正确解(std) + 一份**按题面直译的朴素算法**；
两者在题面内输入上逐字对跑，不能只跟自己比。

纪律（沿用项目一贯）：
  · 朴素算法必须和 std 是不同实现（源码不同 + 算法关键词不同），防止自对拍
  · 题面样例两者必须一致且等于题面期望
  · 全部对拍用例 0 不一致才算通过
  · **变异必须被抓到**：每题自动生成一个故意改坏的朴素版，若与 std 仍全一致 → FAIL
  · 指数级朴素算法如实标注对拍规模（n≤10 / n≤100 / n,m≤8），不假装全范围

产物：site/data/std_brute_check.json（上页，只读台账）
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
import os, sys, json, re, hashlib, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import runner, cases as cg, std_eval, problem_gate

REPO = _dr()  # 分库
OUT = os.path.join(REPO, "site", "data", "std_brute_check.json")

BRUTE_LANG = {"P1001": "python", "P1022": "python", "P1026": "python",
              "P1034": "python", "P1036": "python", "P1037": "python",
              "P1039": "python", "P1040": "python", "P1041": "python",
              "P1042": "python", "P1043": "python", "P1045": "python",
              "P1046": "python", "P1047": "python", "P1048": "python",
              "P1049": "python", "P1050": "python", "P1051": "python",
              "P1053": "python", "P1054": "python", "P1055": "python",
              "P1056": "python", "P1057": "python", "P1058": "python",
              "P1060": "python", "P1061": "python", "P1062": "python",
              "P1063": "python", "P1064": "python",
              "P1065": "python", "P1066": "python", "P1067": "python",
              "P1068": "python", "P1069": "python", "P1070": "python",
              "P1071": "python", "P1072": "python", "P1073": "python",
              "P1074": "python", "P1075": "python", "P1076": "python",
              "P1077": "python", "P1078": "python", "P1079": "python",
              "P1080": "python", "P1081": "python", "P1082": "python",
              "P1083": "python", "P1084": "python",
              "P1085": "python", "P1086": "python", "P1087": "python",
              "P1088": "python", "P1089": "python", "P1090": "python",
              "P1091": "python", "P1092": "python", "P1093": "python",
              "P1094": "python", "P1095": "python", "P1096": "python",
              "P1097": "python", "P1098": "python", "P1099": "python",
              "P1100": "python", "P1101": "python", "P1102": "python",
              "P1103": "python", "P1104": "python", "P1105": "python",
              "P1106": "python", "P1107": "python", "P1108": "python",
              "P1109": "python", "P1110": "python", "P1111": "python",
              "P1112": "python", "P1113": "python", "P1114": "python",
              "P1115": "python", "P1116": "python", "P1117": "python", "P1118": "python", "P1119": "python", "P1120": "python", "P1121": "python", "P1122": "python", "P1123": "python", "P1124": "python",
              "P1125": "python", "P1126": "python", "P1127": "python", "P1128": "python", "P1129": "python", "P1130": "python", "P1131": "python", "P1132": "python", "P1133": "python", "P1134": "python", "P1135": "python", "P1136": "python", "P1137": "python", "P1138": "python", "P1139": "python", "P1140": "python", "P1141": "python", "P1142": "python", "P1143": "python", "P1144": "python", "P1145": "python", "P1146": "python", "P1147": "python", "P1148": "python", "P1149": "python", "P1150": "python", "P1151": "python", "P1152": "python", "P1153": "python", "P1154": "python"}
BRUTE_EXT = {"P1001": ".py"}

NOTES21 = {"P1135": "N≤20 全量（Bellman-Ford 逐点松弛对 BFS 最短路）", "P1136": "N≤8、K≤3 全量（BFS 枚举全部交换可达串对逐位 DP）", "P1137": "N≤8、M≤12 全量（记忆化 DFS 枚举全部路径对 Kahn 最长路）", "P1138": "n≤30、值≤100 全量（值域逐格计数对排序去重）", "P1139": "n≤5 全量（迭代加深 DFS 枚举操作序列对 BFS 最短路）", "P1140": "串长≤6 全量（无记忆化递归枚举全部对齐对 DP）", "P1141": "n≤8、m≤5 全量（每询问单独 BFS 对整图连通块预处理）", "P1142": "n≤10 全量（三点共线三重循环对斜率归一化计数）", "P1143": "值≤10^6 全量（int(s,n) 解析 + divmod 对逐位累加）", "P1144": "N≤8、M≤14 全量（枚举全部简单路径计数对 BFS 分层计数）", "P1145": "k≤8 全量（显式 pop 完整模拟对淘汰下标公式）", "P1146": "N∈{2,4,6} 全量（状态 BFS 求最短操作序列对闭式构造）", "P1147": "M≤300（前缀和+二分对段长公式）", "P1148": "16 张计分牌随机分四家（逐张查表分组对按规则分支计分）", "P1149": "n≤18、A,B≤300 全量（逐字符查表对预计算火柴数数组）", "P1150": "n,k≤20 全量（逐根抽模拟对整批兑换）", "P1151": "K≤999 全量（字符串切片取整对按数位拆子数）", "P1152": "n≤30 全量（集合逐项核对对排序比对）", "P1153": "点数≤5 全量（枚举边子集判回路对枚举排列判简单多边形）", "P1154": "N≤8、S≤50 且 S_i 互异全量（排序余数相邻查重对集合查重）"}


def brute_path(pid):
    t = next(x for x in std_eval.load_bank()["题库"] if x["pid"] == pid)
    rel = t["朴素算法"].split("（")[0]
    return os.path.join(HERE, rel), BRUTE_LANG.get(pid, "cpp"), t


def scale_inputs(pid):
    """题面内输入；指数级朴素算法按真实能力缩小规模并如实标注。"""
    base = cg.cases(pid)
    if pid == "P1002":
        keep = [x for x in base if (lambda v: v[0] <= 8 and v[1] <= 8)(
            [int(y) for y in x.split()])]
        return keep[:14], "n,m≤8（朴素递归枚举路径，指数级）"
    if pid == "P1028":
        keep = [x for x in base if int(x.split()[0]) <= 100]
        return keep[:20], "n≤100（朴素递归枚举数列，指数级）"
    if pid == "P1044":
        return ["%d\n" % n for n in range(1, 11)], "n≤10（朴素枚举 push/pop 序列，指数级）"
    if pid == "P1003":
        return base[:20], "坐标 ≤64（朴素逐格涂色，网格上限 128，不假装全范围）"
    if pid == "P1024":
        return base[:16], "整数根构造（朴素 0.001 步长扫描，不二分）"
    if pid == "P1025":
        return [x for x in base if int(x.split()[0]) <= 30][:16], "n≤30（朴素 DFS 枚举非降序拆分，指数级）"
    if pid == "P1029":
        return [x for x in base if int(x.split()[1]) <= 2000][:16], "y0≤2000（朴素双重枚举 P,Q）"
    if pid == "P1030":
        return base[:20], "节点 ≤8（朴素显式建树 + 栈遍历）"
    if pid == "P1031":
        keep = [x for x in base if (lambda L: int(L[0]) <= 4 and
                sum(map(int, L[1].split())) <= 12)(x.strip().splitlines())]
        return keep[:12], "N≤4 且总数≤12（朴素 BFS 状态搜索，指数级）"
    if pid == "P1022":
        return base[:20], "题面内方程（朴素数值二分求根，200 次迭代）"
    if pid == "P1023":
        return base[:12], "价位表小规模（朴素显式销量表逐项算利润）"
    if pid == "P1026":
        return [x for x in base if int(x.strip().splitlines()[0].split()[1]) <= 3][:10], "p=1 且 k≤3（朴素枚举全部切点组合，组合数指数级）"
    if pid == "P1027":
        return base[:12], "S≤4（朴素 Floyd-Warshall 全源最短路，点数三次增长）"
    if pid == "P1032":
        return base[:12], "短串 + 2~3 条规则（朴素迭代加深 DFS）"
    if pid == "P1033":
        return base[:12], "位移网格 20001 点（数值扫描，非解析区间；用例避开临界边界）"
    if pid == "P1034":
        # 全量 40 组：曾在此抓到「区间 DP 对混合方向划分不精确」的真 bug，保留为回归检查点
        return base[:40], "n≤7、k≤4 全量（子集枚举 k^n + 显式矩形分离检查，精确解）"
    if pid == "P1035":
        return base[:15], "k=1..15 全量（朴素二分 + Kahan 补偿重算）"
    if pid == "P1036":
        return base[:16], "n≤12、k≤4（Python 组合枚举 + Miller-Rabin）"
    if pid == "P1037":
        return base[:20], "n≤8 位（Python BFS 闭包 + 原生大整数）"
    if pid == "P1038":
        return base[:20], "n≤8 的 DAG（反图 DFS 记忆化；输入层 U=0 避免阈值歧义）"
    if pid == "P1039":
        return base[:10], "M≤6（显式枚举 2^M 说谎者标签组合）"
    if pid == "P1040":
        return base[:16], "n≤8（递归枚举全部二叉树，Catalan 指数级）"
    if pid == "P1041":
        return base[:8], "n≤9 的小树（bitmask 状态搜索，指数级；疑似错题如实标注）"
    if pid == "P1042":
        return base[:20], "题面内记录（Python 递归切出最早完局）"
    if pid == "P1043":
        return base[:40], "n≤8、m≤3 全量（枚举起点×切点组合，指数级）"
    if pid == "P1045":
        return base[:40], "P≤20000 全量（Python 内置大整数展开，不假装覆盖 P<3100000）"
    if pid == "P1046":
        return base[:40], "题面内全量（排序 + 二分上界计数）"
    if pid == "P1047":
        return base[:40], "题面内全量（显式区间排序合并，不用差分）"
    if pid == "P1048":
        return base[:40], "M≤12 全量（枚举 2^M 子集，指数级）"
    if pid == "P1049":
        return base[:40], "题面内全量（集合 BFS 扩展可达体积，非 DP 数组）"
    if pid == "P1050":
        return base[:40], "k≤3 全量（逐次乘幂观察循环，状态数 10^k；不假装覆盖 k≤100）"
    if pid == "P1051":
        return base[:40], "题面内全量（规则表 + 生成器求和）"
    if pid == "P1052":
        return base[:40], "L≤300 全量（**不压缩**的原始坐标 DP，不假装覆盖 L≤10^9）"
    if pid == "P1053":
        return base[:40], "n≤30 全量（显式枚举方向×全部旋转，O(n²)；不假装覆盖 n≤50000）"
    if pid == "P1054":
        return base[:40], "构造式表达式全量（栈式优先级 + 精确大整数对递归下降模素数指纹）"
    if pid == "P1055":
        return base[:40], "题面内全量（按 '-' 分段 + zip 权重 + reduce）"
    if pid == "P1056":
        return base[:40], "M,N≤8 全量（枚举全部横/纵通道组合，不假装覆盖 M,N≤1000）"
    if pid == "P1057":
        return base[:40], "m≤12 全量（枚举 2^m 传球方向序列，不假装覆盖 m≤30）"
    if pid == "P1058":
        return base[:40], "m,n≤4、高度≤3 全量（逐像素反查 + 显式棱位置表，不假装覆盖 m,n≤50）"
    if pid == "P1060":
        return base[:40], "m≤12 全量（枚举 2^m 购买子集，不假装覆盖 m<25）"
    if pid == "P1061":
        return base[:40], "w≤6、t-s≤9 全量（枚举全部严格递增组合并排序）"
    if pid == "P1062":
        return base[:40], "k=3..15、10≤N≤1000 全量（枚举全部 k 幂子集和排序，不依赖二进制映射）"
    if pid == "P1063":
        return base[:40], "n≤6 全量（递归枚举全部相邻聚合顺序，不假装覆盖 n≤100）"
    if pid == "P1064":
        return base[:40], "m≤10 全量（枚举 2^m 子集 + 显式主件依赖检查，不假装覆盖 m≤60）"
    if pid == "P1065":
        return base[:40], "m,n≤4 全量（显式已占用区间列表对时间轴逐格标记）"
    if pid == "P1066":
        return base[:40], "k≤5、w≤60 全量（逐位 DP 构造严格递增串对组合数公式）"
    if pid == "P1067":
        return base[:40], "题面内全量（token 列表拼接对逐项拼串）"
    if pid == "P1068":
        return base[:40], "n≤30 全量（分数桶计数对一次全排序）"
    if pid == "P1069":
        return base[:40], "m1≤100、m2≤6 全量（直接模拟 S^t 被 M 整除，不假装覆盖 m2≤10000）"
    if pid == "P1070":
        return base[:40], "n≤6、m≤7、p≤4 全量（递归记忆化对正向填表 DP）"
    if pid == "P1071":
        return base[:40], "题面内全量（dict + 集合基数对双向数组映射）"
    if pid == "P1072":
        return base[:40], "b1≤3000 全量（逐个枚举全部正整数对约数试除）"
    if pid == "P1073":
        return base[:40], "n≤7、m≤12 全量（Bellman-Ford 逐边松弛对队列松弛）"
    if pid == "P1074":
        return base[:40], "合法终盘挖 2..5 空全量（行优先显式检查 DFS 对位掩码最少候选 DFS）"
    if pid == "P1075":
        return base[:40], "题面内全量（反向枚举最大小因子对正向最小因子）"
    if pid == "P1076":
        return base[:40], "N,M≤5、x≤200 全量（逐步走房间计数对取模定位）"
    if pid == "P1077":
        return base[:40], "n,m≤8、a_i≤5 全量（枚举全部组合对一维 DP）"
    if pid == "P1078":
        return base[:40], "N≤6、K≤4 全量（BFS 状态搜索对 DFS；疑似错题如实标注）"
    if pid == "P1079":
        return base[:40], "题面内全量（26×26 查表反解对密钥位移算术）"
    if pid == "P1080":
        return base[:40], "n≤6 全量（枚举全部 n! 排列对贪心 + 手写高精度）"
    if pid == "P1081":
        return base[:40], "n≤11、x≤60、m≤4 全量（逐步模拟对有序集合 + 倍增跳轮）"
    if pid == "P1082":
        return base[:40], "b≤5000 全量（逐个枚举 x 对扩展欧几里得）"
    if pid == "P1083":
        return base[:40], "n,m≤12 全量（逐订单逐天显式模拟对差分 + 二分）"
    if pid == "P1084":
        return base[:40], "n≤8、m≤3 全量（指数枚举检查点分配对二分 + 倍增 + 贪心）"
    if pid == "P1085":
        return base[:40], "7 行日程全量（全排序取首位对一次扫描维护最优）"
    if pid == "P1086":
        return base[:40], "M,N≤5 全量（逐单位时间单步模拟对闭式时间累加）；非零花生数互不相同"
    if pid == "P1087":
        return base[:40], "N≤6 全量（显式栈迭代后序对递归构造）"
    if pid == "P1088":
        return base[:40], "N≤7 全量（枚举全部 N! 排列定位对 STL next_permutation）；M 保证不越界"
    if pid == "P1089":
        return base[:40], "12 个月全量（逐张百元钞显式循环对整除一步算）"
    if pid == "P1090":
        return base[:40], "n≤9 全量（每轮线性扫描最小两堆对优先队列 Huffman）"
    if pid == "P1091":
        return base[:40], "n≤10 全量（枚举全部 2^n 子序列对 LIS/LDS DP）"
    if pid == "P1092":
        return base[:40], "n≤5 全量（枚举全部 n! 排列逐列验证对按列 DFS + 进位剪枝）；构造唯一解"
    if pid == "P1093":
        return base[:40], "n≤12 全量（选择排序逐次挑最优对一次排序）"
    if pid == "P1094":
        return base[:40], "n≤9 全量（回溯枚举全部分组方案对双指针贪心）"
    if pid == "P1095":
        return base[:40], "T≤20 全量（枚举闪烁/休息/跑步三元组对 DP）；不假装覆盖 T≤3×10^5"
    if pid == "P1096":
        return base[:40], "n∈[1,200] 全量（闭式 2^(n+1)−2 对手写高精度递推）"
    if pid == "P1097":
        return base[:40], "n≤15 全量（线性表查找已有键对 std::map）"
    if pid == "P1098":
        return base[:40], "串长≤20 全量（按 '-' 切段重组对逐字符扫描展开）"
    if pid == "P1099":
        return base[:40], "n≤9 全量（显式枚举路径结点求 D(v,F) 对垂足公式 + next 矩阵）"
    if pid == "P1100":
        return base[:40], "32 位无符号全量（二进制字符串交换对位运算）"
    if pid == "P1101":
        return base[:40], "n≤9 全量（整条 7 字符串比较对逐字符比对）"
    if pid == "P1102":
        return base[:40], "N≤20 全量（双重循环枚举有序位置对值计数 map）"
    if pid == "P1103":
        return base[:40], "n≤8 全量（枚举全部保留子集对选书 DP）"
    if pid == "P1104":
        return base[:40], "n≤8 全量（选择排序逐次挑最年长对一次排序）"
    if pid == "P1105":
        return base[:40], "N≤6 全量（显式遍历全部平台维护最优对降序排序取首个）"
    if pid == "P1106":
        return base[:40], "len≤10 全量（枚举全部删除位置组合对单调栈贪心）"
    if pid == "P1107":
        return base[:40], "N≤5、H≤12 全量（DAG 最长路记忆化 DFS 对递填 + 全局最优优化）"
    if pid == "P1108":
        return base[:40], "N≤10 全量（枚举全部 2^N 子序列去重对 DP 方案计数）"
    if pid == "P1109":
        return base[:40], "n≤8 全量（逐人搬运模拟对闭式公式）"
    if pid == "P1110":
        return base[:40], "n≤6、m≤10 全量（每次重建序列暴力双扫描对链表 + 双 multiset 增量维护）"
    if pid == "P1111":
        return base[:40], "N≤6、M≤10 全量（枚举时刻 + 重新建图 BFS 对并查集）"
    if pid == "P1112":
        return base[:40], "r≤9、R−L≤300 全量（逐数逐进制判定对按进制生成统计重数）"
    if pid == "P1113":
        return base[:40], "n≤7 全量（记忆化递归求最早完成时间对顺序递推）"
    if pid == "P1114":
        return base[:40], "n≤30 全量（双重循环枚举全部区间对前缀和哈希）"
    if pid == "P1115":
        return base[:40], "n≤12 全量（枚举全部 [i,j] 区间前缀和 Kadane）"
    if pid == "P1116":
        return base[:40], "N≤12 全量（双重循环数逆序对对归并排序）"
    if pid == "P1117":
        return base[:40], "T≤3、|S|≤10 全量（枚举所有子串所有拆分对哈希+分块差分）"
    if pid == "P1118":
        return base[:40], "N≤7 全量（枚举全部排列显式构造加法三角对二项式系数+升序 DFS）"
    if pid == "P1119":
        return base[:40], "N≤7、Q≤5 全量（每询问重新建图 + 线性 Dijkstra 对增量 Floyd）"
    if pid == "P1120":
        return base[:40], "n≤8 全量（不排序不剪枝回溯对降序 DFS + 三重剪枝）"
    if pid == "P1121":
        return base[:40], "n≤9 全量（枚举环上两段全部起止对 O(n) 公式）"
    if pid == "P1122":
        return base[:40], "n≤8 全量（枚举全部子集检查连通对树形 DP）"
    if pid == "P1123":
        return base[:40], "N,M≤3、T≤2 全量（枚举全部格子子集对逐行状压 DP）"
    if pid == "P1124":
        return base[:40], "n≤7 全量（枚举 L 全部字符排列正向验证对逐位 rank 自洽构造）"
    if pid == "P1125":
        return base[:40], "单词长≤15 全量（str.count + 试除全扫对频次表 + sqrt 试除）"
    if pid == "P1126":
        return base[:40], "N,M≤5 全量（Bellman-Ford 全状态松弛对 BFS）"
    if pid == "P1127":
        return base[:40], "n≤7 全量（枚举全部 n! 排列对贪心 + 欧拉路径可行性校验）"
    if pid == "P1128":
        return base[:40], "n≤8 全量（逐个枚举 m 试除数因子对 DFS 分解 + 高精度）"
    if pid == "P1129":
        return base[:40], "n≤5、T≤2 全量（枚举全部列排列对匈牙利完美匹配）"
    if pid == "P1130":
        return base[:40], "N≤6、M≤4 全量（枚举全部换组决策序列对逐阶段 DP）"
    if pid == "P1131":
        return base[:40], "n≤4、边权≤3 全量（枚举每条边增量检查叶子同步对树形 DP）"
    if pid == "P1132":
        return base[:40], "len(s)≤4、深度≤6 全量（逐询问 IDDFS 对一次 BFS 全图最短路）"
    if pid == "P1133":
        return base[:40], "n≤8 全量（枚举全部 3^n 方案对枚举前两棵 + DP + 环闭合）"
    if pid == "P1134":
        return base[:40], "N≤20 全量（Python 原生大整数算 N! 对去 2/5 因子末位乘法）"
    if pid in NOTES21:
        return base[:40], NOTES21[pid]
    return base[:40], "题面内全量（本题朴素算法多项式时间）"


def make_mutant(src, lang):
    """故意改坏朴素算法：数值输出 +1；匹配不到则多输出一行。"""
    t = open(src, encoding="utf-8").read()
    if lang == "python":
        # 不猜 print 语句形态：末尾追加一行额外输出，必然被逐行 normalize 抓到
        m = t.rstrip() + '\nprint("MUTANT")\n'
        ext = ".py"
    else:
        m = re.sub(r"cout\s*<<\s*([A-Za-z_][A-Za-z0-9_\[\]\(\)]*)\s*<<\s*'\\n'\s*;",
                   lambda x: "cout<<(" + x.group(1) + "+1)<<'\\n';", t, count=1)
        if m == t: m = t.replace("return 0;", 'cout<<"MUTANT\\n"; return 0;', 1)
        ext = ".cpp"
    assert m != t, "变异未生效"
    return m, ext


def mutant_fallback(src, lang):
    """兜底变异：末尾多输出一行（任何输出类型都能运行，必然被逐行 normalize 抓到）。"""
    t = open(src, encoding="utf-8").read().rstrip()
    if lang == "python":
        return t + '\nprint("MUTANT")\n', ".py"
    m = t.replace("return 0;", 'cout<<"MUTANT\\n"; return 0;', 1)
    if m == t: m = t + '\nint main(){cout<<"MUTANT\\n";}\n'
    return m, ".cpp"


def main():
    bank = std_eval.load_bank()["题库"]
    rows, total_cases, caught = [], 0, 0
    print("[brute] STD ↔ 朴素算法对拍 | %d 题（零外网）" % len(bank))
    ok = True
    with tempfile.TemporaryDirectory(prefix="brute_") as td:
        for t in bank:
            pid = t["pid"]
            bp, blang, _ = brute_path(pid)
            sp = os.path.join(HERE, t["std"])
            r = {"pid": pid, "std": t["std"], "brute": t.get("朴素算法", ""),
                 "checks": {}, "不一致": None, "verdict": ""}
            if not os.path.exists(bp):
                r["verdict"] = "FAIL 缺朴素算法"; ok = False; rows.append(r); continue
            # 1 不同实现
            r["checks"]["源码不同"] = (hashlib.sha256(open(sp, "rb").read()).hexdigest() !=
                                   hashlib.sha256(open(bp, "rb").read()).hexdigest())
            # 2 题面闸门（含朴素算法在位）
            g = problem_gate.gate(pid, verbose=False)
            r["checks"]["题面闸门"] = g["pass"]
            # 3 编译
            wd1, wd2 = os.path.join(td, pid + "s"), os.path.join(td, pid + "b")
            os.makedirs(wd1, exist_ok=True); os.makedirs(wd2, exist_ok=True)
            try:
                scmd = runner.compile_source(sp, t["lang"], wd1)
                bcmd = runner.compile_source(bp, blang, wd2)
            except Exception as e:
                r["verdict"] = "FAIL 编译 " + type(e).__name__; ok = False; rows.append(r); continue
            # 4 题面样例
            sm = cg.samples(pid)
            sm_bad = []
            for inp, exp in sm:
                a = runner.run_case(scmd, inp, 5.0)
                b = runner.run_case(bcmd, inp, 5.0)
                if (runner.normalize(a["out"]) != runner.normalize(exp) or
                    runner.normalize(b["out"]) != runner.normalize(exp)):
                    sm_bad.append({"in": inp[:60], "expect": exp[:60],
                                   "std": a["out"][:60], "brute": b["out"][:60]})
            r["checks"]["题面样例两者一致"] = (len(sm) > 0 and not sm_bad)
            r["checks"]["样例数"] = len(sm)
            # 5 题面内用例逐字对跑
            ins, note = scale_inputs(pid)
            r["规模说明"] = note
            bad = []
            for inp in ins:
                a = runner.run_case(scmd, inp, 5.0)
                b = runner.run_case(bcmd, inp, 5.0)
                if b["timed_out"] or b["rc"] != 0 or runner.normalize(a["out"]) != runner.normalize(b["out"]):
                    bad.append({"in": inp[:70], "std": a["out"][:70], "brute": b["out"][:70],
                                "rc": b["rc"]})
            r["不一致"] = len(bad)
            r["用例数"] = len(ins)
            r["checks"]["用例0不一致"] = (len(ins) > 0 and not bad)
            total_cases += len(ins)
            # 6 变异敏感性
            mut, ext = make_mutant(bp, blang)
            mp = os.path.join(td, pid + "_mut" + ext)
            open(mp, "w", encoding="utf-8").write(mut)
            mwd = os.path.join(td, pid + "m"); os.makedirs(mwd, exist_ok=True)
            try:
                try:
                    mcmd = runner.compile_source(mp, blang, mwd)
                except Exception:
                    # 数值 +1 变异对 string 输出会 CE；回退到「多输出一行」的可运行变异，
                    # 保证变异是「跑起来后被输出比对抓到」，而不是只靠编译失败。
                    m2, ext2 = mutant_fallback(bp, blang)
                    mp2 = os.path.join(td, pid + "_mut2" + ext2)
                    open(mp2, "w", encoding="utf-8").write(m2)
                    mwd2 = os.path.join(td, pid + "m2"); os.makedirs(mwd2, exist_ok=True)
                    mcmd = runner.compile_source(mp2, blang, mwd2)
                    r["checks"]["变异方式"] = "追加输出行（+1 变异 CE 后回退）"
                mhit = 0
                for inp in ins[:12]:
                    a = runner.run_case(scmd, inp, 5.0)
                    b = runner.run_case(mcmd, inp, 5.0)
                    if b["rc"] != 0 or b["timed_out"] or runner.normalize(a["out"]) != runner.normalize(b["out"]):
                        mhit += 1
                r["checks"]["变异步被抓到"] = mhit
                r["checks"]["变异抓到"] = mhit > 0
                if mhit > 0: caught += 1
            except Exception:
                r["checks"]["变异抓到"] = False
                r["checks"]["变异步被抓到"] = "两次变异均不可用"
                ok = False
            good = (r["checks"]["源码不同"] and r["checks"]["题面闸门"]
                    and r["checks"]["题面样例两者一致"] and r["checks"]["用例0不一致"]
                    and r["checks"]["变异抓到"])
            if not good: ok = False
            r["verdict"] = "PASS" if good else "FAIL"
            rows.append(r)
            print("  %-7s %-4s 用例 %-3d 不一致 %-2d 样例 %s 变异 %-3s | %s" %
                  (pid, r["verdict"], len(ins), len(bad),
                   "OK" if r["checks"]["题面样例两者一致"] else "BAD",
                   str(r["checks"]["变异步被抓到"]), note[:34]))

    doc = {"说明": "STD ↔ 朴素算法对拍台账。题面进度 = STD 进度；每题都要有独立朴素实现并通过逐字对跑。",
           "纪律": ["朴素算法必须与 std 不同实现（源码 sha256 不同）",
                    "题面样例两者一致且等于题面期望", "题面内用例 0 不一致",
                    "指数级朴素算法如实标注规模，不假装全范围",
                    "每题自动变异版必须被抓到（类对拍纪律）"],
           "生成时间": __import__("datetime").datetime.now(
               __import__("datetime").timezone.utc).isoformat(timespec="seconds"),
           "统计": {"题目数": len(rows), "PASS": sum(1 for x in rows if x["verdict"] == "PASS"),
                    "用例总数": total_cases, "变异抓到": caught},
           "条目": rows}
    from stable_write import stable_write
    stable_write(OUT, doc)
    print("[brute] → std_brute_check.json | PASS %d/%d | 用例 %d | 变异抓到 %d" %
          (doc["统计"]["PASS"], len(rows), total_cases, caught))
    print("结论：", "PASS · STD⊆题面存档，逐题朴素对拍全通过" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
