# P1086 朴素（**逐单位时间单步模拟**：每一步走一格 / 采一次 / 跳一次都显式计数，
# 不用闭式公式；枚举所有「按题面降序顺序的前缀长度」，取能回路边的最大收益）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    M, N, K = d[0], d[1], d[2]; idx = 3
    pts = []
    for i in range(1, M+1):
        for j in range(1, N+1):
            p = d[idx]; idx += 1
            if p > 0: pts.append((p, i, j))
    pts.sort(key=lambda x: -x[0])
    ans = 0
    for L in range(1, len(pts)+1):
        seq = pts[:L]
        t = 0
        # 从路边跳到第一行：1 步；再逐行下移 (r-1) 步 → 共 r 步
        r, c = seq[0][1], seq[0][2]
        for _ in range(r): t += 1
        t += 1                                  # 采摘
        ok = True
        for q in range(1, L):
            pr, pc = seq[q-1][1], seq[q-1][2]
            r, c = seq[q][1], seq[q][2]
            for _ in range(abs(r-pr)): t += 1   # 逐行走
            for _ in range(abs(c-pc)): t += 1   # 逐列走
            t += 1                              # 采摘
        # 从最后一行逐行走回第一行，再跳回路边
        for _ in range(r): t += 1
        if t <= K:
            ans = sum(p for p,_,_ in seq)
        else:
            break
    print(ans)

if __name__ == "__main__": main()
