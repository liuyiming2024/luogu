# P1067 朴素（先构造**每项完整 token**，再独立决定连接符并 join；分支结构与 std 不同）：
import sys

def main():
    lines = sys.stdin.read().strip().split("\n")
    n = int(lines[0].split()[0])
    coeffs = list(map(int, lines[1].split()))
    toks = []      # (符号数字前缀, x 部分)
    for i, c in enumerate(coeffs):
        deg = n - i
        if c == 0: continue
        ab = abs(c)
        num = "" if (ab == 1 and deg > 0) else str(ab)
        if deg > 1: var = "x^" + str(deg)
        elif deg == 1: var = "x"
        else: var = ""
        toks.append((c, num, var))
    if not toks:
        print(0); return
    pieces = []
    for pos, (c, num, var) in enumerate(toks):
        if pos == 0:
            sign = "-" if c < 0 else ""
        else:
            sign = "+" if c > 0 else "-"
        pieces.append(sign + num + var)
    print("".join(pieces))

if __name__ == "__main__": main()
