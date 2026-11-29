// P1073 最优贸易 · std（队列松弛：正向最小买入价 + 反向最大卖出价）：
// dmin[v] = 从 1 到 v 的任意路径上可遇到的最低价；
// dmax[v] = 从 v 到 n 的任意路径上可遇到的最高价（在反图上从 n 松弛）。
// 答案 max(dmax[v]-dmin[v])，允许重复经过城市（松弛天然覆盖环）。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n,m; if(!(cin>>n>>m)) return 0;
    vector<int> pr(n+1); for(int i=1;i<=n;i++) cin>>pr[i];
    vector<vector<int>> g(n+1), rg(n+1);
    for(int q=0;q<m;q++){
        int x,y,z; cin>>x>>y>>z;
        g[x].push_back(y); rg[y].push_back(x);
        if(z==2){ g[y].push_back(x); rg[x].push_back(y); }
    }
    const int INF=1e9;
    vector<int> dmin(n+1,INF), dmax(n+1,-INF);
    queue<int> qu;
    dmin[1]=pr[1]; qu.push(1);
    while(!qu.empty()){
        int u=qu.front(); qu.pop();
        int cand=min(dmin[u], pr[u]);
        if(cand<dmin[u]) dmin[u]=cand;
        for(int v:g[u]){
            int nv=min(dmin[u], pr[v]);
            if(nv<dmin[v]){ dmin[v]=nv; qu.push(v); }
        }
    }
    qu.push(n); dmax[n]=pr[n];
    while(!qu.empty()){
        int u=qu.front(); qu.pop();
        int cv=max(dmax[u], pr[u]);
        if(cv>dmax[u]) dmax[u]=cv;
        for(int v:rg[u]){          // 反图：v 能到达 u（故 v 能到达 n）
            int nv=max(dmax[u], pr[v]);
            if(nv>dmax[v]){ dmax[v]=nv; qu.push(v); }
        }
    }
    int ans=0;
    for(int i=1;i<=n;i++) if(dmin[i]<INF && dmax[i]>-INF)
        ans=max(ans, dmax[i]-dmin[i]);
    cout<<ans<<'\n'; return 0;
}
