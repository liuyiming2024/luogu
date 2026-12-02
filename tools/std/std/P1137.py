# P1137 旅行计划 · std：DAG 最长路；Kahn 拓扑序上 dp[v]=max(dp[v],dp[u]+1)，边 x→y 表示 x 在 y 西。
import sys
from collections import deque
def main():
    d=sys.stdin.buffer.read().split(); N,M=int(d[0]),int(d[1])
    g=[[] for _ in range(N+1)]; indeg=[0]*(N+1); it=iter(d[2:])
    for x,y in zip(it,it):
        x,y=int(x),int(y); g[x].append(y); indeg[y]+=1
    dp=[1]*(N+1); q=deque(i for i in range(1,N+1) if indeg[i]==0)
    while q:
        u=q.popleft()
        for v in g[u]:
            if dp[v]<dp[u]+1: dp[v]=dp[u]+1
            indeg[v]-=1
            if indeg[v]==0: q.append(v)
    sys.stdout.write("\n".join(map(str,dp[1:]))+"\n")
main()
