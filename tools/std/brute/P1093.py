# P1093 朴素（**选择排序式逐次找最优**：重复 5 次「在未选集合中找规则下最大者」，不用 sort）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; idx = 1
    rec = []
    for i in range(n):
        c, m, e = d[idx], d[idx+1], d[idx+2]; idx += 3
        rec.append((c+m+e, c, i+1))
    remain = rec[:]
    for _ in range(5):
        best = max(remain, key=lambda x: (x[0], x[1], -x[2]))
        print(best[2], best[0])
        remain.remove(best)

if __name__ == "__main__": main()
