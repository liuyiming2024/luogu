# P1075 朴素（**从 √n 往下反向枚举**找最大的小因子，再取配对的大因子）：
# 与 std 的「从小到大找最小因子」方向相反，且用 isqrt 而非 d*d<=n 循环。
import sys
from math import isqrt

def main():
    n = int(sys.stdin.read().split()[0])
    r = isqrt(n)
    for d in range(r, 1, -1):
        if n % d == 0:
            print(n // d); return
    print(n)

if __name__ == "__main__": main()
