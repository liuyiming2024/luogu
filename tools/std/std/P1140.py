# P1140 相似基因 · std：带空位罚分的全局对齐 DP，f[i][j] 取「配对 / a_i 对空位 / b_j 对空位」三者最大。
import sys
SC={'A':{'A':5,'C':-1,'G':-2,'T':-1,'-':-3},'C':{'A':-1,'C':5,'G':-3,'T':-2,'-':-4},
    'G':{'A':-2,'C':-3,'G':5,'T':-2,'-':-2},'T':{'A':-1,'C':-2,'G':-2,'T':5,'-':-1},
    '-':{'A':-3,'C':-4,'G':-2,'T':-1}}
def main():
    L=sys.stdin.read().splitlines(); a=L[0].split()[1]; b=L[1].split()[1]; n,m=len(a),len(b)
    NEG=-10**9; f=[[NEG]*(m+1) for _ in range(n+1)]; f[0][0]=0
    for i in range(1,n+1): f[i][0]=f[i-1][0]+SC[a[i-1]]['-']
    for j in range(1,m+1): f[0][j]=f[0][j-1]+SC['-'][b[j-1]]
    for i in range(1,n+1):
        for j in range(1,m+1):
            f[i][j]=max(f[i-1][j-1]+SC[a[i-1]][b[j-1]], f[i-1][j]+SC[a[i-1]]['-'], f[i][j-1]+SC['-'][b[j-1]])
    print(f[n][m])
main()
