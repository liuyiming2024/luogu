# P1147 连续正整数和 · std：枚举段长 L，由 2M=L(2a+L-1) 解出 a，按左端点升序（L 降序）输出。
import sys
def main():
    M=int(sys.stdin.read().strip()); res=[]
    L=2
    while L*(L+1)//2<=M:
        if (2*M)%L==0:
            t=(2*M)//L-L+1
            if t>0 and t%2==0:
                a=t//2; res.append((a,a+L-1))
        L+=1
    res.sort()
    sys.stdout.write("".join("%d %d\n"%p for p in res))
main()
