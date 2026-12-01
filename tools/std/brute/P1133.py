# P1133 朴素（**枚举全部 3^n 种高度方案**，逐个检查环上每个位置是否为峰或谷）：
# 不做 DP；对拍限 n≤8（如实标注，题面 n 为偶数）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; idx = 1
    v = [d[idx+3*i:idx+3*i+3] for i in range(n)]
    best = None
    for hs in itertools.product((0,1,2), repeat=n):
        ok = True
        for i in range(n):
            l, r = hs[(i-1)%n], hs[(i+1)%n]
            if not ((hs[i]>l and hs[i]>r) or (hs[i]<l and hs[i]<r)): ok=False; break
        if ok:
            s = sum(v[i][hs[i]] for i in range(n))
            if best is None or s > best: best = s
    print(best if best is not None else 0)

if __name__ == "__main__": main()
