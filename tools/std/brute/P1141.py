# P1141 朴素：每个询问单独从该格重新 BFS 数可达格子数，不做连通块预处理。
import sys
from collections import deque
def main():
    L=sys.stdin.read().splitlines(); n,m=map(int,L[0].split()); g=L[1:1+n]
    out=[]
    for ln in L[1+n:1+n+m]:
        si,sj=map(int,ln.split()); si-=1; sj-=1
        seen={(si,sj)}; q=deque([(si,sj)])
        while q:
            x,y=q.popleft()
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=x+dx,y+dy
                if 0<=a<n and 0<=b<n and (a,b) not in seen and g[a][b]!=g[x][y]:
                    seen.add((a,b)); q.append((a,b))
        out.append(str(len(seen)))
    print("\n".join(out))
main()
