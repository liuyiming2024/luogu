# P1154 奶牛分厩 · std：K 至少为 N；从 N 起枚举，用集合判 S_i mod K 是否互异，首个无冲突即答案。
import sys
def main():
    d=list(map(int,sys.stdin.buffer.read().split())); N=d[0]; S=d[1:1+N]; K=N
    while True:
        seen=set(); ok=True
        for x in S:
            r=x%K
            if r in seen: ok=False; break
            seen.add(r)
        if ok: print(K); return
        K+=1
main()
