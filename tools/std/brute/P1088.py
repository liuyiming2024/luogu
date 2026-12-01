# P1088 朴素（**枚举全部 N! 排列并排序定位**，按题面「第 rank 个排列表示 rank」的定义直译）：
# 不用 next_permutation；对拍限 N≤8（8! = 40320）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, M = d[0], d[1]
    cur = tuple(d[2:2+N])
    allp = sorted(itertools.permutations(range(1, N+1)))
    rank = allp.index(cur)
    print(" ".join(map(str, allp[rank + M])))

if __name__ == "__main__": main()
