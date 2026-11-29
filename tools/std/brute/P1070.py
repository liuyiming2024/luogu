# P1070 朴素（**递归记忆化**：状态 = 当前时刻，枚举下一轮起点工厂与行走次数）：
# 与 std 的「按时间正向填表 DP」是完全不同的实现路径（自顶向下 vs 自底向上）。
import sys
from functools import lru_cache

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, m, p = d[0], d[1], d[2]; idx = 3
    g = [[0]*(m+1) for _ in range(n)]
    for i in range(n):
        for t in range(1, m+1): g[i][t] = d[idx]; idx += 1
    cost = d[idx:idx+n]
    @lru_cache(None)
    def go(t):
        """从时刻 t 之后（即第 t+1 个单位时间起）能获得的最大额外净收益。"""
        if t >= m: return 0
        best = -10**9
        for s in range(n):
            gain = 0
            for L in range(1, min(p, m-t)+1):
                gain += g[(s+L-1) % n][t+L]
                best = max(best, -cost[s] + gain + go(t+L))
        return best
    print(go(0))

if __name__ == "__main__": main()
