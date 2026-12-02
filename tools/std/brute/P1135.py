# P1135 朴素：对全部楼层反复做 N 轮「逐点松弛」（Bellman-Ford 式），不建队列。
import sys
def main():
    d=sys.stdin.buffer.read().split(); N,A,B=int(d[0]),int(d[1]),int(d[2]); K=[0]+[int(x) for x in d[3:3+N]]
    INF=10**9; dist=[INF]*(N+1); dist[A]=0
    for _ in range(N+1):
        ch=False
        for u in range(1,N+1):
            if dist[u]==INF: continue
            for v in (u+K[u],u-K[u]):
                if 1<=v<=N and dist[v]>dist[u]+1:
                    dist[v]=dist[u]+1; ch=True
        if not ch: break
    print(-1 if dist[B]==INF else dist[B])
main()
