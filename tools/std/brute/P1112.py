# P1112 朴素（**逐个判定 [L,R] 内每个数**：把 v 转成 B 进制数字串，检查是否两数字交替）：
# 不做「按进制生成」；对拍限 R−L≤3000（如实标注）。
import sys

def digits(v, B):
    ds = []
    while v:
        ds.append(v % B); v //= B
    return ds[::-1] if ds else [0]

def is_wave(v, B):
    ds = digits(v, B)
    if len(ds) == 1: return True
    if ds[0] == ds[1]: return False
    return all(ds[i] == ds[i % 2] for i in range(len(ds)))

def main():
    l, r, L, R, k = map(int, sys.stdin.read().split())
    for v in range(L, R+1):
        c = sum(1 for B in range(l, r+1) if is_wave(v, B))
        if c >= k: print(v)

if __name__ == "__main__": main()
