# P1116 朴素（双重循环枚举全部 i<j 位置对，直接数逆序对；不做归并）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N = d[0]; a = d[1:1+N]
    print(sum(1 for i in range(N) for j in range(i+1,N) if a[i] > a[j]))

if __name__ == "__main__": main()
