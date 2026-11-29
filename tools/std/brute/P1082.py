# P1082 朴素（**从 1 到 b-1 逐个枚举 x** 找 a·x ≡ 1 (mod b)，不用 exgcd）：
# 线性暴力，对拍限 b≤5000（如实标注，不假装覆盖 2×10^9）。
import sys
def main():
    a, b = map(int, sys.stdin.read().split())
    for x in range(1, b):
        if (a*x) % b == 1:
            print(x); return
    print(b)
if __name__ == "__main__": main()
