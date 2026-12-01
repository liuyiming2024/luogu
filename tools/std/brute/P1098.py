# P1098 朴素（**按 '-' 切段 + 逐边界独立判断 + join 重组**，与 std 的逐字符扫描结构不同）：
# 用原串 split('-') 后的片段边界来定位每个减号的左右紧邻字符，判断只依赖原串。
import sys

def main():
    d = sys.stdin.read().split("\n")
    p1, p2, p3 = map(int, d[0].split())
    s = d[1].strip()
    parts = s.split('-')
    def is_lower(c): return 'a' <= c <= 'z'
    def is_dig(c): return '0' <= c <= '9'
    out = [parts[0]]
    for i in range(1, len(parts)):
        prev, cur = parts[i-1], parts[i]
        L = prev[-1] if prev else ''
        R = cur[0] if cur else ''
        same = L and R and ((is_lower(L) and is_lower(R)) or (is_dig(L) and is_dig(R)))
        if not (same and R > L):
            out.append('-'); out.append(cur); continue
        if ord(R) == ord(L) + 1:
            out.append(cur); continue
        seq = [chr(c) for c in range(ord(L)+1, ord(R))]
        if p3 == 2: seq = seq[::-1]
        buf = []
        for c in seq:
            if p1 == 3: f = '*'
            elif is_dig(c): f = c
            elif p1 == 2: f = c.upper()
            else: f = c
            buf.append(f * p2)
        out.append("".join(buf)); out.append(cur)
    print("".join(out))

if __name__ == "__main__": main()
