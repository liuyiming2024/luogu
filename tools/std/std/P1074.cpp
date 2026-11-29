// P1074 靶形数独 · std（位掩码 DFS，每次选候选数最少的空格）：
// 权重 w[r][c] = 6 + min(r,8-r,c,8-c)（最外圈 6 → 中心 10），
// 总分 = Σ w[r][c] * 格值；求最大值，无解输出 -1。
#include <bits/stdc++.h>
using namespace std;
int a[9][9], rowM[9], colM[9], boxM[9], W[9][9];
int best=-1;
int bid(int r,int c){ return (r/3)*3 + c/3; }
void dfs(){
    int br=-1,bc=-1,bmask=0,bcnt=10;
    for(int r=0;r<9;r++) for(int c=0;c<9;c++) if(a[r][c]==0){
        int mask = ~(rowM[r]|colM[c]|boxM[bid(r,c)]) & 0x1FF;
        int cnt=__builtin_popcount(mask);
        if(cnt<bcnt){ bcnt=cnt; br=r; bc=c; bmask=mask; if(cnt<=1) break; }
    }
    if(br<0){
        int s=0; for(int r=0;r<9;r++) for(int c=0;c<9;c++) s+=W[r][c]*a[r][c];
        best=max(best,s); return;
    }
    if(bcnt==0) return;
    int b=bid(br,bc);
    for(int v=1;v<=9;v++) if(bmask & (1<<(v-1))){
        a[br][bc]=v; rowM[br]|=1<<(v-1); colM[bc]|=1<<(v-1); boxM[b]|=1<<(v-1);
        dfs();
        rowM[br]^=1<<(v-1); colM[bc]^=1<<(v-1); boxM[b]^=1<<(v-1); a[br][bc]=0;
    }
}
int main(){
    for(int r=0;r<9;r++) for(int c=0;c<9;c++){
        W[r][c]=6+min(min(r,8-r),min(c,8-c));
        if(!(cin>>a[r][c])) return 0;
    }
    bool ok=true;
    for(int r=0;r<9&&ok;r++) for(int c=0;c<9&&ok;c++) if(a[r][c]){
        int v=a[r][c], bit=1<<(v-1), b=bid(r,c);
        if((rowM[r]|colM[c]|boxM[b]) & bit){ ok=false; break; }
        rowM[r]|=bit; colM[c]|=bit; boxM[b]|=bit;
    }
    if(!ok){ cout<<-1<<'\n'; return 0; }
    dfs(); cout<<best<<'\n'; return 0;
}
