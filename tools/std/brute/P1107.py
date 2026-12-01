# P1107 朴素（**DAG 最长路记忆化 DFS**：状态 (高度, 树)，显式枚举「向下 1 格」与
#「跳到任意另一棵树下降 Delta」两类前驱边，不用全局 g[h] 优化、不递填）：
# 对拍限 N≤8、H≤30（如实标注）。
import sys
from functools import lru_cache

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, H, Delta = d[0], d[1], d[2]; idx = 3
    cnt = [[0]*(H+2) for _ in range(N)]
    for i in range(N):
        ni = d[idx]; idx += 1
        for _ in range(ni):
            h = d[idx]; idx += 1
            if 1 <= h <= H: cnt[i][h] += 1
    @lru_cache(None)
    def best(h, i):
        """从 (h,i) 出发继续下落到地面，最多还能吃多少（含当前格）。"""
        cur = cnt[i][h]
        nxt = []
        if h-1 >= 1: nxt.append(best(h-1, i))          # 沿当前树向下 1 单位
        if h-Delta >= 1:
            for j in range(N):
                if j != i: nxt.append(best(h-Delta, j))  # 跳到另一棵树，高度下降 Delta
        return cur + (max(nxt) if nxt else 0)
    print(max(best(H, i) for i in range(N)))

if __name__ == "__main__": main()
