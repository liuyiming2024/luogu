# P1081 开车旅行 · std（有序集合按海拔找近邻 + 倍增跳「A 一跳 + B 一跳」轮）：
# 题面逐字：向东（编号更大）；距离 = |海拔差|；距离相同视海拔低者更近；
# B 选最近、A 选第二近；第一天 A 开，之后轮流；总路程不超过 x。
# 第一问比值 A/B 最小（B=0 视为无穷，两个无穷相等），平局取海拔最高的城市。
import sys, bisect

def main():
    data = sys.stdin.read().split()
    n = int(data[0]); idx = 1
    h = [0] + [int(data[idx+i]) for i in range(n)]; idx += n
    x0 = int(data[idx]); idx += 1
    m = int(data[idx]); idx += 1
    queries = [(int(data[idx+2*i]), int(data[idx+2*i+1])) for i in range(m)]
    # --- 按海拔有序集合，从右往左插入，取左右各 2 个候选（经典结论：最近/第二近必在其中）---
    vals = []; city_of = {}
    ga = [None]*(n+1); gb = [None]*(n+1)      # A 的目的地 / B 的目的地
    for i in range(n, 0, -1):
        hv = h[i]
        pos = bisect.bisect_left(vals, hv)
        cands = vals[max(0,pos-2):pos+2]
        lst = sorted(cands, key=lambda hh: (abs(hh-hv), hh))
        if len(lst) >= 1: gb[i] = city_of[lst[0]]
        if len(lst) >= 2: ga[i] = city_of[lst[1]]
        vals.insert(pos, hv); city_of[hv] = i
    def dist(i,j): return abs(h[i]-h[j])
    # --- 一轮 = A 从 i 跳到 ga[i]，B 再从 ga[i] 跳到 gb[ga[i]] ---
    LOG = 20
    up = [[None]*(n+1) for _ in range(LOG)]
    da = [[0]*(n+1) for _ in range(LOG)]
    db = [[0]*(n+1) for _ in range(LOG)]
    for i in range(1, n+1):
        j = ga[i]
        if j is None or gb[j] is None: continue
        k = gb[j]
        up[0][i] = k; da[0][i] = dist(i,j); db[0][i] = dist(j,k)
    for k in range(1, LOG):
        for i in range(1, n+1):
            mid = up[k-1][i]
            if mid is not None and up[k-1][mid] is not None:
                up[k][i] = up[k-1][mid]
                da[k][i] = da[k-1][i] + da[k-1][mid]
                db[k][i] = db[k-1][i] + db[k-1][mid]
    def travel(s, x):
        cur = s; tot = aa = bb = 0
        for k in range(LOG-1, -1, -1):
            if up[k][cur] is not None:
                need = da[k][cur] + db[k][cur]
                if tot + need <= x:
                    aa += da[k][cur]; bb += db[k][cur]; tot += need; cur = up[k][cur]
        # 剩余距离只够 A 单独再走一跳（B 已无法完成整轮）
        j = ga[cur]
        if j is not None:
            dd = dist(cur, j)
            if tot + dd <= x: aa += dd
        return aa, bb
    # --- 第一问 ---
    best_s, best_a, best_b = None, 0, 0
    for s in range(1, n+1):
        a, b = travel(s, x0)
        if best_s is None:
            best_s, best_a, best_b = s, a, b; continue
        inf1, inf2 = (best_b == 0), (b == 0)
        if inf1 != inf2:
            take = inf1        # 非无穷更优：当前 best 是无穷 → 换
        elif inf1 and inf2:
            take = h[s] > h[best_s]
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
