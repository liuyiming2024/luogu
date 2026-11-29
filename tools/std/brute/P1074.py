# P1074 朴素（**按行优先固定顺序 DFS + 每次显式三重循环检查冲突**）：
# 与 std 的「候选数最少格优先 + 位掩码」是完全不同的搜索策略与冲突检测实现。
# 对拍用「从合法终盘挖少量空」构造，保证搜索空间小（如实标注）。
import sys
sys.setrecursionlimit(100000)

def main():
    d = list(map(int, sys.stdin.read().split()))
    a = [d[i*9:(i+1)*9] for i in range(9)]
    W = [[6 + min(min(r, 8-r), min(c, 8-c)) for c in range(9)] for r in range(9)]
    cells = [(r,c) for r in range(9) for c in range(9) if a[r][c] == 0]
    def valid(r, c, v):
        for j in range(9):
            if a[r][j] == v or a[j][c] == v: return False
        br, bc = 3*(r//3), 3*(c//3)
        for i in range(br, br+3):
            for j in range(bc, bc+3):
                if a[i][j] == v: return False
        return True
    # 初始合法性
    for r in range(9):
        for c in range(9):
            v = a[r][c]
            if v:
                a[r][c] = 0
                if not valid(r, c, v): a[r][c] = v; print(-1); return
                a[r][c] = v
    best = [-1]
    def dfs(pos):
        if pos == len(cells):
            s = sum(W[r][c]*a[r][c] for r in range(9) for c in range(9))
            best[0] = max(best[0], s); return
        r, c = cells[pos]
        for v in range(1, 10):
            if valid(r, c, v):
                a[r][c] = v; dfs(pos+1); a[r][c] = 0
    dfs(0)
    print(best[0])

if __name__ == "__main__": main()
