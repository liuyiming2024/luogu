# P1136 迎接仪式 · std：逐位 DP 构造目标串，代价=「目标为 j 而原串为 z」的位置数（=交换次数），最大 j→z 跳变数即答案。
import sys
def main():
    L=sys.stdin.read().split(); N,K=int(L[0]),int(L[1]); s=L[2]; J=s.count('j')
    NEG=-10**9; dp={(0,0,0):0}
    for i in range(N):
        nd={}
        for (a,last,c),v in dp.items():
            for ch in (1,2):
                na=a+(ch==1)
                if na>J: continue
                nc=c+(ch==1 and s[i]!='j')
                if nc>K: continue
                add=1 if (last==1 and ch==2) else 0
                key=(na,ch,nc)
                if nd.get(key,NEG)<v+add: nd[key]=v+add
        dp=nd
    print(max([v for (a,last,c),v in dp.items() if a==J and c<=K] or [0]))
main()
