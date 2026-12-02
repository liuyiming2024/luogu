#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P1135~P1154 二十题的题面范围校验与确定性用例生成（数据驱动，零外网）。

范围逐字来自 site/data/problems/<PID>.json 的 contentOnly 正文存档。
生成器只产出题面内且朴素算法跑得动的输入；verify_brute 的规模说明如实标注，
不假装覆盖题面全范围（例如 P1136 限 N≤8/K≤3、P1153 限点数≤5）。
"""
import itertools
import random

PIDS = {"P%d" % i for i in range(1135, 1155)}


def _nums(text):
    try:
        return [int(x) for x in text.split()]
    except ValueError:
        return None


def check(pid, lines):
    """题面范围校验：只放行 contentOnly 正文逐字允许的输入。"""
    L = [x for x in lines if x.strip() != ""]
    try:
        if pid == "P1135":
            h = _nums(L[0]); N, A, B = h[0], h[1], h[2]
            if not (1 <= N <= 200 and 1 <= A <= N and 1 <= B <= N): return False
            v = _nums("\n".join(L[1:]))
            return v is not None and len(v) == N and all(0 <= x <= N for x in v)
        if pid == "P1136":
            h = _nums(L[0]); N, K = h[0], h[1]
            return (1 <= N <= 500 and 1 <= K <= 100 and len(L) == 2
                    and len(L[1]) == N and set(L[1]) <= {"j", "z"})
        if pid == "P1137":
            h = _nums(L[0]); N, M = h[0], h[1]
            if not (1 <= N <= 100000 and 1 <= M <= 200000) or len(L) != 1 + M: return False
            for row in L[1:]:
                v = _nums(row)
                if v is None or len(v) != 2 or not (1 <= v[0] <= N and 1 <= v[1] <= N): return False
            return True
        if pid == "P1138":
            v = _nums("\n".join(L)); n, k = v[0], v[1]
            return (1 <= n <= 10000 and 1 <= k <= 4000 and len(v) == 2 + n
                    and all(1 <= x < 30000 for x in v[2:]))
        if pid == "P1139":
            n = int(L[0]); s = L[1].strip() if len(L) > 1 else ""
            return (1 < n <= 15 and len(s) == n and set(s) == set(chr(97 + i) for i in range(n)))
        if pid == "P1140":
            if len(L) != 2: return False
            a, b = L[0].split(), L[1].split()
            if len(a) != 2 or len(b) != 2: return False
            n, m = int(a[0]), int(b[0])
            return (1 <= n <= 100 and 1 <= m <= 100 and len(a[1]) == n and len(b[1]) == m
                    and set(a[1]) <= set("ACGT") and set(b[1]) <= set("ACGT"))
        if pid == "P1141":
            h = _nums(L[0]); n, m = h[0], h[1]
            if not (1 <= n <= 1000 and 1 <= m <= 100000) or len(L) != 1 + n + m: return False
            for row in L[1:1 + n]:
                if len(row) != n or set(row) - {"0", "1"}: return False
            for row in L[1 + n:]:
                v = _nums(row)
                if v is None or len(v) != 2 or not (1 <= v[0] <= n and 1 <= v[1] <= n): return False
            return True
        if pid == "P1142":
            v = _nums("\n".join(L)); n = v[0]
            if not (1 <= n <= 700) or len(v) != 1 + 2 * n: return False
            return len({(v[1 + 2 * i], v[2 + 2 * i]) for i in range(n)}) == n
        if pid == "P1143":
            if len(L) != 3: return False
            n, m = int(L[0]), int(L[2])
            if not (2 <= n <= 16 and 2 <= m <= 16): return False
            s = L[1].strip()
            if not s or any(c not in "0123456789ABCDEF" for c in s): return False
            if any(int(c, 16) >= n for c in s): return False
            val = 0
            for c in s: val = val * n + int(c, 16)
            return val <= 10**9
        if pid == "P1144":
            h = _nums(L[0]); N, M = h[0], h[1]
            if not (1 <= N <= 10**6 and 1 <= M <= 2 * 10**6) or len(L) != 1 + M: return False
            for row in L[1:]:
                v = _nums(row)
                if v is None or len(v) != 2 or not (1 <= v[0] <= N and 1 <= v[1] <= N): return False
            return True
        if pid == "P1145":
            return len(L) == 1 and 0 < int(L[0]) < 14
        if pid == "P1146":
            return len(L) == 1 and 0 < int(L[0]) <= 100 and int(L[0]) % 2 == 0
        if pid == "P1147":
            return len(L) == 1 and 10 <= int(L[0]) <= 2 * 10**6
        if pid == "P1148":
            cards = {"S12", "D11", "C10"} | {"H%d" % i for i in range(1, 14)}
            i = 0
            while True:
                hands = []
                for _ in range(4):
                    if i >= len(L): return False
                    t = L[i].split(); i += 1
                    c = int(t[0])
                    if len(t) != 1 + c or any(x not in cards for x in t[1:]): return False
                    hands.append(t[1:])
                used = [x for h in hands for x in h]
                if len(used) != len(set(used)): return False
                if not used: return i == len(L)
        if pid == "P1149":
            return len(L) == 1 and 1 <= int(L[0]) <= 24
        if pid == "P1150":
            for row in L:
                v = _nums(row)
                if v is None or len(v) != 2 or not (1 < v[0] <= 10**8 and 1 < v[1] <= 10**8): return False
            return len(L) > 0
        if pid == "P1151":
            return len(L) == 1 and 0 < int(L[0]) < 1000
        if pid == "P1152":
            i = 0
            while i < len(L):
                v = _nums(L[i]); i += 1
                n = v[0]
                if not (1 <= n <= 1000) or len(v) != 1 + n: return False
                if any(abs(x) > 10**8 for x in v[1:]): return False
            return True
        if pid == "P1153":
            pts = []
            for row in L:
                v = _nums(row)
                if v is None or len(v) != 2: return False
                pts.append((v[0], v[1]))
            if not pts or pts[-1] != (0, 0) or len(pts) > 10: return False
            if len(set(pts)) != len(pts): return False
            for a, b, c in itertools.combinations(pts, 3):
                if ((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) == 0:
                    return False
            return True
        if pid == "P1154":
            v = _nums("\n".join(L)); N = v[0]
            return (1 <= N <= 5000 and len(v) == 1 + N
                    and all(1 <= x <= 10**6 for x in v[1:])
                    and len(set(v[1:])) == N)   # 题面逐字：每头奶牛编号唯一
    except Exception:
        return False
    return False


def gen(pid, r, count, out):
    add = lambda s: out.append(s)
    if pid == "P1135":
        for n in (1, 2, 3, 5, 8):
            add("%d 1 %d\n%s\n" % (n, n, " ".join("0" for _ in range(n))))
        while len(out) < count:
            n = r.randint(1, 20); a, b = r.randint(1, n), r.randint(1, n)
            add("%d %d %d\n%s\n" % (n, a, b, " ".join(str(r.randint(0, n)) for _ in range(n))))
    elif pid == "P1136":
        while len(out) < count:
            n = r.randint(1, 8); k = r.randint(1, min(3, n))
            add("%d %d\n%s\n" % (n, k, "".join(r.choice("jz") for _ in range(n))))
    elif pid == "P1137":
        while len(out) < count:
            n = r.randint(2, 8); m = r.randint(1, min(12, n * (n - 1) // 2))
            all_es = [(x, y) for x in range(1, n) for y in range(x + 1, n + 1)]
            rows = r.sample(all_es, min(m, len(all_es)))
            add("%d %d\n%s\n" % (n, len(rows), "\n".join("%d %d" % e for e in rows)))
    elif pid == "P1138":
        while len(out) < count:
            n = r.randint(1, 30); k = r.randint(1, 10)
            add("%d %d\n%s\n" % (n, k, " ".join(str(r.randint(1, 100)) for _ in range(n))))
    elif pid == "P1139":
        for n in (2, 3, 4, 5):
            add("%d\n%s\n" % (n, "".join(chr(97 + i) for i in range(n))))
        while len(out) < count:
            n = r.randint(2, 5); s = list(chr(97 + i) for i in range(n)); r.shuffle(s)
            add("%d\n%s\n" % (n, "".join(s)))
    elif pid == "P1140":
        while len(out) < count:
            n, m = r.randint(1, 6), r.randint(1, 6)
            add("%d %s\n%d %s\n" % (n, "".join(r.choice("ACGT") for _ in range(n)),
                                    m, "".join(r.choice("ACGT") for _ in range(m))))
    elif pid == "P1141":
        while len(out) < count:
            n = r.randint(1, 8); m = r.randint(1, 5)
            rows = ["".join(r.choice("01") for _ in range(n)) for _ in range(n)]
            qs = ["%d %d" % (r.randint(1, n), r.randint(1, n)) for _ in range(m)]
            add("%d %d\n%s\n%s\n" % (n, m, "\n".join(rows), "\n".join(qs)))
    elif pid == "P1142":
        while len(out) < count:
            n = r.randint(1, 10); pts = set()
            while len(pts) < n: pts.add((r.randint(-20, 20), r.randint(-20, 20)))
            add("%d\n%s\n" % (n, "\n".join("%d %d" % p for p in sorted(pts))))
    elif pid == "P1143":
        digs = "0123456789ABCDEF"
        for n, m, val in [(2, 16, 0), (16, 2, 255), (10, 10, 1000000)]:
            s = "0" if val == 0 else ""
            while val: s = digs[val % n] + s; val //= n
            add("%d\n%s\n%d\n" % (n, s, m))
        while len(out) < count:
            n, m = r.randint(2, 16), r.randint(2, 16); val = r.randint(0, 10**6)
            s = "0" if val == 0 else ""
            while val: s = digs[val % n] + s; val //= n
            add("%d\n%s\n%d\n" % (n, s, m))
    elif pid == "P1144":
        while len(out) < count:
            n = r.randint(2, 8); m = r.randint(1, 14)
            rows = ["%d %d" % (r.randint(1, n), r.randint(1, n)) for _ in range(m)]
            add("%d %d\n%s\n" % (n, m, "\n".join(rows)))
    elif pid == "P1145":
        for k in range(1, 9): add("%d\n" % k)
        while len(out) < count: add("%d\n" % r.randint(1, 8))
    elif pid == "P1146":
        for n in (2, 4, 6): add("%d\n" % n)
        while len(out) < count: add("%d\n" % r.choice([2, 4, 6]))
    elif pid == "P1147":
        for m in (10, 11, 15, 100, 10000): add("%d\n" % m)
        while len(out) < count: add("%d\n" % r.randint(10, 300))
    elif pid == "P1148":
        cards = ["S12", "D11", "C10"] + ["H%d" % i for i in range(1, 14)]
        while len(out) < count:
            hands = [[], [], [], []]
            for c in cards: hands[r.randint(0, 3)].append(c)
            lines = [" ".join([str(len(h))] + h) for h in hands]
            add("\n".join(lines + ["0", "0", "0", "0"]) + "\n")
    elif pid == "P1149":
        for n in range(4, 19): add("%d\n" % n)
        while len(out) < count: add("%d\n" % r.randint(4, 18))
    elif pid == "P1150":
        while len(out) < count:
            rows = ["%d %d" % (r.randint(2, 20), r.randint(2, 20)) for _ in range(r.randint(1, 3))]
            add("\n".join(rows) + "\n")
    elif pid == "P1151":
        for k in (1, 2, 15, 100, 999): add("%d\n" % k)
        while len(out) < count: add("%d\n" % r.randint(1, 999))
    elif pid == "P1152":
        while len(out) < count:
            rows = []
            for _ in range(r.randint(1, 3)):
                n = r.randint(1, 30)
                rows.append(" ".join(map(str, [n] + [r.randint(-100, 100) for _ in range(n)])))
            add("\n".join(rows) + "\n")
    elif pid == "P1153":
        while len(out) < count:
            n = r.randint(3, 5); pts = [(0, 0)]
            while len(pts) < n:
                p = (r.randint(-20, 20), r.randint(-20, 20))
                if p in pts: continue
                q = pts + [p]
                if any(((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])) == 0
                       for a, b, c in itertools.combinations(q, 3)): continue
                pts.append(p)
            add("\n".join("%d %d" % p for p in pts[1:] + [pts[0]]) + "\n")
    elif pid == "P1154":
        while len(out) < count:
            n = r.randint(1, 8); s = r.sample(range(1, 51), n)
            add("%d\n%s\n" % (n, "\n".join(map(str, s))))
