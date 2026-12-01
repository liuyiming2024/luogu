# P1106 朴素（**枚举全部 C(len, k) 个删除位置组合**，逐个构造剩余数字并取数值最小）：
# 组合数指数级，对拍限 len≤12（如实标注）。
import sys, itertools

def main():
    lines = sys.stdin.read().split()
    s = lines[0].strip(); k = int(lines[1])
    L = len(s); best = None
    for drop in itertools.combinations(range(L), k):
        ds = set(drop)
        kept = "".join(s[i] for i in range(L) if i not in ds)
        v = int(kept) if kept else 0
        if best is None or v < best: best = v
    print(best)

if __name__ == "__main__": main()
