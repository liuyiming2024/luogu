# P1079 朴素（**构建 26×26 加密表逐行查表反解**，不用算术取模）：
# 与 std 的「密钥位移算术」是完全不同的实现路径。
import sys

def main():
    lines = sys.stdin.read().split("\n")
    key = lines[0].strip(); cipher = lines[1].strip()
    table = [["" for _ in range(26)] for _ in range(26)]
    for m in range(26):
        for kk in range(26):
            table[m][kk] = chr(ord('A') + (m + kk) % 26)
    out = []
    for i, ch in enumerate(cipher):
        kk = ord(key[i % len(key)].lower()) - ord('a')
        row = table[kk]        # 固定密钥列，找密文字母所在行 = 明文
        idx = None
        for m in range(26):
            if row[m] == ch.upper(): idx = m; break
        base = 'A' if ch.isupper() else 'a'
        out.append(chr(ord(base) + idx))
    print("".join(out))

if __name__ == "__main__": main()
