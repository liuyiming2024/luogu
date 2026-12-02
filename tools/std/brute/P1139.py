# P1139 朴素：迭代加深 DFS 枚举操作序列（不用队列），逐深度找首个可行序列即最短且字典序最小。
import sys
def main():
    L=sys.stdin.read().split(); n=int(L[0]); target=L[1].strip()
    A="".join(chr(97+i) for i in range(n))[::-1]; need=tuple(reversed(target))
    ops=[("A","B"),("A","C"),("A","D"),("B","D"),("C","D")]
    start=(0,(),(),())
    for limit in range(1,3*n+1):
        seen=set()
        def dfs(st,path):
            i,B,C,arr=st
            if len(path)==limit:
                return path[:] if (i==n and not B and not C and arr==need) else None
            key=(st,tuple(path))
            if key in seen: return None
            seen.add(key)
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
                res=dfs((ni,nB,nC,na),path+["%s %s %s"%(h,l,r)])
                if res is not None: return res
            return None
        r=dfs(start,[])
        if r is not None:
            sys.stdout.write("\n".join(r)+"\n"); return
    print("NO")
main()
