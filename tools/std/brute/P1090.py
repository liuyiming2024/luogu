# P1090 朴素（**每轮线性扫描找最小两堆**，不用堆；O(n²)）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a = d[1:1+n]
    ans = 0
    while len(a) > 1:
        i = min(range(len(a)), key=lambda k: a[k])
        x = a.pop(i)
        j = min(range(len(a)), key=lambda k: a[k])
        y = a.pop(j)
        ans += x + y
        a.append(x + y)
    print(ans)

if __name__ == "__main__": main()
