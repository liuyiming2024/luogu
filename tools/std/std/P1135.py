# P1135 奇怪的电梯 · std：建图后 BFS 最短路；每层 i 只能到 i±K_i，判界 1..N。
import sys
from collections import deque
def main():
    d=sys.stdin.buffer.read().split()
    N,A,B=int(d[0]),int(d[1]),int(d[2]); K=[0]+[int(x) for x in d[3:3+N]]
    dist=[-1]*(N+1); dist[A]=0; q=deque([A])
    while q:
        u=q.popleft()
        for v in (u+K[u], u-K[u]):
            if 1<=v<=N and dist[v]<0:
                dist[v]=dist[u]+1; q.append(v)
    print(dist[B])
main()
