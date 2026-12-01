# P1087 朴素（**显式栈迭代后序遍历**，不用递归函数）：
# 栈中 (l, r, visited)，visited 时输出该区间类型；否则按「根→右→左」压栈使左先出。
import sys

def main():
    d = sys.stdin.read().split()
    n = int(d[0]); s = d[1].strip()
    def kind(l, r):
        seg = s[l:r+1]
        if '0' in seg and '1' in seg: return 'F'
        return 'B' if '0' in seg else 'I'
    out = []
    st = [(0, (1 << n) - 1, False)]
    while st:
        l, r, vis = st.pop()
        if vis:
            out.append(kind(l, r)); continue
        st.append((l, r, True))
        if l < r:
            mid = (l + r) // 2
            st.append((mid+1, r, False))
            st.append((l, mid, False))
    print("".join(out))

if __name__ == "__main__": main()
