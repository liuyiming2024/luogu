# P1092 朴素（**枚举全部 n! 个字母→数字排列**，按题面 n 进制加法逐列带进位验证）：
# 不做按列 DFS 剪枝；指数级，对拍限 n≤6（6! = 720）。
import sys, itertools

def main():
    d = sys.stdin.read().split()
    n = int(d[0]); A, B, C = d[1].strip(), d[2].strip(), d[3].strip()
    for perm in itertools.permutations(range(n)):
        mp = {chr(ord('A')+i): perm[i] for i in range(n)}
        carry = 0; ok = True
        for col in range(n-1, -1, -1):
            s = mp[A[col]] + mp[B[col]] + carry
            if s % n != mp[C[col]]: ok = False; break
            carry = s // n
        if ok and carry == 0:
            print(" ".join(map(str, perm))); return
    print("")

if __name__ == "__main__": main()
