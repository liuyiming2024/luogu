# P1125 朴素（逐个字母用 str.count 统计、质数用「试除 2..d-1 全部整数」判定）：
import sys

def main():
    s = sys.stdin.read().strip().split()[0]
    present = sorted(set(s))
    counts = [s.count(ch) for ch in present]
    d = max(counts) - min(counts)
    is_p = False
    if d >= 2:
        is_p = True
        for i in range(2, d):
            if d % i == 0: is_p = False; break
    if is_p: print("Lucky Word"); print(d)
    else: print("No Answer"); print(0)

if __name__ == "__main__": main()
