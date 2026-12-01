# P1131 朴素（**枚举给每条边增加的时间（0..maxdist）**，逐一检查所有叶子是否同时到达，取总增量最小）：
# 不做树形 DP；对拍限 n≤5、边权≤4（如实标注）。
import sys, itertools
from collections import deque

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, S = d[0], d[1]; idx = 2
    edges = [(d[idx+3*q], d[idx+3*q+1], d[idx+3*q+2]) for q in range(n-1)]
    adj = [[] for _ in range(n+1)]
    for k,(u,v,w) in enumerate(edges):
        adj[u].append((v,k)); adj[v].append((u,k))
    # 显式 BFS 求 S 到各点距离 + 找叶子
    def dist_with(add):
        dd = [None]*(n+1); dd[S] = 0; q = deque([S])
        while q:
            u = q.popleft()
            for v,k in adj[u]:
                nd = dd[u] + edges[k][2] + add[k]
                if dd[v] is None or nd < dd[v]: dd[v] = nd; q.append(v)
        return dd
    base = dist_with([0]*len(edges))
    leaves = [u for u in range(1,n+1) if len(adj[u])==1 and u!=S]
    if not leaves: print(0); return
    maxd = max(base[u] for u in range(1,n+1) if base[u] is not None)
    best = None
    for add in itertools.product(range(0, maxd+2), repeat=len(edges)):
        dd = dist_with(add)
        if len(set(dd[u] for u in leaves)) == 1:
            s = sum(add)
            if best is None or s < best: best = s
    print(best if best is not None else 0)

if __name__ == "__main__": main()
