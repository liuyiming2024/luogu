# P1146 朴素：把「翻 N-1 枚」看成 2^N 状态上的操作，BFS 求到全 1 的最短路径，按操作向量字典序扩展。
import sys
from collections import deque
def main():
    N=int(sys.stdin.read().strip()); target=(1<<N)-1
    moves=[]
    for skip in range(N):
        vec="".join('0' if i==skip else '1' for i in range(N))
        mask=int(vec[::-1],2); moves.append((vec,mask))
    moves.sort()
    q=deque([(0,[])]); seen={0}
    while q:
        st,path=q.popleft()
        if st==target:
            print(len(path))
            cur=0; out=[]
            for mask in path:
                cur^=mask; out.append("".join('1' if cur>>i&1 else '0' for i in range(N)))
            print("\n".join(out)); return
        for vec,mask in moves:
            ns=st^mask
            if ns not in seen:
                seen.add(ns); q.append((ns,path+[mask]))
main()
