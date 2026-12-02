# P1138 朴素：值域计数（数组下标即数值），从小到大逐格数出第 k 个出现过的值。
import sys
def main():
    d=sys.stdin.buffer.read().split(); n,k=int(d[0]),int(d[1]); v=[int(x) for x in d[2:2+n]]
    hi=max(v); cnt=[0]*(hi+1)
    for x in v: cnt[x]=1
    seen=0
    for x in range(hi+1):
        if cnt[x]:
            seen+=1
            if seen==k: print(x); return
    print("NO RESULT")
main()
