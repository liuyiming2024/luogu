# P1066 2^k 进制数 · std（组合计数 + Python 原生大整数）：
# 题面逐字：r 至少 2 位；除最后一位外每位严格小于右邻（即从左到右严格递增）；
# 二进制总位数 ≤ w。从右每 k 位一段：完整段 q=w//k，若 r0=w%k>0 则最左还有
# 一个只有 r0 个二进制位的短段，其取值上限 H=2^r0−1；正常段每位上限 M=2^k−1。
#  · 不含短段、长度 len=2..min(q,M)：每位从 1..M 严格递增 → C(M,len)
#  · 含短段（r0>0，长度 q+1）：最高位 h=1..H，其后 q 位从 h+1..M 递增 → C(M−h,q)
import sys
from math import comb

def main():
    k, w = map(int, sys.stdin.read().split())
    M = (1 << k) - 1
    q, r0 = divmod(w, k)
    H = (1 << r0) - 1 if r0 > 0 else 0
    ans = 0
    for ln in range(2, min(q, M) + 1):
        ans += comb(M, ln)
    if r0 > 0:
        for h in range(1, H + 1):
            if M - h >= q:
                ans += comb(M - h, q)
    print(ans)

if __name__ == "__main__": main()
