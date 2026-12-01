# P1101 朴素（**沿方向提取整条 7 字符串再做整体比较**，不是逐字符比对；标记用坐标集合）：
import sys

def main():
    d = sys.stdin.read().split()
    n = int(d[0]); g = d[1:1+n]
    W = "yizhong"
    DIRS = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    mark = set()
    for i in range(n):
        for j in range(n):
            for di, dj in DIRS:
                cells = []
                line = []
                for s in range(7):
                    x, y = i+di*s, j+dj*s
                    if not (0 <= x < n and 0 <= y < n): break
                    cells.append((x,y)); line.append(g[x][y])
                if len(line) == 7 and "".join(line) == W:
                    mark.update(cells)
    for i in range(n):
        print("".join(g[i][j] if (i,j) in mark else '*' for j in range(n)))

if __name__ == "__main__": main()
