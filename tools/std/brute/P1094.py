# P1094 朴素（**回溯枚举全部分组方案**，固定每次取最贵未分组件、枚举它的同组伙伴，记忆化）：
# 不用双指针贪心；对拍限 n≤10（状态数 2^n）。
import sys
from functools import lru_cache

def main():
    d = list(map(int, sys.stdin.read().split()))
    w, n = d[0], d[1]
    p = tuple(sorted(d[2:2+n]))
    @lru_cache(None)
    def rec(mask):
        if mask == 0: return 0
        # 取最贵的未分组件（编号最大且 bit 为 1）
        i = max(k for k in range(n) if mask >> k & 1)
        best = 1 + rec(mask ^ (1 << i))          # 单独一组
        for j in range(n):
            if (mask >> j & 1) and j != i and p[i] + p[j] <= w:
                best = min(best, 1 + rec(mask ^ (1 << i) ^ (1 << j)))
        return best
    print(rec((1 << n) - 1))

if __name__ == "__main__": main()
