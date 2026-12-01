# P1121 朴素（**枚举环上两段的所有起止位置**：把环复制成 2n，枚举第一段 [l1,r1]、
# 第二段 [l2,r2]，要求两段长度和 ≤ n、互不重叠（环意义下），直接前缀求和）：
# 绝对正确的定义式实现，不用任何公式；对拍限 n≤9（如实标注）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; a = d[1:1+n]
    b = a + a
    pre = [0]*(2*n+1)
    for i in range(2*n): pre[i+1] = pre[i] + b[i]
    total = sum(a)
    best = None
    for l1 in range(n):
        for len1 in range(1, n+1):
            r1 = l1 + len1 - 1
            if len1 > n: break
            for l2 in range(r1+1, n+len1):     # 第二段在第一段之后，总跨度 ≤ n
                for len2 in range(1, n+1):
                    r2 = l2 + len2 - 1
                    if r2 >= l1 + n: break
                    if len1 + len2 > n: break
                    v = (pre[r1+1]-pre[l1]) + (pre[r2+1]-pre[l2])
                    if best is None or v > best: best = v
    print(best if best is not None else 0)

if __name__ == "__main__": main()
