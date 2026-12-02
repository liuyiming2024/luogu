# P1149 火柴棒等式 · std：预计算 0..1999 的火柴数，枚举有序对 (A,B) 判定 cost(A)+cost(B)+cost(A+B)+4=n。
import sys
COST=[6,2,5,5,4,5,6,3,7,6]
def c(x):
    if x==0: return COST[0]
    t=0
    while x: t+=COST[x%10]; x//=10
    return t
def main():
    n=int(sys.stdin.read().strip()); pre=[c(x) for x in range(2000)]; ans=0
    for a in range(1000):
        for b in range(1000):
            if pre[a]+pre[b]+pre[a+b]+4==n: ans+=1
    print(ans)
main()
