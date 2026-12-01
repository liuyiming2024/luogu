# P1114 朴素（**双重循环枚举全部区间**，逐个统计男女人数是否相等；不用前缀和）：
# O(n²)，对拍限 n≤200（如实标注）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a = d[1:1+n]
    best = 0
    for i in range(n):
        diff = 0
        for j in range(i, n):
            diff += 1 if a[j] == 1 else -1
            if diff == 0: best = max(best, j-i+1)
    print(best)

if __name__ == "__main__": main()
