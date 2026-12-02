# P1136 朴素：BFS 枚举「≤K 次任意交换」能到达的全部字符串，逐个统计 jz 子串数取最大。
import sys
from collections import deque
def jz(s): return sum(1 for i in range(len(s)-1) if s[i]=='j' and s[i+1]=='z')
def main():
    L=sys.stdin.read().split(); N,K=int(L[0]),int(L[1]); s=L[2]
    seen={s:0}; q=deque([s]); best=jz(s)
    while q:
        cur=q.popleft(); d=seen[cur]
        best=max(best,jz(cur))
        if d>=K: continue
        for i in range(N):
            for j in range(i+1,N):
                if cur[i]==cur[j]: continue
                t=list(cur); t[i],t[j]=t[j],t[i]; t="".join(t)
                if t not in seen:
                    seen[t]=d+1; q.append(t)
    print(best)
main()
