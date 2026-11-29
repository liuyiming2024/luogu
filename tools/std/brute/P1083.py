# P1083 朴素（**逐订单顺序模拟**：每份订单显式把 [s,t] 每天的剩余教室减 d，不差分不二分）：
# 与 std 的「差分 + 二分」完全不同；O(m·n)，对拍限 n,m≤60（如实标注）。
import sys
def main():
    d = list(map(int, sys.stdin.read().split()))
    n, m = d[0], d[1]; idx = 2
    r = d[idx:idx+n]; idx += n
    orders = [(d[idx+3*i], d[idx+3*i+1], d[idx+3*i+2]) for i in range(m)]
    for j, (dj, s, t) in enumerate(orders, 1):
        bad = False
        for i in range(s-1, t):
            if r[i] < dj: bad = True; break
        if bad:
            print(-1); print(j); return
        for i in range(s-1, t): r[i] -= dj
    print(0)
if __name__ == "__main__": main()
