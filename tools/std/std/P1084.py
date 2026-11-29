# P1084 疫情控制 · std（二分答案 + 树上倍增强行上提 + 贪心匹配未覆盖的根儿子）：
# 题面逐字：检查点不能设在首都；每支军队在城市间移动、只能在一个城市设检查点；
# 目标是从首都到每个叶子的每条路径上至少有一个检查点；不同军队同时移动，求最短时间。
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0]); idx = 1
    adj = [[] for _ in range(n+1)]
    edges_sum = 0
    for _ in range(n-1):
        u, v, w = int(data[idx]), int(data[idx+1]), int(data[idx+2]); idx += 3
        adj[u].append((v,w)); adj[v].append((u,w)); edges_sum += w
    m = int(data[idx]); idx += 1
    army = [int(data[idx+i]) for i in range(m)]
    # --- 根 1 的父子/深度/边权 ---
    LOG = 1
    while (1 << LOG) <= n: LOG += 1
    LOG += 1
    fa = [[0]*(n+1) for _ in range(LOG)]
    dd = [[0]*(n+1) for _ in range(LOG)]
    dep = [0]*(n+1); dep[1] = 1
    parent = [0]*(n+1); children = [[] for _ in range(n+1)]
    root_edge = {}; root_son = {}
    q = deque([1]); order = [1]; seen = [False]*(n+1); seen[1] = True
    while q:
        u = q.popleft()
        for v, w in adj[u]:
            if seen[v]: continue
            seen[v] = True; parent[v] = u; children[u].append(v)
            dep[v] = dep[u]+1; fa[0][v] = u; dd[0][v] = w
            if u == 1: root_edge[v] = w; root_son[v] = v
            else: root_edge[v] = root_edge[u]; root_son[v] = root_son[u]
            order.append(v); q.append(v)
    for k in range(1, LOG):
        for u in range(1, n+1):
            mid = fa[k-1][u]
            if mid:
                fa[k][u] = fa[k-1][mid]
                dd[k][u] = dd[k-1][u] + dd[k-1][mid]
    is_leaf = [len(children[u]) == 0 for u in range(n+1)]
    def covered(u, P):
        if u in P: return True
        if is_leaf[u]: return False
        return all(covered(v, P) for v in children[u])
    def check(T):
        P = set(); at_root = []          # (剩余时间, 来自的根儿子)
        for c in army:
            u = c; used = 0
            for k in range(LOG-1, -1, -1):
                anc = fa[k][u]
                if anc and used + dd[k][u] <= T:
                    used += dd[k][u]; u = anc
            if u == 1:
                at_root.append((T - used, root_son[c]))
            else:
                P.add(u)
        # 只有根的直接儿子子树需要「跨子树调兵」覆盖；深层节点由 covered() 递归处理
        need = {s: root_edge[s] for s in children[1] if not covered(s, P)}
        pool = []
        for rest, son in at_root:
            if son in need and rest < need[son]:
                del need[son]            # 回防自己的子树更划算
            else:
                pool.append(rest)
        pool.sort(); reqs = sorted(need.values())
        i = j = 0
        while i < len(pool) and j < len(reqs):
            if pool[i] >= reqs[j]: j += 1
            i += 1
        return j == len(reqs)
    if not check(edges_sum):
        print(-1); return
    lo, hi = 0, edges_sum
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid): hi = mid
        else: lo = mid + 1
    print(lo)

if __name__ == "__main__": main()
