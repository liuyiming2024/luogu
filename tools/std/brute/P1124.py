# P1124 朴素（**枚举 L 的全部字符排列作为候选 S，按题面规则正向重算 (S', p) 验证**）：
# 完全不用 LF-mapping / 表构造，是定义式暴力；对拍限 n≤7（如实标注）。
# 题面逐字：n 个轮转「按首字符从小到大排序，首字符相同则按其在 S 中的位置从小到大」= 稳定排序。
import sys, itertools

def forward(S):
    n = len(S)
    # ord[i] = 按 (S[q], q) 稳定排序后的第 i+1 个位置（1-based）；
    # L[i] = S[ord[i]-1]，p = 「ord[i]==2」的行号（题面「S 首字符在 S' 中的位置」）。
    ordv = [q for _, q in sorted((S[q-1], q) for q in range(1, n+1))]
    L = "".join(S[(q-2+n) % n] for q in ordv)
    p = 1 if n == 1 else next(i+1 for i, q in enumerate(ordv) if q == 2)
    return L, p

def main():
    lines = sys.stdin.read().strip().split("\n")
    n = int(lines[0]); L = lines[1].strip(); p = int(lines[2])
    seen = set()
    for perm in itertools.permutations(sorted(L)):
        if perm in seen: continue
        seen.add(perm)
        S = "".join(perm)
        if forward(S) == (L, p):
            print(S); return
    print("")

if __name__ == "__main__": main()
