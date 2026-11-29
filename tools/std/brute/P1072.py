# P1072 朴素（**从 1 到 b1 逐个枚举全部正整数**并检查两个条件，不做约数枚举）：
# 指数级暴力，对拍限 b1≤3000（如实标注，不假装覆盖 2×10^9）。
import sys
from math import gcd

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; idx = 1
    out = []
    for _ in range(n):
        a0, a1, b0, b1 = d[idx:idx+4]; idx += 4
        cnt = 0
        for x in range(1, b1+1):
            if gcd(x, a0) == a1 and (x*b0)//gcd(x, b0) == b1:
                cnt += 1
        out.append(str(cnt))
    print("\n".join(out))

if __name__ == "__main__": main()
