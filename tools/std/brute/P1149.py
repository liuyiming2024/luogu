# P1149 朴素：A,B 直接逐字符查表算火柴数（不预计算数组），枚举有序对。
import sys
COST=[6,2,5,5,4,5,6,3,7,6]
def c(x): return sum(COST[int(ch)] for ch in str(x))
def main():
    n=int(sys.stdin.read().strip()); ans=0
    for a in range(300):
        for b in range(300):
            if c(a)+c(b)+c(a+b)+4==n: ans+=1
    print(ans)
main()
