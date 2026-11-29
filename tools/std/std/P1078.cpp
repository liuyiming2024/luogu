// P1078 文化之旅（疑似错题）· std（DFS 枚举所有满足文化约束的路径）：
// 题面逐字：每到一个国家学习其文化；不愿重复学习同一种文化；
// 若目标国文化 C_v 排斥已学文化 c（题面「文化 i 排斥外来文化 j」，由样例逐字校准为 a[C_v][c]）则不能进入。
// 边权为正，dist>=ans 剪枝。疑似错题，对拍只在 N≤6 小规模构造数据上做（如实标注）。
#include <bits/stdc++.h>
using namespace std;
int N,K,M,S,T;
vector<int> C;
vector<vector<int>> a;
vector<vector<pair<int,int>>> adj;
int ans=INT_MAX;
void dfs(int u,int dist,vector<char>&learned){
    if(dist>=ans) return;
    if(u==T){ ans=min(ans,dist); return; }
    for(auto&e:adj[u]){
        int v=e.first, w=e.second, cv=C[v];
        if(learned[cv]) continue;
        bool blocked=false;
        for(int c=1;c<=K;c++) if(learned[c] && a[cv][c]){ blocked=true; break; }
        if(blocked) continue;
        learned[cv]=1; dfs(v,dist+w,learned); learned[cv]=0;
    }
}
int main(){
    if(!(cin>>N>>K>>M>>S>>T)) return 0;
    C.assign(N+1,0); for(int i=1;i<=N;i++) cin>>C[i];
    a.assign(K+1, vector<int>(K+1,0));
    for(int i=1;i<=K;i++) for(int j=1;j<=K;j++) cin>>a[i][j];
    adj.assign(N+1,{});
    for(int q=0;q<M;q++){ int u,v,w; cin>>u>>v>>w; adj[u].push_back({v,w}); adj[v].push_back({u,w}); }
    vector<char> learned(K+1,0); learned[C[S]]=1;
    dfs(S,0,learned);
    cout<<(ans==INT_MAX?-1:ans)<<'\n'; return 0;
}
