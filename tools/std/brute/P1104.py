# P1104 朴素（**选择排序式逐次挑出年龄最大者**，显式比较 (y,m,d) 并平局取输入靠后）：
import sys

def main():
    lines = sys.stdin.read().strip().split("\n")
    n = int(lines[0].split()[0])
    rec = []
    for i in range(n):
        p = lines[1+i].split()
        rec.append((p[0], int(p[1]), int(p[2]), int(p[3]), i))
    remain = rec[:]
    out = []
    while remain:
        best = min(remain, key=lambda r: (r[1], r[2], r[3], -r[4]))
        out.append(best[0]); remain.remove(best)
    print("\n".join(out))

if __name__ == "__main__": main()
