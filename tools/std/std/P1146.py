# P1146 硬币翻转 · std：N 为偶数时最短 S=N，第 i 次翻「除第 i 枚外的全部」（每枚恰被翻 N-1 次为奇数次），按 i 升序即字典序最小。
import sys
def main():
    N=int(sys.stdin.read().strip()); st=[0]*N; out=[str(N)]
    for skip in range(N):
        st=[1-st[k] if k!=skip else st[k] for k in range(N)]
        out.append("".join(map(str,st)))
    sys.stdout.write("\n".join(out)+"\n")
main()
