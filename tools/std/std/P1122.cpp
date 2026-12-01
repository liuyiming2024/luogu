// P1122 最大子树和 · std（树形 DP）：f[u]=a[u]+Σ max(0,f[v])，ans=max f[u]。
// 题面逐字：剪掉枝条扔掉一株，最后剩下的必是包含 u 的连通子树。
#include <bits/stdc++.h>
using namespace std;
int n, a[16005];
vector<vector<int>> g;
long long f[16005], ans=LLONG_MIN;
void dfs(int u,int p){
    f[u]=a[u];
    for(int v:g[u]) if(v!=p){ dfs(v,u); if(f[v]>0) f[u]+=f[v]; }
    ans=max(ans,f[u]);
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    if(!(cin>>n)) return 0;
    g.assign(n+1,{});
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int q=0;q<n-1;q++){ int u,v; cin>>u>>v; g[u].push_back(v); g[v].push_back(u); }
    dfs(1,0); cout<<ans<<'\n'; return 0;
}
