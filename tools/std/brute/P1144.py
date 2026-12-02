# P1144 朴素：迭代加深枚举从 1 出发的全部简单路径（按边逐条走，重边各自计数），记录到每点的最短长度与条数。
import sys
from collections import defaultdict
def main():
    d=sys.stdin.buffer.read().split(); N,M=int(d[0]),int(d[1]); g=defaultdict(list)
    it=iter(d[2:])
    for x,y in zip(it,it):
        x,y=int(x),int(y); g[x].append(y); g[y].append(x)
    MOD=100003; lens=defaultdict(list)
    vis=[False]*(N+1); vis[1]=True
    def dfs(u,ds):
        for v in g[u]:
            if vis[v]: continue
            nd=ds+1; lens[v].append(nd)
            vis[v]=True; dfs(v,nd); vis[v]=False
    dfs(1,0)
    out=[]
    for v in range(1,N+1):
        if v==1: out.append("1"); continue
        if not lens[v]: out.append("0"); continue
        b=min(lens[v]); out.append(str(lens[v].count(b)%MOD))
    print("\n".join(out))
main()
