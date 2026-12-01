// P1127 词链 · std（按字典序贪心 + 每步校验剩余图存在欧拉路径）：
// 每条单词是一条边（首字母→末字母）。每步按字典序试下一条边，临时移除后检查
// 剩余边的度条件与弱连通性；可行才真正采用。第一个完整方案即字典序最小词链。
#include <bits/stdc++.h>
using namespace std;
int n;
vector<string> w;
vector<char> used;
bool feasible(int start){
    vector<int> deg(26,0); int edges=0;
    vector<vector<int>> adj(26);
    for(int i=0;i<n;i++) if(!used[i]){
        edges++; int u=w[i][0]-'a', v=w[i].back()-'a';
        deg[u]++; deg[v]--; adj[u].push_back(v); adj[v].push_back(u);
    }
    if(edges==0) return true;
    int plus=0, minus=0, st=-1;
    for(int v=0;v<26;v++){
        if(deg[v]==1){ plus++; st=v; }
        else if(deg[v]==-1) minus++;
        else if(deg[v]!=0) return false;
    }
    if(plus==1 && minus==1){ if(st!=start) return false; }
    // 本轮全量对拍抓到：欧拉回路（所有点 deg=0）时若不检查 start，会把「下一条边
    // 根本不在 start 上」的情形误判为可行（case: 2 词 cc/cb → 误输出 ***）。
    else if(plus==0 && minus==0){ if(adj[start].empty()) return false; }
    else return false;
    // 弱连通（忽略孤立点）
    int s0=-1; for(int v=0;v<26;v++) if(!adj[v].empty()){ s0=v; break; }
    vector<int> vis(26,0); queue<int> q; q.push(s0); vis[s0]=1;
    while(!q.empty()){ int u=q.front(); q.pop(); for(int v:adj[u]) if(!vis[v]){ vis[v]=1; q.push(v); } }
    for(int v=0;v<26;v++) if(!adj[v].empty() && !vis[v]) return false;
    return true;
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    if(!(cin>>n)) return 0;
    w.resize(n); for(int i=0;i<n;i++) cin>>w[i];
    sort(w.begin(),w.end());
    used.assign(n,0);
    string chain; int cur=-1;
    for(int step=0;step<n;step++){
        bool picked=false;
        for(int i=0;i<n;i++) if(!used[i]){
            if(cur>=0 && w[i][0]-'a'!=cur) continue;
            used[i]=1;
            int nxt=w[i].back()-'a';
            if(feasible(nxt)){
                if(!chain.empty()) chain+=".";
                chain+=w[i]; cur=nxt; picked=true; break;
            }
            used[i]=0;
        }
        if(!picked){ cout<<"***\n"; return 0; }
    }
    cout<<chain<<"\n"; return 0;
}
