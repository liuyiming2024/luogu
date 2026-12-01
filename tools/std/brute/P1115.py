# P1115 朴素（枚举全部 [i,j] 区间，用前缀和 O(1) 求和；不用 Kadane DP）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a = d[1:1+n]
    pre = [0]*(n+1)
    for i in range(n): pre[i+1] = pre[i] + a[i]
    best = None
    for i in range(n):
        for j in range(i+1, n+1):
            v = pre[j] - pre[i]
            if best is None or v > best: best = v
    print(best)

if __name__ == "__main__": main()
