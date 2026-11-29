# P1068 朴素（**分数桶计数**，不排序全体选手；再对入围者按报名号单独排序）：
# 与 std 的「一次全排序」是完全不同的实现路径。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n, m = d[0], d[1]; idx = 2
    buckets = {s: [] for s in range(1, 101)}
    for i in range(n):
        k, s = d[idx], d[idx+1]; idx += 2
        buckets[s].append(k)
    pos = m*3//2
    acc = 0; line = None
    for s in range(100, 0, -1):
        acc += len(buckets[s])
        if acc >= pos:
            line = s; break
    entrants = [(k, s) for s in range(line, 101) for k in buckets[s]]
    entrants.sort(key=lambda x: (-x[1], x[0]))
    print(line, len(entrants))
    for k, s in entrants: print(k, s)

if __name__ == "__main__": main()
