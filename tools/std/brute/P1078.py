# P1078 朴素（**BFS 状态搜索**，状态 = (国家, 已学文化 frozenset)，与 std 的 DFS 不同）：
# 用队列逐层扩展全部可达状态，记录到每个状态的最短距离，最后取到达 T 的最小值。
# 疑似错题，对拍只在 N≤6 小规模构造数据上做（如实标注）。
import sys
from collections import deque

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, K, M, S, T = d[:5]; idx = 5
    C = [0] + d[idx:idx+N]; idx += N
    a = [[0]*(K+1) for _ in range(K+1)]
    for i in range(1, K+1):
        for j in range(1, K+1): a[i][j] = d[idx]; idx += 1
    adj = [[] for _ in range(N+1)]
    for _ in range(M):
        u, v, w = d[idx], d[idx+1], d[idx+2]; idx += 3
        adj[u].append((v,w)); adj[v].append((u,w))
    start = (S, frozenset([C[S]]))
    dist = {start: 0}; q = deque([start])
    best = None
    while q:
        u, learned = q.popleft(); cur = dist[(u,learned)]
        if u == T:
            if best is None or cur < best: best = cur
            continue
        for v, w in adj[u]:
            cv = C[v]
            if cv in learned: continue
            if any(a[cv][c] for c in learned): continue   # 目标国文化排斥已学文化
            st = (v, learned | frozenset([cv]))
            nd = cur + w
            if st not in dist or nd < dist[st]:
                dist[st] = nd; q.append(st)
    print(-1 if best is None else best)

if __name__ == "__main__": main()
