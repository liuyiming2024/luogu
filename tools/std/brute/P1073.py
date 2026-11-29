# P1073 朴素（**Bellman-Ford 式逐边松弛迭代 n 轮**，不用队列/不用 BFS）：
# 与 std 的队列松弛是完全不同的实现路径；同样天然允许重复经过城市（题面样例 1→4→5→4→5）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, m = d[0], d[1]; idx = 2
    pr = [0] + d[idx:idx+n]; idx += n
    edges = []; redges = []
    for _ in range(m):
        x, y, z = d[idx], d[idx+1], d[idx+2]; idx += 3
        edges.append((x,y)); redges.append((y,x))
        if z == 2:
            edges.append((y,x)); redges.append((x,y))
    INF = 10**9
    dmin = [INF]*(n+1); dmin[1] = pr[1]
    for _ in range(n):
        changed = False
        for u, v in edges:
            if dmin[u] < INF:
                nv = min(dmin[u], pr[v])
                if nv < dmin[v]: dmin[v] = nv; changed = True
        if not changed: break
    dmax = [-INF]*(n+1); dmax[n] = pr[n]
    for _ in range(n):
        changed = False
        for u, v in redges:            # 反图边 (u,v) 表示原图 v→u
            if dmax[u] > -INF:
                nv = max(dmax[u], pr[v])
                if nv > dmax[v]: dmax[v] = nv; changed = True
        if not changed: break
    ans = 0
    for i in range(1, n+1):
        if dmin[i] < INF and dmax[i] > -INF:
            ans = max(ans, dmax[i] - dmin[i])
    print(ans)

if __name__ == "__main__": main()
