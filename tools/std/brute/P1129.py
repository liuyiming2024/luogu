# P1129 朴素（**枚举全部 n! 个列排列**，逐个检查对角线是否全为 1；不做二分匹配）：
# 对拍限 n≤6（如实标注）。
import sys, itertools

def main():
    d = list(map(int, sys.stdin.read().split()))
    T = d[0]; idx = 1; out = []
    for _ in range(T):
        n = d[idx]; idx += 1
        a = [d[idx+i*n:idx+(i+1)*n] for i in range(n)]; idx += n*n
        ok = False
        for perm in itertools.permutations(range(n)):
            if all(a[i][perm[i]] == 1 for i in range(n)): ok = True; break
        out.append("Yes" if ok else "No")
    print("\n".join(out))

if __name__ == "__main__": main()
