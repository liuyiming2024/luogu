# P1154 朴素：K 从 1 起枚举，把余数排好序后看相邻两项是否相等（不用哈希集合）。
import sys
def main():
    d=list(map(int,sys.stdin.buffer.read().split())); N=d[0]; S=d[1:1+N]; K=1
    while True:
        r=sorted(x%K for x in S)
        if all(r[i]!=r[i+1] for i in range(N-1)): print(K); return
        K+=1
main()
