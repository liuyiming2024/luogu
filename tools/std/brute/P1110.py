# P1110 朴素（**每次操作后重建完整序列并暴力双扫描**求两个答案，不维护任何 multiset）：
# 与 std 的增量维护完全不同；对拍限 n+m≤40（如实标注）。
import sys

def main():
    lines = sys.stdin.read().strip().split("\n")
    n, m = map(int, lines[0].split())
    a = list(map(int, lines[1].split()))
    groups = [[x] for x in a]
    out = []
    for q in range(m):
        parts = lines[2+q].split()
        if parts[0] == "INSERT":
            i, k = int(parts[1]), int(parts[2])
            groups[i-1].append(k)
        elif parts[0] == "MIN_GAP":
            seq = [x for g in groups for x in g]
            out.append(str(min(abs(seq[t+1]-seq[t]) for t in range(len(seq)-1))))
        else:
            seq = sorted(x for g in groups for x in g)
            out.append(str(min(seq[t+1]-seq[t] for t in range(len(seq)-1))))
    print("\n".join(out))

if __name__ == "__main__": main()
