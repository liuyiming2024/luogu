# P1139 单向双轨道 · std：BFS（A 降序进站、B/C 为栈、到达序列为 D 从左到右的逆序），按 (L,R) 字典序扩展得最短且字典序最小操作序列。
import sys
from collections import deque
def main():
    L=sys.stdin.read().split(); n=int(L[0]); target=L[1].strip()
    A="".join(chr(97+i) for i in range(n))[::-1]; need=tuple(reversed(target))
    ops=[("A","B"),("A","C"),("A","D"),("B","D"),("C","D")]
    start=(0,(),(),()); q=deque([(start,[])]); seen={start}
    while q:
        (i,B,C,arr),path=q.popleft()
        if i==n and not B and not C and arr==need:
            sys.stdout.write("\n".join(path)+"\n"); return
        for l,r in ops:
            ni,nB,nC,na=i,B,C,arr
            if l=="A":
                if i>=n: continue
                h=A[i]; ni=i+1
                if r=="B": nB=B+(h,)
                elif r=="C": nC=C+(h,)
                else: na=arr+(h,)
                if len(na)>len(need) or need[:len(na)]!=na: continue
            elif l=="B":
                if not B: continue
                h=B[-1]; nB=B[:-1]; na=arr+(h,)
                if len(na)>len(need) or need[:len(na)]!=na: continue
            else:
                if not C: continue
                h=C[-1]; nC=C[:-1]; na=arr+(h,)
                if len(na)>len(need) or need[:len(na)]!=na: continue
            st=(ni,nB,nC,na)
            if st in seen: continue
            seen.add(st); q.append((st,path+["%s %s %s"%(h,l,r)]))
    print("NO")
main()
