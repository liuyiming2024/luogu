// P1131 [ZJOI2007] 时态同步 · std（树形 DP）：
// f[u] = u 的子树内终止节点到 u 的最大距离；每条子边需补到 f[u]，累加差值即答案。
#include <bits/stdc++.h>
using namespace std;
int n,S;
vector<vector<pair<int,int>>> g;
long long ans=0, f[500005];
void dfs(int u,int p){
    long long mx=0;
    for(auto [v,w]:g[u]) if(v!=p){ dfs(v,u); mx=max(mx, f[v]+w); }
    f[u]=mx;
    for(auto [v,w]:g[u]) if(v!=p) ans += mx-(f[v]+w);
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    if(!(cin>>n>>S)) return 0;
    g.assign(n+1,{});
    for(int q=0;q<n-1;q++){ int a,b,t; cin>>a>>b>>t; g[a].push_back({b,t}); g[b].push_back({a,t}); }
    dfs(S,0); cout<<ans<<'\n'; return 0;
}
