# P1118 朴素（枚举全部排列，**显式逐层构造加法三角**求和，不用二项式系数；按字典序取首个命中）：
# 对拍限 N≤7（7! = 5040）。
import sys, itertools

def main():
    N, target = map(int, sys.stdin.read().split())
    for p in itertools.permutations(range(1, N+1)):
        row = list(p)
        while len(row) > 1:
            row = [row[i]+row[i+1] for i in range(len(row)-1)]
        if row[0] == target:
            print(" ".join(map(str, p))); return
    # 题面逐字：无解时什么也不输出

if __name__ == "__main__": main()
