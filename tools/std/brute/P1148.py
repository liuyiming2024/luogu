# P1148 朴素：把每张计分牌按「玩家」分组后逐张查表累加，红心全同家与 C10 用集合成员判断另写一遍。
import sys
HV=[0,-50,-2,-3,-4,-5,-6,-7,-8,-9,-10,-20,-30,-40]
def one(cards):
    base=0
    hearts=[c for c in cards if c.startswith('H')]
    if len(hearts)==13:
        base+=200
        if not ('S12' in cards and 'D11' in cards):
            if 'S12' in cards: base-=100
            if 'D11' in cards: base+=100
        else: base+=300
    else:
        for c in cards:
            if c.startswith('H'): base+=HV[int(c[1:])]
            elif c=='S12': base-=100
            elif c=='D11': base+=100
    if cards==['C10']: return 50
    if 'C10' in cards: return base*2
    return base
def main():
    tok=sys.stdin.read().split(); i=0; out=[]
    while True:
        rows=[]; total=0
        for _ in range(4):
            c=int(tok[i]); i+=1; rows.append(tok[i:i+c]); i+=c; total+=c
        if total==0: break
        vals=[one(r) for r in rows]
        out.append(" ".join(("%+d"%v if v!=0 else "0") for v in vals))
    print("\n".join(out))
main()
