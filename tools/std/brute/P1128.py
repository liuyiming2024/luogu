# P1128 朴素（**逐个枚举正整数 m，用试除法数它的因子个数**，找第一个恰有 n 个因子的）：
# 不做 DFS 分解/指数分配；对拍限 n≤8（上界 5000 足够覆盖）。
import sys

def main():
    n = int(sys.stdin.read().split()[0])
    for m in range(1, 5001):
        c = 0
        for d in range(1, m+1):
            if m % d == 0: c += 1
        if c == n:
            print(m); return
    print(-1)

if __name__ == "__main__": main()
