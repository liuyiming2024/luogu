# P1069 朴素（**直接按题面定义模拟 S^t 能被 M=m1^m2 整除的最小 t**，不做质因数分解）：
# 用 Python 原生大整数逐步乘 S 并判断 M | S^t，是真正独立的语义实现。
# 全量展开随 m2 增长，对拍限 m1≤100、m2≤6、S≤1000（如实标注）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N = d[0]; m1, m2 = d[1], d[2]
    S = d[3:3+N]
    M = m1 ** m2
    best = None
    for s in S:
        cur = 1
        found = None
        for t in range(1, 200):
            cur *= s
            if cur % M == 0:
                found = t; break
            if cur > M ** 2 and M > 1:   # 已不可能再「刚好整除」时提前止损（保守）
                pass
        if found is not None and (best is None or found < best):
            best = found
    print(-1 if best is None else best)

if __name__ == "__main__": main()
