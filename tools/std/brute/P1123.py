# P1123 朴素（**枚举全部 2^(N*M) 格子子集**，逐个检查任意两选中格是否 8 邻域冲突）：
# 不做状压 DP；对拍限 N,M≤3（如实标注）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    T = d[0]; idx = 1; out = []
    for _ in range(T):
        N, M = d[idx], d[idx+1]; idx += 2
        a = [d[idx+i*M:idx+(i+1)*M] for i in range(N)]; idx += N*M
        cells = [(i,j) for i in range(N) for j in range(M)]
        best = 0
        for k in range(1, N*M+1):
            for comb in itertools.combinations(range(N*M), k):
                pts = [cells[c] for c in comb]
                ok = True
                for x in range(len(pts)):
                    for y in range(x+1, len(pts)):
                        if abs(pts[x][0]-pts[y][0]) <= 1 and abs(pts[x][1]-pts[y][1]) <= 1:
                            ok = False; break
                    if not ok: break
                if ok:
                    best = max(best, sum(a[i][j] for i,j in pts))
        out.append(str(best))
    print("\n".join(out))

if __name__ == "__main__": main()
