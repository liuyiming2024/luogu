// P1092 虫食算 · std（按列从低位到高位 DFS + 进位剪枝）：
// 对第 col 列，枚举尚未赋值的 A[col]/B[col] 的候选数字；C[col] 由
// (a+b+carry)%n 唯一确定（若已赋值则必须相等），进位 (a+b+carry)/n 传给高一列；
// 最高列之后进位必须为 0。题面保证有且仅有一组解。
#include <bits/stdc++.h>
using namespace std;
int n; string A,B,C;
int val[26]; bool used[26]; bool found=false;
vector<int> unused(){
    vector<int> r; for(int v=0;v<n;v++) if(!used[v]) r.push_back(v); return r;
}
void dfs(int col,int carry){
    if(found) return;
    if(col<0){ if(carry==0){ found=true;
        for(int i=0;i<n;i++){ if(i) cout<<" "; cout<<val[i]; } cout<<"\n"; } return; }
    int ia=A[col]-'A', ib=B[col]-'A', ic=C[col]-'A';
    int oldA=val[ia]; bool newA=(oldA<0);
    vector<int> ca = newA ? unused() : vector<int>{oldA};
    for(int va:ca){
        if(newA){ val[ia]=va; used[va]=true; }
        int oldB=val[ib]; bool newB=(oldB<0);
        vector<int> cb = newB ? unused() : vector<int>{oldB};
        for(int vb:cb){
            if(newB){ val[ib]=vb; used[vb]=true; }
            int sum=va+vb+carry, need=sum%n, nc=sum/n;
            if(val[ic]>=0){
                if(val[ic]==need) dfs(col-1,nc);
            } else if(!used[need]){
                val[ic]=need; used[need]=true;
                dfs(col-1,nc);
                used[need]=false; val[ic]=-1;
            }
            if(newB){ used[vb]=false; val[ib]=-1; }
            if(found) break;
        }
        if(newA){ used[va]=false; val[ia]=-1; }
        if(found) break;
    }
}
int main(){
    if(!(cin>>n)) return 0;
    cin>>A>>B>>C;
    memset(val,-1,sizeof(val)); memset(used,0,sizeof(used));
    dfs(n-1,0);
    return 0;
}
