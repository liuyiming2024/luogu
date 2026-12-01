# P1111 朴素（**枚举每个出现过的时刻 t，重新建图并 BFS 检查全连通**，不用并查集）：
import sys
from collections import deque

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, M = d[0], d[1]; idx = 2
    edges = [(d[idx+3*q], d[idx+3*q+1], d[idx+3*q+2]) for q in range(M)]
    def connected(t):
        adj = [[] for _ in range(N+1)]
        for x, y, w in edges:
            if w <= t:
                adj[x].append(y); adj[y].append(x)
        vis = [False]*(N+1); vis[1] = True; q = deque([1]); cnt = 1
        while q:
            u = q.popleft()
            for v in adj[u]:
                if not vis[v]: vis[v] = True; cnt += 1; q.append(v)
        return cnt == N
    for t in sorted(set(w for _,_,w in edges)):
        if connected(t):
            print(t); return
    print(-1)

if __name__ == "__main__": main()
