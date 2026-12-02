# P1152 欢乐的跳 · std：相邻差的绝对值必须恰好是 1..n-1 的一个排列；n=1 视为 Jolly。
import sys
def main():
    d=list(map(int,sys.stdin.buffer.read().split())); i=0; out=[]
    while i<len(d):
        n=d[i]; a=d[i+1:i+1+n]; i+=1+n
        ds=[abs(a[j+1]-a[j]) for j in range(n-1)]
        out.append("Jolly" if (n==1 or sorted(ds)==list(range(1,n))) else "Not jolly")
    sys.stdout.write("\n".join(out)+"\n")
main()
