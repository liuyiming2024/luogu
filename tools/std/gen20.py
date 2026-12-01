#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P1115~P1134 二十题的题面范围校验与确定性用例生成（数据驱动，零外网）。

范围逐字来自 site/data/problems/<PID>.json 的 contentOnly 正文存档。
「对拍限 xx」是朴素算法的规模上限，生成器只产出题面内且朴素可跑的输入，
台账 SPEC.bounds 如实标注，不假装覆盖全站范围。
"""
import random

PIDS = {
    "P1115", "P1116", "P1117", "P1118", "P1119", "P1120", "P1121",
    "P1122", "P1123", "P1124", "P1125", "P1126", "P1127", "P1128",
    "P1129", "P1130", "P1131", "P1132", "P1133", "P1134",
}


def _nums(text):
    try:
        return [int(x) for x in text.split()]
    except ValueError:
        return None


def check(pid, lines):
    """题面范围校验：只放行 contentOnly 正文逐字允许的输入。"""
    L = [x for x in lines if x.strip() != ""]
    try:
        if pid == "P1115":
            d = _nums(L[0]); n = d[0]
            return 1 <= n <= 2 * 10**5 and len(_nums("\n".join(L))) == 1 + n
        if pid == "P1116":
            d = _nums("\n".join(L)); N = d[0]
            return 1 <= N <= 1000 and len(d) == 1 + N and len(set(d[1:])) == N
        if pid == "P1117":
            T = int(L[0].split()[0])
            return len(L) == 1 + T and all(s.strip().isalpha() and s.strip().islower() for s in L[1:])
        if pid == "P1118":
            d = _nums(L[0])
            return len(d) == 2 and 1 <= d[0] <= 12 and 1 <= d[1] <= 12345
        if pid == "P1119":
            h = _nums(L[0]); N, M = h[0], h[1]
            if not (1 <= N <= 200 and 0 <= M <= N * (N - 1) // 2): return False
            t = _nums(L[1])
            if len(t) != N or t != sorted(t): return False
            seen = set()
            for row in L[2:2 + M]:
                v = _nums(row)
                if len(v) != 3 or not (0 <= v[0] < N and 0 <= v[1] < N) or v[0] == v[1]: return False
                key = (min(v[0], v[1]), max(v[0], v[1]))
                if key in seen: return False
                seen.add(key)
                if not (0 <= v[2] <= 10000): return False
            Q = int(L[2 + M].split()[0])
            if not (1 <= Q <= 50000) or len(L) != 3 + M + Q: return False
            prev = -1
            for row in L[3 + M:]:
                v = _nums(row)
                if len(v) != 3 or not (0 <= v[0] < N and 0 <= v[1] < N) or v[2] < prev: return False
                prev = v[2]
            return True
        if pid == "P1120":
            d = _nums("\n".join(L)); n = d[0]
            return 1 <= n <= 65 and len(d) == 1 + n and all(1 <= x <= 50 for x in d[1:])
        if pid == "P1121":
            d = _nums("\n".join(L)); n = d[0]
            return 2 <= n <= 2 * 10**5 and len(d) == 1 + n and all(-10**4 <= x <= 10**4 for x in d[1:])
        if pid == "P1122":
            d = _nums("\n".join(L)); n = d[0]
            return 1 <= n <= 16000 and len(d) == 1 + n + 2 * (n - 1)
        if pid == "P1123":
            d = _nums("\n".join(L)); T = d[0]; idx = 1
            for _ in range(T):
                N, M = d[idx], d[idx + 1]; idx += 2
                if not (1 <= N <= 6 and 1 <= M <= 6 and idx + N * M <= len(d)): return False
                idx += N * M
            return idx == len(d)
        if pid == "P1124":
            n = int(L[0].split()[0]); p = int(L[2].split()[0])
            return 1 <= n <= 10000 and len(L[1].strip()) == n and 1 <= p <= n and L[1].strip().islower()
        if pid == "P1125":
            s = L[0].strip()
            return 1 <= len(s) < 100 and s.isalpha() and s.islower()
        if pid == "P1126":
            d = _nums(L[0]); N, M = d[0], d[1]
            if not (1 <= N <= 50 and 1 <= M <= 50 and len(L) == 2 + N): return False
            for row in L[1:1 + N]:
                v = _nums(row)
                if len(v) != M or any(x not in (0, 1) for x in v): return False
            last = L[1 + N].split()
            return len(last) == 5 and all(0 <= int(x) <= 50 for x in last[:4]) and last[4] in "ESWN"
        if pid == "P1127":
            n = int(L[0].split()[0])
            return 1 <= n <= 1000 and len(L) == 1 + n and all(1 <= len(s.strip()) <= 20 and s.strip().islower() for s in L[1:])
        if pid == "P1128":
            d = _nums(L[0])
            return len(d) == 1 and 1 <= d[0] <= 5 * 10**4
        if pid == "P1129":
            d = _nums("\n".join(L)); T = d[0]; idx = 1
            for _ in range(T):
                n = d[idx]; idx += 1
                if not (1 <= n <= 200 and idx + n * n <= len(d)): return False
                idx += n * n
            return idx == len(d)
        if pid == "P1130":
            d = _nums("\n".join(L)); N, M = d[0], d[1]
            return 1 <= N <= 2000 and 1 <= M <= 2000 and len(d) == 2 + M * N and all(0 <= x <= 100000 for x in d[2:])
        if pid == "P1131":
            d = _nums("\n".join(L)); n, S = d[0], d[1]
            return 1 <= n <= 5 * 10**5 and 1 <= S <= n and len(d) == 2 + 3 * (n - 1)
        if pid == "P1132":
            s = L[0].strip(); m = int(L[1].split()[0])
            return (s.isdigit() and "0" not in s and len(L) == 2 + m
                    and all(t.strip().isdigit() and "0" not in t.strip() for t in L[2:]))
        if pid == "P1133":
            d = _nums("\n".join(L)); n = d[0]
            return 4 <= n <= 10**5 and n % 2 == 0 and len(d) == 1 + 3 * n and all(1 <= x <= 10000 for x in d[1:])
        if pid == "P1134":
            d = _nums(L[0])
            return len(d) == 1 and 1 <= d[0] <= 5 * 10**7
    except (ValueError, IndexError, TypeError):
        return False
    return False


def _forward1124(S):
    n = len(S)
    ordv = [q for _, q in sorted((S[q - 1], q) for q in range(1, n + 1))]
    L = "".join(S[(q - 2 + n) % n] for q in ordv)
    p = 1 if n == 1 else next(i + 1 for i, q in enumerate(ordv) if q == 2)
    return L, p


def gen(pid, r, count, out):
    """把题面内的用例追加到 out，直到达到 count；题面样例已由 cases() 置顶。"""
    def add(x):
        if len(out) < count:
            out.append(x)

    if pid == "P1115":
        while len(out) < count:
            n = r.randint(1, 12)
            add("%d\n%s\n" % (n, " ".join(str(r.randint(-20, 20)) for _ in range(n))))
    elif pid == "P1116":
        while len(out) < count:
            N = r.randint(1, 12)
            add("%d\n%s\n" % (N, " ".join(map(str, r.sample(range(1, 50), N)))))
    elif pid == "P1117":
        while len(out) < count:
            T = r.randint(1, 3)
            ss = ["".join(r.choice("ab") for _ in range(r.randint(1, 10))) for _ in range(T)]
            add("%d\n%s\n" % (T, "\n".join(ss)))
    elif pid == "P1118":
        while len(out) < count:
            N = r.randint(1, 7)
            p = list(range(1, N + 1)); r.shuffle(p)
            row = list(p)
            while len(row) > 1:
                row = [row[i] + row[i + 1] for i in range(len(row) - 1)]
            add("%d %d\n" % (N, row[0]))
    elif pid == "P1119":
        while len(out) < count:
            N = r.randint(2, 7); t = sorted(r.randint(0, 4) for _ in range(N))
            seen = set(); es = []
            for j in range(1, N):
                u = r.randint(0, j - 1); seen.add((min(u, j), max(u, j)))
                es.append("%d %d %d" % (u, j, r.randint(1, 8)))
            for _ in range(r.randint(0, 5)):
                u, v = r.randint(0, N - 1), r.randint(0, N - 1)
                if u == v or (min(u, v), max(u, v)) in seen: continue
                seen.add((min(u, v), max(u, v)))
                es.append("%d %d %d" % (u, v, r.randint(1, 8)))
            tt = sorted(r.randint(0, 5) for _ in range(r.randint(1, 5)))
            qs = ["%d %d %d" % (r.randint(0, N - 1), r.randint(0, N - 1), x) for x in tt]
            add("%d %d\n%s\n%s\n%d\n%s\n" % (N, len(es), " ".join(map(str, t)),
                                             "\n".join(es), len(qs), "\n".join(qs)))
    elif pid == "P1120":
        while len(out) < count:
            L0 = r.randint(2, 8); k = r.randint(1, 4); pieces = []
            for _ in range(k):
                cut = sorted(r.sample(range(1, L0), r.randint(0, min(2, L0 - 1))))
                prev = 0
                for c in cut:
                    pieces.append(c - prev); prev = c
                pieces.append(L0 - prev)
            r.shuffle(pieces)
            add("%d\n%s\n" % (len(pieces), " ".join(map(str, pieces))))
    elif pid == "P1121":
        while len(out) < count:
            n = r.randint(2, 9)
            add("%d\n%s\n" % (n, " ".join(str(r.randint(-10, 10)) for _ in range(n))))
    elif pid == "P1122":
        while len(out) < count:
            n = r.randint(1, 8); a = [r.randint(-10, 10) for _ in range(n)]
            es = ["%d %d" % (r.randint(1, j), j + 1) for j in range(1, n)]
            add("%d\n%s\n%s\n" % (n, " ".join(map(str, a)), "\n".join(es)))
    elif pid == "P1123":
        while len(out) < count:
            T = r.randint(1, 2); lines = [str(T)]
            for _ in range(T):
                N, M = r.randint(1, 3), r.randint(1, 3)
                lines.append("%d %d" % (N, M))
                for _ in range(N):
                    lines.append(" ".join(str(r.randint(0, 20)) for _ in range(M)))
            add("\n".join(lines) + "\n")
    elif pid == "P1124":
        while len(out) < count:
            n = r.randint(1, 7)
            S = "".join(r.choice("abc") for _ in range(n))
            L, p = _forward1124(S)
            add("%d\n%s\n%d\n" % (n, L, p))
    elif pid == "P1125":
        while len(out) < count:
            add("%s\n" % "".join(r.choice("abcde") for _ in range(r.randint(1, 15))))
    elif pid == "P1126":
        while len(out) < count:
            N, M = r.randint(3, 5), r.randint(3, 5)
            grid = [" ".join("1" if r.random() < 0.12 else "0" for _ in range(M)) for _ in range(N)]
            sx, sy = r.randint(1, N - 1), r.randint(1, M - 1)
            tx, ty = r.randint(1, N - 1), r.randint(1, M - 1)
            add("%d %d\n%s\n%d %d %d %d %s\n" % (N, M, "\n".join(grid), sx, sy, tx, ty, r.choice("ESWN")))
    elif pid == "P1127":
        while len(out) < count:
            n = r.randint(1, 7)
            ws = ["".join(r.choice("abc") for _ in range(r.randint(1, 3))) for _ in range(n)]
            add("%d\n%s\n" % (n, "\n".join(ws)))
    elif pid == "P1128":
        for n in range(1, 9):
            add("%d\n" % n)
        while len(out) < count:
            add("%d\n" % r.randint(1, 8))
    elif pid == "P1129":
        while len(out) < count:
            T = r.randint(1, 2); lines = [str(T)]
            for _ in range(T):
                n = r.randint(1, 5); lines.append(str(n))
                for _ in range(n):
                    lines.append(" ".join(str(r.randint(0, 1)) for _ in range(n)))
            add("\n".join(lines) + "\n")
    elif pid == "P1130":
        while len(out) < count:
            N, M = r.randint(1, 6), r.randint(1, 4)
            lines = ["%d %d" % (N, M)] + [" ".join(str(r.randint(0, 20)) for _ in range(N)) for _ in range(M)]
            add("\n".join(lines) + "\n")
    elif pid == "P1131":
        while len(out) < count:
            n = r.randint(2, 4)
            es = ["%d %d %d" % (r.randint(1, j), j + 1, r.randint(1, 3)) for j in range(1, n)]
            add("%d\n%d\n%s\n" % (n, 1, "\n".join(es)))
    elif pid == "P1132":
        while len(out) < count:
            s = "".join(r.choice("123456789") for _ in range(r.randint(2, 4)))
            v = list(s); v[0], v[1] = v[1], v[0]
            qs = [s, "".join(v), s[1:] if len(s) > 1 else s]
            add("%s\n%d\n%s\n" % (s, len(qs), "\n".join(qs)))
    elif pid == "P1133":
        while len(out) < count:
            n = r.choice([4, 6, 8])
            lines = [str(n)] + [" ".join(str(r.randint(1, 20)) for _ in range(3)) for _ in range(n)]
            add("\n".join(lines) + "\n")
    elif pid == "P1134":
        for n in range(1, 21):
            add("%d\n" % n)
        while len(out) < count:
            add("%d\n" % r.randint(1, 20))
