# P1143 进制转换 · std：n 进制字符串逐位累加成十进制，再反复除 m 取余拼 m 进制（>9 用大写字母）。
import sys
def main():
    L=sys.stdin.read().split(); n=int(L[0]); s=L[1]; m=int(L[2])
    val=0
    for ch in s: val=val*n+int(ch,16)
    if val==0: print(0); return
    digs="0123456789ABCDEF"; out=""
    while val: out=digs[val%m]+out; val//=m
    print(out)
main()
