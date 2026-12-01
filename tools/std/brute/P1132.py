# P1132 朴素（**对每个询问单独做迭代加深 DFS（IDDFS）**，不复用全图 BFS）：
# 深度上界从 0 递增，第一次找到目标即返回；对拍限 len(s)≤4、深度≤5（如实标注）。
import sys

def neighbors(u, LIM):
    n = len(u); out = set()
    for i in range(n):
        for j in range(i+1, n):
            v = list(u); v[i], v[j] = v[j], v[i]
            w = "".join(v)
            if w != u: out.add(w)
    if n >= 2:
        for i in range(n): out.add(u[:i] + u[i+1:])
    if n < LIM:
        for i in range(n-1):
            for x in "123456789":
                if u[i] < x < u[i+1]: out.add(u[:i+1] + x + u[i+1:])
    return out

def main():
    lines = sys.stdin.read().strip().split("\n")
    s = lines[0].strip(); m = int(lines[1])
    qs = [lines[2+i].strip() for i in range(m)]
    LIM = len(s)
    for t in qs:
        found = -1
        for depth in range(0, 7):
            seen = {s: 0}
            stack = [(s, 0)]
            hit = False
            while stack:
                u, d = stack.pop()
                if u == t: found = d; hit = True; break
                if d >= depth: continue
                for v in neighbors(u, LIM):
                    if v not in seen or seen[v] > d+1:
                        seen[v] = d+1; stack.append((v, d+1))
            if hit: break
        print(found)

if __name__ == "__main__": main()
