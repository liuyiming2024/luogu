# P1130 朴素（**枚举起始组 + 每一步是否换组的全部 2^(N−1) 决策序列**，逐次累加天数）：
# 不做 DP；对拍限 N≤8（如实标注）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, M = d[0], d[1]; idx = 2
    cost = [d[idx+i*N:idx+(i+1)*N] for i in range(M)]
    best = None
    for g0 in range(M):
        for bits in itertools.product((0,1), repeat=N-1):
            g = g0; total = cost[g][0]
            for j, b in enumerate(bits, 1):
                if b: g = (g+1) % M
                total += cost[g][j]
            if best is None or total < best: best = total
    print(best)

if __name__ == "__main__": main()
