# P1138 第 k 小整数 · std：排序去重后取第 k 个，越界输出 NO RESULT。
import sys
def main():
    d=sys.stdin.buffer.read().split(); n,k=int(d[0]),int(d[1])
    v=sorted({int(x) for x in d[2:2+n]})
    print(v[k-1] if k<=len(v) else "NO RESULT")
main()
