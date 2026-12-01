# P1102 朴素（**双重循环枚举全部有序位置对 (i,j)**，逐个检查 a_i − a_j = C；不做值计数）：
# O(N²)，对拍限 N≤200（如实标注）。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    N, C = d[0], d[1]; a = d[2:2+N]
    ans = 0
    for i in range(N):
        for j in range(N):
            if a[i] - a[j] == C: ans += 1
    print(ans)

if __name__ == "__main__": main()
