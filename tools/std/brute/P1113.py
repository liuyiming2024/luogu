# P1113 朴素（**记忆化递归 DFS 求每项最早完成时间**，不是顺序递推）：
import sys
from functools import lru_cache

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; idx = 1
    length = {}; pre = {}
    for _ in range(n):
        i = d[idx]; length[i] = d[idx+1]; idx += 2
        ps = []
        while d[idx] != 0:
            ps.append(d[idx]); idx += 1
        idx += 1
        pre[i] = ps
    @lru_cache(None)
    def finish(i):
        return length[i] + max((finish(p) for p in pre[i]), default=0)
    print(max(finish(i) for i in range(1, n+1)))

if __name__ == "__main__": main()
