// P1068 分数线划定 · std（一次排序 + 取第 floor(1.5m) 名分数）：
// 题面逐字：分数线 = 排名第 m×150% 向下取整名的分数，不低于该分数者全部进入。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n,m; if(!(cin>>n>>m)) return 0;
    vector<pair<int,int>> v(n);   // (分数, 报名号)
    for(int i=0;i<n;i++){ int k,s; cin>>k>>s; v[i]={s,k}; }
    sort(v.begin(),v.end(),[](auto&a,auto&b){
        return a.first!=b.first ? a.first>b.first : a.second<b.second;
    });
    int pos=m*3/2;                 // floor(1.5m)
    int line=v[pos-1].first, cnt=0;
    for(auto&p:v) if(p.first>=line) cnt++;
    cout<<line<<" "<<cnt<<"\n";
    for(auto&p:v) if(p.first>=line) cout<<p.second<<" "<<p.first<<"\n";
    return 0;
}
