# P1120 朴素（**枚举原长 L + 不排序、不剪枝的回溯**：按输入顺序逐根尝试放入当前棒，
# 用「已用集合」显式记录；与 std 的降序 + 三重剪枝是完全不同的搜索路径）：
# 指数级，对拍限 n≤8（如实标注）。
import sys
from functools import lru_cache

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a = d[1:1+n]
    total = sum(a)
    for L in range(max(a), total+1):
        if total % L: continue
        k = total // L
        @lru_cache(None)
        def rec(mask, cur):
            if mask == (1<<n)-1:
                return cur == 0
            for i in range(n):
                if mask >> i & 1: continue
                if cur + a[i] <= L:
                    nc = 0 if cur + a[i] == L else cur + a[i]
                    if rec(mask | (1<<i), nc): return True
            return False
        if rec(0, 0):
            print(L); return
    print(total)

if __name__ == "__main__": main()
