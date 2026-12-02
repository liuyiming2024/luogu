# P1142 轰炸 · std：枚举每个基准点，把到其他点的方向向量 gcd 归一化后计数，最多共线点 = 最大同向数+1。
import sys, math
from collections import Counter
def main():
    d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; pts=[(d[1+2*i],d[2+2*i]) for i in range(n)]
    best=1
    for i,(x,y) in enumerate(pts):
        c=Counter()
        for j,(u,v) in enumerate(pts):
            if i==j: continue
            dx,dy=u-x,v-y; g=math.gcd(abs(dx),abs(dy)); dx//=g; dy//=g
            if dx<0 or (dx==0 and dy<0): dx,dy=-dx,-dy
            c[(dx,dy)]+=1
        if c: best=max(best,max(c.values())+1)
    print(best)
main()
