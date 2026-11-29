# P1076 朴素（**完全按题面逐步走房间计数**，不取模、不预计算楼梯列表）：
# 对拍限 x≤200（如实标注，不假装覆盖 x≤10^6 的全站数据）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, M = d[0], d[1]; idx = 2
    has = [[0]*M for _ in range(N+1)]
    num = [[0]*M for _ in range(N+1)]
    for i in range(1, N+1):
        for j in range(M):
            has[i][j], num[i][j] = d[idx], d[idx+1]; idx += 2
    start = d[idx]
    MOD = 20123
    ans = 0; cur = start
    for i in range(1, N+1):
        x = num[i][cur]
        ans = (ans + x) % MOD
        cnt = 0; k = cur
        while True:
            if has[i][k]:
                cnt += 1
                if cnt == x: break
            k = (k + 1) % M
        cur = k
    print(ans % MOD)

if __name__ == "__main__": main()
