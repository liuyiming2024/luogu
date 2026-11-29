# P1077 朴素（**递归枚举全部 (c1..cn) 组合**，逐组合检查总数是否为 m；不用 DP）：
# 组合数指数级，对拍限 n≤8、m≤8、a_i≤5（如实标注）。
import sys
MOD = 1000007

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, m = d[0], d[1]
    a = d[2:2+n]
    cnt = 0
    def rec(i, left):
        nonlocal cnt
        if i == n:
            if left == 0: cnt = (cnt + 1) % MOD
            return
        for c in range(0, min(a[i], left)+1):
            rec(i+1, left-c)
    rec(0, m)
    print(cnt % MOD)

if __name__ == "__main__": main()
