// P1111 修复公路 · std（按完成时间升序加边 + 并查集）：首次全连通的时刻即答案。
#include <bits/stdc++.h>
using namespace std;
struct DSU{ vector<int> p; DSU(int n):p(n+1){ iota(p.begin(),p.end(),0); }
    int find(int x){ return p[x]==x?x:p[x]=find(p[x]); }
    bool unite(int a,int b){ a=find(a); b=find(b); if(a==b) return false; p[a]=b; return true; } };
int main(){
    int N,M; if(!(cin>>N>>M)) return 0;
    vector<tuple<int,int,int>> e(M);
    for(int i=0;i<M;i++){ int x,y,t; cin>>x>>y>>t; e[i]={t,x,y}; }
    sort(e.begin(),e.end());
    DSU d(N); int comps=N;
    for(auto&x:e){
        int t=get<0>(x), u=get<1>(x), v=get<2>(x);
        if(d.unite(u,v)) comps--;
        if(comps==1){ cout<<t<<'\n'; return 0; }
    }
    cout<<-1<<'\n'; return 0;
}
