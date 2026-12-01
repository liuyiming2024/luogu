# P1103 朴素（**枚举全部 C(n, n−k) 个保留子集**，逐子集算相邻宽度差之和；不用 DP）：
# 组合数指数级，对拍限 n≤10（如实标注）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, k = d[0], d[1]; idx = 2
    books = [(d[idx+2*i], d[idx+2*i+1]) for i in range(n)]
    books.sort()
    w = [b[1] for b in books]
    keep = n - k
    best = 10**9
    for comb in itertools.combinations(range(n), keep):
        s = sum(abs(w[comb[t+1]] - w[comb[t]]) for t in range(keep-1))
        best = min(best, s)
    print(best)

if __name__ == "__main__": main()
