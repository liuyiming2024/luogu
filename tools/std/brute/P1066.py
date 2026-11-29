# P1066 朴素（**按题面定义逐位 DP 构造严格递增串**，不用组合数公式/不用 math.comb）：
# dp[c][last] = 已放 c 位、最后一位取值为 last 的方案数；逐位扩展 last'>last。
# 分别统计「不含短段 len=2..q」与「含短段 len=q+1，最高位 1..H」。
# 状态数 O(M^2·q)，对拍限 w≤200（如实标注，不假装覆盖 w≤3×10^4）。
import sys

def count_ways(lo, hi, length):
    """在 [lo,hi] 中选 length 个严格递增值的方案数（逐位 DP）。"""
    if length == 0: return 1
    if length > hi - lo + 1: return 0
    dp = {v: 1 for v in range(lo, hi+1)}
    for _ in range(1, length):
        nd = {}
        # 前缀和式转移：nd[v] = Σ_{u<v} dp[u]
        acc = 0
        for v in range(lo, hi+1):
            nd[v] = acc
            acc += dp.get(v, 0)
        dp = nd
    return sum(dp.values())

def main():
    k, w = map(int, sys.stdin.read().split())
    M = (1 << k) - 1
    q, r0 = divmod(w, k)
    H = (1 << r0) - 1 if r0 > 0 else 0
    ans = 0
    for ln in range(2, min(q, M) + 1):
        ans += count_ways(1, M, ln)
    if r0 > 0:
        for h in range(1, H + 1):
            ans += count_ways(h+1, M, q)
    print(ans)

if __name__ == "__main__": main()
