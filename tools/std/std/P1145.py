# P1145 约瑟夫 · std：只需检查前 k 次淘汰；剩余 cnt 人时淘汰下标 idx=(idx+m-1)%cnt，必须恒 ≥k（坏人区），枚举最小 m。
import sys
def main():
    k=int(sys.stdin.read().strip()); m=k+1
    while True:
        idx=0; ok=True
        for cnt in range(2*k,k,-1):
            idx=(idx+m-1)%cnt
            if idx<k: ok=False; break
        if ok: print(m); return
        m+=1
main()
