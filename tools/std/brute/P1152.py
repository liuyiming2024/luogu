# P1152 朴素：用集合逐个检查 1..n-1 每个整数是否恰好出现一次（不排序比较）。
import sys
def main():
    d=list(map(int,sys.stdin.buffer.read().split())); i=0; out=[]
    while i<len(d):
        n=d[i]; a=d[i+1:i+1+n]; i+=1+n
        ds=[abs(a[j+1]-a[j]) for j in range(n-1)]
        bag=set(ds); ok=(len(bag)==len(ds) and all(1<=x<=n-1 for x in ds) and all(t in bag for t in range(1,n)))
        out.append("Jolly" if ok else "Not jolly")
    print("\n".join(out))
main()
