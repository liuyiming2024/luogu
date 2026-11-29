# P1084 朴素（**指数枚举检查点分配 + 全源 BFS 距离**，与 std 的倍增/贪心完全不同）：
# 二分时间 T，对每支军队枚举 T 内可达的非根城市；枚举所有军队的驻扎组合，
# 逐组合检查「根到每个叶子的路径都经过某检查点」。n≤10、m≤4 的小树（如实标注）。
import sys, itertools
from collections import deque

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; idx = 1
    adj = [[] for _ in range(n+1)]; esum = 0
    for _ in range(n-1):
        u, v, w = d[idx], d[idx+1], d[idx+2]; idx += 3
        adj[u].append((v,w)); adj[v].append((u,w)); esum += w
    m = d[idx]; idx += 1
    army = d[idx:idx+m]
    parent = [0]*(n+1); children = [[] for _ in range(n+1)]
    seen = [False]*(n+1); seen[1] = True; q = deque([1])
    while q:
        u = q.popleft()
        for v, w in adj[u]:
            if not seen[v]:
                seen[v] = True; parent[v] = u; children[u].append(v); q.append(v)
    dist = [[0]*(n+1) for _ in range(n+1)]
    for s in range(1, n+1):
        dq = deque([s]); vis = [False]*(n+1); vis[s] = True; dist[s][s] = 0
        while dq:
            u = dq.popleft()
            for v, w in adj[u]:
                if not vis[v]:
                    vis[v] = True; dist[s][v] = dist[s][u] + w; dq.append(v)
    leaves = [u for u in range(2, n+1) if not children[u]]
    def coverage_ok(P):
        # 从根 DFS，遇检查点即截断该分支
        st = [1]; ok = True
        while st:
            u = st.pop()
            if u in P: continue
            if u in leaves and u != 1: return False
            st.extend(children[u])
        return True
    def check(T):
        opts = [[v for v in range(2, n+1) if dist[c][v] <= T] for c in army]
        if any(not o for o in opts): return False
        for combo in itertools.product(*opts):
            if coverage_ok(set(combo)): return True
        return False
    if not check(esum):
        print(-1); return
    lo, hi = 0, esum
    while lo < hi:
        mid = (lo+hi)//2
        if check(mid): hi = mid
        else: lo = mid+1
    print(lo)

if __name__ == "__main__": main()
