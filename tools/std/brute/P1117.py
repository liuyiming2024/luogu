# P1117 朴素（**枚举所有子串、所有 AABB 拆分，直接字符串切片比较**；不做哈希/差分）：
# 复杂度 O(n^4)，对拍限 n≤12（如实标注）。
import sys

def main():
    lines = sys.stdin.read().strip().split("\n")
    T = int(lines[0])
    out = []
    for q in range(T):
        S = lines[1+q].strip(); n = len(S); ans = 0
        for l in range(n):
            for r in range(l+1, n+1):        # 子串 S[l:r]
                sub = S[l:r]; L = len(sub)
                for m in range(1, L):        # AABB 的分界点（A 占 [0,m)，B 占 [m,L) 之内）
                    # A 长度 la, B 长度 lb，且 2*la + 2*lb == L
                    for la in range(1, m//2+1):
                        if 2*la != m: continue
                        lb = (L-m)//2
                        if 2*lb != L-m or lb < 1: continue
                        A = sub[:la]; B = sub[m:m+lb]
                        if sub[:2*la] == A+A and sub[m:] == B+B:
                            ans += 1
        out.append(str(ans))
    print("\n".join(out))

if __name__ == "__main__": main()
