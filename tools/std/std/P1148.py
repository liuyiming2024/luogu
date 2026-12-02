# P1148 拱猪计分 · std：逐家按红心是否全在同一家计基础分，再处理 C10（独张 +50，否则基础分翻倍），正数带 + 号。
import sys
HV=[0,-50,-2,-3,-4,-5,-6,-7,-8,-9,-10,-20,-30,-40]
def score(hand):
    hearts=sum(1 for v in hand if v[0]=='H'); tot=0
    if hearts==13:
        tot=200
        if 'S12' in hand and 'D11' in hand: tot=500
        else:
            if 'S12' in hand: tot-=100
            if 'D11' in hand: tot+=100
    else:
        for v in hand:
            if v[0]=='H': tot+=HV[int(v[1:])]
            elif v=='S12': tot-=100
            elif v=='D11': tot+=100
    if 'C10' in hand:
        if len(hand)==1: return 50
        return tot*2
    return tot
def main():
    tok=sys.stdin.read().split(); i=0; out=[]
    while True:
        hands=[]; total=0
        for _ in range(4):
            c=int(tok[i]); i+=1; hands.append(tok[i:i+c]); i+=c; total+=c
        if total==0: break
        out.append(" ".join(("%+d"%v if v else "0") for v in (score(h) for h in hands)))
    sys.stdout.write("\n".join(out)+"\n")
main()
