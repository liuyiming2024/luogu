# P1105 朴素（**对每个边缘显式遍历全部平台并维护最优 (高度更高 / 编号更小)**，不预排序）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N = d[0]; idx = 1
    H = [0]*(N+1); L = [0]*(N+1); R = [0]*(N+1)
    for i in range(1, N+1):
        H[i], L[i], R[i] = d[idx], d[idx+1], d[idx+2]; idx += 3
    for i in range(1, N+1):
        res = []
        for x in (L[i], R[i]):
            best = 0
            for j in range(1, N+1):
                if H[j] >= H[i] or not (L[j] < x < R[j]): continue
                if best == 0 or H[j] > H[best] or (H[j] == H[best] and j < best):
                    best = j
            res.append(best)
        print(res[0], res[1])

if __name__ == "__main__": main()
