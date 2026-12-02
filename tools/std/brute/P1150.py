# P1150 朴素：一根一根抽的逐步模拟（不整批兑换），多组数据读到 EOF。
import sys
def solve(n,k):
    total=0; cig=n; butt=0
    while cig>0:
        cig-=1; total+=1; butt+=1
        if butt==k: butt-=k; cig+=1
    return total
def main():
    d=sys.stdin.buffer.read().split()
    print("\n".join(str(solve(int(d[i]),int(d[i+1]))) for i in range(0,len(d)-1,2)))
main()
