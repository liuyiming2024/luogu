# P1141 01迷宫 · std：整图一次 floods fill 标记连通块及其大小，每个询问 O(1) 回答。
import sys
from collections import deque
def main():
    L=sys.stdin.read().splitlines(); n,m=map(int,L[0].split()); g=L[1:1+n]
    comp=[[0]*n for _ in range(n)]; sizes=[0]; cid=0
    for i in range(n):
        for j in range(n):
            if comp[i][j]: continue
            cid+=1; q=deque([(i,j)]); comp[i][j]=cid; sz=0
            while q:
                x,y=q.popleft(); sz+=1
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    a,b=x+dx,y+dy
                    if 0<=a<n and 0<=b<n and not comp[a][b] and g[a][b]!=g[x][y]:
                        comp[a][b]=cid; q.append((a,b))
            sizes.append(sz)
    out=[str(sizes[comp[int(x)-1][int(y)-1]]) for ln in L[1+n:1+n+m] for x,y in [ln.split()]]
    sys.stdout.write("\n".join(out)+"\n")
main()
