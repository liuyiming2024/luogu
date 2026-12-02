# P1137 朴素：对每个终点做记忆化 DFS，显式枚举所有以它结尾的路径取最长（DAG，指数级）。
import sys
sys.setrecursionlimit(10000)
def main():
    d=sys.stdin.buffer.read().split(); N,M=int(d[0]),int(d[1]); pred=[[] for _ in range(N+1)]; it=iter(d[2:])
    for x,y in zip(it,it): pred[int(y)].append(int(x))
    memo={}
    def f(v):
        if v in memo: return memo[v]
        memo[v]=1+max((f(u) for u in pred[v]),default=0)
        return memo[v]
    print("\n".join(str(f(v)) for v in range(1,N+1)))
main()
