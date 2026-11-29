# P1080 朴素（**枚举全部 n! 排列**，用 Python 原生大整数逐排列算最大奖赏，取最小）：
# 完全不依赖贪心结论，也不手写高精度；指数级，对拍限 n≤7（如实标注）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a0, b0 = d[1], d[2]
    items = [(d[3+2*i], d[4+2*i]) for i in range(n)]
    best = None
    for perm in itertools.permutations(items):
        prod = a0; mx = 0
        for a, b in perm:
            mx = max(mx, prod // b)      # 前面所有人的乘积，不含自己
            prod *= a
        if best is None or mx < best: best = mx
    print(best)

if __name__ == "__main__": main()
