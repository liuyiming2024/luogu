# P1145 朴素：枚举 m，用列表显式 pop 完整模拟约瑟夫过程，前 k 次淘汰必须全是坏人（编号 ≥k）。
import sys
def main():
    k=int(sys.stdin.read().strip()); m=1
    while True:
        people=list(range(2*k)); cur=0; ok=True
        for _ in range(k):
            cur=(cur+m-1)%len(people)
            if people.pop(cur)<k: ok=False; break
            if len(people): cur%=len(people)
        if ok: print(m); return
        m+=1
main()
