# P1127 朴素（**枚举全部 n! 排列**，逐个检查首尾相接，取字典序最小的连接串）：
# 不做欧拉路径判定；对拍限 n≤7（如实标注）。
import sys, itertools

def main():
    lines = sys.stdin.read().strip().split("\n")
    n = int(lines[0]); w = [lines[1+i].strip() for i in range(n)]
    best = None
    for p in itertools.permutations(range(n)):
        ok = all(w[p[k]][-1] == w[p[k+1]][0] for k in range(n-1))
        if ok:
            s = ".".join(w[i] for i in p)
            if best is None or s < best: best = s
    print(best if best is not None else "***")

if __name__ == "__main__": main()
