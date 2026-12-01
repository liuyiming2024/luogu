// P1132 数字生成游戏 · std（一次 BFS 求初始数到所有可达数字的最短路）：
// 规则逐字：①换任意两位 ②删任意一位 ③相邻两位间插入 x 满足 s_i<x<s_{i+1}，长度不超初始串长。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    string s; int m; if(!(cin>>s)) return 0; cin>>m;
    int LIM=(int)s.size();
    unordered_map<string,int> dist; dist[s]=0;
    queue<string> q; q.push(s);
    while(!q.empty()){
        string u=q.front(); q.pop(); int du=dist[u]; int len=(int)u.size();
        vector<string> nxt;
        // ① 交换两位
        for(int i=0;i<len;i++) for(int j=i+1;j<len;j++){
            string v=u; swap(v[i],v[j]); if(v!=u) nxt.push_back(v);
        }
        // ② 删除一位
        if(len>=2) for(int i=0;i<len;i++){ string v=u.substr(0,i)+u.substr(i+1); nxt.push_back(v); }
        // ③ 插入
        if(len<LIM) for(int i=0;i+1<len;i++){
            char lo=u[i], hi=u[i+1];
            for(char x='1';x<='9';x++) if(lo<x && x<hi){
                string v=u.substr(0,i+1)+x+u.substr(i+1); nxt.push_back(v);
            }
        }
        for(string &v:nxt) if(!dist.count(v)){ dist[v]=du+1; q.push(v); }
    }
    while(m--){ string t; cin>>t; auto it=dist.find(t); cout<<(it==dist.end()?-1:it->second)<<"\n"; }
    return 0;
}
