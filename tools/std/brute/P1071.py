# P1071 朴素（dict + 集合基数检查 + 列表推导翻译，与 std 的数组/逐字符循环不同）：
import sys

def main():
    lines = sys.stdin.read().split()
    if len(lines) < 3: return
    A, B, C = lines[0].strip(), lines[1].strip(), lines[2].strip()
    pairs = list(zip(B, A))                 # (原文字母, 密字)
    fwd = {}
    rev = {}
    good = True
    for x, y in pairs:
        if x in fwd and fwd[x] != y: good = False
        if y in rev and rev[y] != x: good = False
        fwd[x] = y; rev[y] = x
    if len(set(B)) != 26: good = False
    if len(set(fwd.values())) != len(fwd): good = False
    if not good:
        print("Failed"); return
    try:
        print("".join(rev[ch] for ch in C))
    except KeyError:
        print("Failed")

if __name__ == "__main__": main()
