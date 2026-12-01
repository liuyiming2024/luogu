# P1122 朴素（**枚举全部 2^n 子集，检查连通后直接求和**；不做树形 DP）：
# 对拍限 n≤10（如实标注）。
import sys
from collections import deque

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; idx = 1
    a = d[idx:idx+n]; idx += n
    adj = [[] for _ in range(n)]
    for _ in range(n-1):
        u, v = d[idx]-1, d[idx+1]-1; idx += 2
        adj[u].append(v); adj[v].append(u)
    best = None
    for mask in range(1, 1<<n):
        nodes = [i for i in range(n) if mask >> i & 1]
        # 显式 BFS 检查连通
        vis = {nodes[0]}; q = deque([nodes[0]])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if (mask >> v & 1) and v not in vis: vis.add(v); q.append(v)
        if len(vis) == len(nodes):
            s = sum(a[i] for i in nodes)
            if best is None or s > best: best = s
    print(best)

if __name__ == "__main__": main()
