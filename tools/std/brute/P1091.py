# P1091 朴素（**枚举全部 2^n 子序列**，逐个检查能否排成「严格升到峰顶再严格降」的合唱队形）：
# 不用 LIS/LDS DP；对拍限 n≤12。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; t = d[1:1+n]
    best = 0
    for mask in range(1, 1 << n):
        seq = [t[i] for i in range(n) if mask >> i & 1]
        L = len(seq)
        for p in range(L):             # 峰顶位置
            ok = True
            for j in range(p):
                if not (seq[j] < seq[j+1]): ok = False; break
            if ok:
                for j in range(p, L-1):
                    if not (seq[j] > seq[j+1]): ok = False; break
            if ok:
                best = max(best, L); break
    print(n - best)

if __name__ == "__main__": main()
