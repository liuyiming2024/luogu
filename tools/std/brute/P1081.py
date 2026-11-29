# P1081 朴素（**逐步模拟**：每步 O(n) 重扫全部东方城市求最近/第二近，不用倍增、不用有序集合）：
# 与 std 的「有序集合预处理 + 倍增跳轮」是完全不同的实现路径。
# 复杂度 O(n²·步数)，对拍限 n≤12、x≤60、m≤5（如实标注）。
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0]); idx = 1
    h = [0] + [int(data[idx+i]) for i in range(n)]; idx += n
    x0 = int(data[idx]); idx += 1
    m = int(data[idx]); idx += 1
    queries = [(int(data[idx+2*i]), int(data[idx+2*i+1])) for i in range(m)]
    def nearest(i, which):
        cands = sorted((abs(h[j]-h[i]), h[j], j) for j in range(i+1, n+1))
        return cands[which-1][2] if len(cands) >= which else None
    def travel(s, x):
        cur, tot, aa, bb, turn = s, 0, 0, 0, 0   # turn 0=A(第二近), 1=B(最近)
        while True:
            nxt = nearest(cur, 2 if turn == 0 else 1)
            if nxt is None: break
            dd = abs(h[cur]-h[nxt])
            if tot + dd > x: break
            tot += dd
            if turn == 0: aa += dd
            else: bb += dd
            cur = nxt; turn ^= 1
        return aa, bb
    best_s, best_a, best_b = None, 0, 0
    for s in range(1, n+1):
        a, b = travel(s, x0)
        if best_s is None:
            best_s, best_a, best_b = s, a, b; continue
        inf1, inf2 = (best_b == 0), (b == 0)
        if inf1 != inf2: take = inf1
        elif inf1 and inf2: take = h[s] > h[best_s]
        else:
            lhs, rhs = a*best_b, best_a*b
            take = lhs < rhs or (lhs == rhs and h[s] > h[best_s])
        if take: best_s, best_a, best_b = s, a, b
    out = [str(best_s)]
    for s, x in queries:
        a, b = travel(s, x)
        out.append("%d %d" % (a, b))
    print("\n".join(out))

if __name__ == "__main__": main()
