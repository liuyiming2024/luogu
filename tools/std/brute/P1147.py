# P1147 朴素：前缀和 + 对每个起点二分找和为 M 的终点（不推公式）。
import sys, bisect
def main():
    M=int(sys.stdin.read().strip()); pre=[0]*(M+1)
    for i in range(1,M+1): pre[i]=pre[i-1]+i
    out=[]
    for a in range(1,M+1):
        need=pre[a-1]+M; b=bisect.bisect_left(pre,need)
        if b<=M and pre[b]==need and b>=a+1: out.append("%d %d"%(a,b))
    print("\n".join(out))
main()
