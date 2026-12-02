# P1142 朴素：枚举两点连成直线，再逐点用叉积判是否共线，三重循环取最大。
import sys
def main():
    d=list(map(int,sys.stdin.buffer.read().split())); n=d[0]; p=[(d[1+2*i],d[2+2*i]) for i in range(n)]
    best=1
    for i in range(n):
        for j in range(i+1,n):
            x1,y1=p[i]; x2,y2=p[j]; c=2
            for k in range(n):
                if k==i or k==j: continue
                x3,y3=p[k]
                if (x2-x1)*(y3-y1)-(y2-y1)*(x3-x1)==0: c+=1
            best=max(best,c)
    print(best)
main()
