# P1140 朴素：递归枚举三种对齐分支（无记忆化，指数级），取所有对应方式的最大相似度。
import sys
SC={'A':{'A':5,'C':-1,'G':-2,'T':-1,'-':-3},'C':{'A':-1,'C':5,'G':-3,'T':-2,'-':-4},
    'G':{'A':-2,'C':-3,'G':5,'T':-2,'-':-2},'T':{'A':-1,'C':-2,'G':-2,'T':5,'-':-1},
    '-':{'A':-3,'C':-4,'G':-2,'T':-1}}
def main():
    L=sys.stdin.read().splitlines(); a=L[0].split()[1]; b=L[1].split()[1]; n,m=len(a),len(b)
    NEG=-10**9
    def go(i,j):
        if i==n and j==m: return 0
        best=NEG
        if i<n and j<m: best=max(best,SC[a[i]][b[j]]+go(i+1,j+1))
        if i<n: best=max(best,SC[a[i]]['-']+go(i+1,j))
        if j<m: best=max(best,SC['-'][b[j]]+go(i,j+1))
        return best
    print(go(0,0))
main()
