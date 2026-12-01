# P1099 朴素（**显式枚举路径上的结点逐个求 D(v,F)**，不用垂足公式、不用 next 矩阵）：
# Floyd 求全源距离；用邻接表 DFS 恢复每条直径的结点序列；对段 [a,b] 显式遍历
# path[a..b] 上的每个结点 z，D(v,F)=min_z d[v][z]，ECC=max_v D(v,F)。
# 与 std 的公式法是完全不同的计算路径；对拍限 n≤12（如实标注）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, s = d[0], d[1]; idx = 2
    adj = [[] for _ in range(n)]
    INF = 10**15
    dist = [[INF]*n for _ in range(n)]
    for i in range(n): dist[i][i] = 0
    for _ in range(n-1):
        u, v, w = d[idx]-1, d[idx+1]-1, d[idx+2]; idx += 3
        adj[u].append((v,w)); adj[v].append((u,w))
        dist[u][v] = dist[v][u] = w
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    D = max(dist[i][j] for i in range(n) for j in range(n))
    def find_path(src, dst):
        stack = [(src, [src])]
        seen = {src}
        while stack:
            u, path = stack.pop()
            if u == dst: return path
            for v, w in adj[u]:
                if v not in seen:
                    seen.add(v); stack.append((v, path+[v]))
        return None
    best = INF
    for p in range(n):
        for q in range(n):
            if dist[p][q] != D: continue
            path = find_path(p, q)
            for a in range(len(path)):
                for b in range(a, len(path)+1):
                    A, B = path[a], path[b-1] if b > a else path[a]
                    if dist[A][B] > s: continue
                    nodes = path[a:b] if b > a else [path[a]]
                    ecc = 0
                    for v in range(n):
                        ecc = max(ecc, min(dist[v][z] for z in nodes))
                    best = min(best, ecc)
    print(best)

if __name__ == "__main__": main()
