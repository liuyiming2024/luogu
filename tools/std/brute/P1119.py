# P1119 朴素（**每个询问重新建图 + 显式 Dijkstra（线性找最小）**，不做增量 Floyd）：
# 只把 t_i ≤ 询问时刻的村庄当作可用中间点；对拍限 N≤8、Q≤6。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, M = d[0], d[1]; idx = 2
    t = d[idx:idx+N]; idx += N
    edges = [(d[idx+3*q], d[idx+3*q+1], d[idx+3*q+2]) for q in range(M)]; idx += 3*M
    Q = d[idx]; idx += 1
    queries = [(d[idx+3*q], d[idx+3*q+1], d[idx+3*q+2]) for q in range(Q)]
    INF = 10**15
    out = []
    for x, y, tt in queries:
        if t[x] > tt or t[y] > tt:
            out.append("-1"); continue
        adj = [[] for _ in range(N)]
        for u, v, w in edges:
            if t[u] <= tt and t[v] <= tt:
                adj[u].append((v,w)); adj[v].append((u,w))
        dist = [INF]*N; dist[x] = 0; done = [False]*N
        for _ in range(N):
            u = -1
            for k in range(N):
                if not done[k] and (u < 0 or dist[k] < dist[u]): u = k
            if u < 0 or dist[u] >= INF: break
            done[u] = True
            for v, w in adj[u]:
                if dist[u] + w < dist[v]: dist[v] = dist[u] + w
        out.append(str(dist[y] if dist[y] < INF else -1))
    print("\n".join(out))

if __name__ == "__main__": main()
