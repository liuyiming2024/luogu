# P1109 朴素（**显式逐人搬运模拟**：列出每组「可转出人数」与「需补入人数」，一次次配对搬运）：
# 与 std 的闭式求和是不同的实现路径。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a = d[1:1+n]
    L, R = d[1+n], d[2+n]
    total = sum(a)
    if total < n*L or total > n*R:
        print(-1); return
    cur = a[:]
    moves = 0
    while True:
        over = [i for i in range(n) if cur[i] > R]        # 必须搬出
        under = [i for i in range(n) if cur[i] < L]       # 必须搬入
        if not over and not under: break
        if over:
            i = over[0]
        else:
            i = next(k for k in range(n) if cur[k] > L)   # 有富余、搬走仍不低于 L
        if under:
            j = under[0]
        else:
            j = next(k for k in range(n) if cur[k] < R and k != i)
        cur[i] -= 1; cur[j] += 1; moves += 1
    print(moves)

if __name__ == "__main__": main()
