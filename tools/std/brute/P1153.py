# P1153 朴素：枚举无向边子集，检查每点度为 2、连通、任意两条不共端点的边不相交，统计简单多边形条数。
import sys, itertools
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def inter(p1,p2,p3,p4):
    d1,d2=cross(p3,p4,p1),cross(p3,p4,p2); d3,d4=cross(p1,p2,p3),cross(p1,p2,p4)
    return ((d1>0>d2) or (d2>0>d1)) and ((d3>0>d4) or (d4>0>d3))
def main():
    pts=[]
    for ln in sys.stdin.read().splitlines():
        x,y=map(int,ln.split()); pts.append((x,y))
        if (x,y)==(0,0): break
    n=len(pts); E=list(itertools.combinations(range(n),2)); ans=0
    for mask in range(1<<len(E)):
        deg=[0]*n; edges=[]
        for k,(u,v) in enumerate(E):
            if mask>>k&1: deg[u]+=1; deg[v]+=1; edges.append((u,v))
        if n<3 or any(d!=2 for d in deg): continue
        # 连通性
        adj=[[] for _ in range(n)]
        for u,v in edges: adj[u].append(v); adj[v].append(u)
        seen={0}; st=[0]
        while st:
            u=st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        if len(seen)!=n: continue
        ok=True
        for i in range(len(edges)):
            for j in range(i+1,len(edges)):
                u,v=edges[i]; a,b=edges[j]
                if u==a or u==b or v==a or v==b: continue
                if inter(pts[u],pts[v],pts[a],pts[b]): ok=False; break
            if not ok: break
        if ok: ans+=1
    print(ans)
main()
