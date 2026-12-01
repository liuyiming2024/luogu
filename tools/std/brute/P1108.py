# P1108 朴素（**枚举全部 2^N 子序列**，用集合对「价格队列」去重，再找最长并计数）：
# 不做 DP；对拍限 N≤14（如实标注）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N = d[0]; a = d[1:1+N]
    seqs = set()
    for mask in range(1, 1 << N):
        seq = tuple(a[i] for i in range(N) if mask >> i & 1)
        if all(seq[t] > seq[t+1] for t in range(len(seq)-1)):
            seqs.add(seq)
    if not seqs:
        print(0, 0); return
    L = max(len(s) for s in seqs)
    print(L, sum(1 for s in seqs if len(s) == L))

if __name__ == "__main__": main()
