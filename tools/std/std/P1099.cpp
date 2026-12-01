// P1099 树网的核 · std（Floyd 全源最短路 + 枚举直径路径上的段 + 垂足公式）：
// 题面逐字：F 是某直径上的一段、两端为结点、长度 ≤ s、使 ECC(F)=max_v D(v,F) 最小。
// 树上恒有 D(v, [a,b]) = (d(v,a)+d(v,b)-d(a,b))/2，据此 O(1) 算每个 v 的距离。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n,s; if(!(cin>>n>>s)) return 0;
    const long long INF=4e18;
    vector<vector<long long>> d(n, vector<long long>(n,INF));
    vector<vector<int>> nxt(n, vector<int>(n,-1));
    for(int i=0;i<n;i++){ d[i][i]=0; nxt[i][i]=i; }
    for(int q=0;q<n-1;q++){
        int u,v,w; cin>>u>>v>>w; --u;--v;
        d[u][v]=d[v][u]=w; nxt[u][v]=v; nxt[v][u]=u;
    }
    for(int k=0;k<n;k++) for(int i=0;i<n;i++) for(int j=0;j<n;j++)
        if(d[i][k]+d[k][j]<d[i][j]){ d[i][j]=d[i][k]+d[k][j]; nxt[i][j]=nxt[i][k]; }
    long long D=0;
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) D=max(D,d[i][j]);
    long long best=INF;
    for(int p=0;p<n;p++) for(int q=0;q<n;q++) if(d[p][q]==D){
        vector<int> path; int u=p; path.push_back(u);
        while(u!=q){ u=nxt[u][q]; path.push_back(u); }
        for(size_t a=0;a<path.size();a++) for(size_t b=a;b<path.size();b++){
            int A=path[a], B=path[b];
            if(d[A][B]>s) continue;
            long long ecc=0;
            for(int v=0;v<n;v++)
                ecc=max(ecc, (d[v][A]+d[v][B]-d[A][B])/2);
            best=min(best,ecc);
        }
    }
    cout<<best<<'\n'; return 0;
}
