# P1144 最短路计数 · std：BFS 分层；首次到达置 cnt=cnt[u]，同层再次到达则累加（重边各自计一次），mod 100003。
import sys
from collections import deque
def main():
    d=sys.stdin.buffer.read().split(); N,M=int(d[0]),int(d[1]); g=[[] for _ in range(N+1)]
    it=iter(d[2:])
    for x,y in zip(it,it):
        x,y=int(x),int(y); g[x].append(y); g[y].append(x)
    MOD=100003; dist=[-1]*(N+1); cnt=[0]*(N+1); dist[1]=0; cnt[1]=1; q=deque([1])
    while q:
        u=q.popleft()
        for v in g[u]:
            if dist[v]<0: dist[v]=dist[u]+1; cnt[v]=cnt[u]%MOD; q.append(v)
            elif dist[v]==dist[u]+1: cnt[v]=(cnt[v]+cnt[u])%MOD
    sys.stdout.write("\n".join(str(cnt[i]%MOD) for i in range(1,N+1))+"\n")
main()
