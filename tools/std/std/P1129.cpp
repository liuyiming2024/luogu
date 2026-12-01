// P1129 [ZJOI2007] 矩阵游戏 · std（行→列二分图匈牙利求完美匹配）：
// 题面逐字：交换任意两行/两列后主对角线全黑 ⟺ 存在行与列的完美匹配（黑格为边）。
#include <bits/stdc++.h>
using namespace std;
int n, matchCol[205];
vector<vector<int>> g;
bool vis[205];
bool aug(int u){
    for(int v:g[u]) if(!vis[v]){ vis[v]=true;
        if(matchCol[v]==0 || aug(matchCol[v])){ matchCol[v]=u; return true; } }
    return false;
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int T; if(!(cin>>T)) return 0;
    while(T--){
        cin>>n; g.assign(n+1,{}); memset(matchCol,0,sizeof(matchCol));
        for(int i=1;i<=n;i++) for(int j=1;j<=n;j++){ int x; cin>>x; if(x) g[i].push_back(j); }
        int cnt=0;
        for(int i=1;i<=n;i++){ memset(vis,0,sizeof(vis)); if(aug(i)) cnt++; }
        cout<<(cnt==n?"Yes":"No")<<"\n";
    }
    return 0;
}
