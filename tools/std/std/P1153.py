# P1153 点和线 · std：固定一个起点枚举其余点的排列（方向只取一半），逐对检查非相邻边是否相交，计数简单多边形。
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
    n=len(pts); cnt=0
    if n>=3:
        for perm in itertools.permutations(range(1,n)):
            if perm[0]>perm[-1]: continue
            cyc=(0,)+perm; ok=True
            for a in range(n):
                for b in range(a+2,n):
                    if a==0 and b==n-1: continue
                    if inter(pts[cyc[a]],pts[cyc[(a+1)%n]],pts[cyc[b]],pts[cyc[(b+1)%n]]):
                        ok=False; break
                if not ok: break
            if ok: cnt+=1
    print(cnt)
main()
