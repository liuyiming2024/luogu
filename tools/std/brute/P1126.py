# P1126 朴素（**Bellman-Ford 式全状态反复松弛**，不用队列 BFS）：
# 枚举全部 (x,y,dir) 状态与全部 5 类动作，迭代 |V| 轮直到距离收敛。
# 与 std 的 BFS 扩展顺序是不同的实现路径；对拍限 N,M≤6（如实标注）。
import sys

def main():
    toks = sys.stdin.read().split()
    N, M = int(toks[0]), int(toks[1]); idx = 2
    g = [[0]*(M+1) for _ in range(N+1)]
    for i in range(1, N+1):
        for j in range(1, M+1): g[i][j] = int(toks[idx]); idx += 1
    sx, sy, tx, ty = (int(toks[idx+k]) for k in range(4)); idx += 4
    ch = toks[idx]
    ok = [[False]*(M+1) for _ in range(N+1)]
    for i in range(1, N):
        for j in range(1, M):
            ok[i][j] = (g[i][j]==0 and g[i+1][j]==0 and g[i][j+1]==0 and g[i+1][j+1]==0)
    dx, dy = (0,1,0,-1), (1,0,-1,0)
    sd = {'E':0,'S':1,'W':2,'N':3}[ch]
    INF = 10**9
    states = [(x,y,d) for x in range(1,N) for y in range(1,M) for d in range(4)]
    dist = {}
    for s in states: dist[s] = INF
    if 1<=sx<N and 1<=sy<M and ok[sx][sy]: dist[(sx,sy,sd)] = 0
    for _ in range(len(states)+1):
        changed = False
        for (x,y,d) in states:
            cur = dist[(x,y,d)]
            if cur >= INF: continue
            for nd in ((d+3)%4, (d+1)%4):
                if cur+1 < dist[(x,y,nd)]: dist[(x,y,nd)] = cur+1; changed = True
            for step in (1,2,3):
                good = True
                for k in range(1, step+1):
                    px, py = x+dx[d]*k, y+dy[d]*k
                    if not (1<=px<N and 1<=py<M and ok[px][py]): good=False; break
                if good:
                    ns = (x+dx[d]*step, y+dy[d]*step, d)
                    if ns in dist and cur+1 < dist[ns]: dist[ns] = cur+1; changed = True
        if not changed: break
    best = min((dist[(tx,ty,d)] for d in range(4) if (tx,ty,d) in dist), default=INF)
    print(-1 if best >= INF else best)

if __name__ == "__main__": main()
