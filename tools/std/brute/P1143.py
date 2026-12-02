# P1143 朴素：用内置 int(s, n) 解析源进制，再用 divmod 逐位拆目标进制（与 std 的逐位累加不同路径）。
import sys
def main():
    L=sys.stdin.read().split(); n=int(L[0]); s=L[1]; m=int(L[2]); val=int(s,n)
    digs="0123456789ABCDEF"; acc=[]
    if val==0: acc=["0"]
    while val:
        val,r=divmod(val,m); acc.append(digs[r])
    print("".join(reversed(acc)))
main()
