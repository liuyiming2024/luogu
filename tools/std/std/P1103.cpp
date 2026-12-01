// P1103 书本整理 · std（按高度排序后 DP 选 n−k 本）：
// f[i][j] = 前 i 本中选 j 本、且第 i 本必选时的最小不整齐度（相邻宽度差绝对值和）。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n,k; if(!(cin>>n>>k)) return 0;
    vector<pair<int,int>> b(n);         // (高度, 宽度)
    for(int i=0;i<n;i++) cin>>b[i].first>>b[i].second;
    sort(b.begin(),b.end());
    vector<int> w(n); for(int i=0;i<n;i++) w[i]=b[i].second;
    int keep=n-k;
    if(keep==1){ cout<<0<<'\n'; return 0; }
    const int INF=1e9;
    vector<vector<int>> f(n, vector<int>(keep+1,INF));
    for(int i=0;i<n;i++) f[i][1]=0;
    for(int i=1;i<n;i++) for(int j=2;j<=keep;j++)
        for(int p=0;p<i;p++) if(f[p][j-1]<INF)
            f[i][j]=min(f[i][j], f[p][j-1]+abs(w[i]-w[p]));
    int ans=INF;
    for(int i=keep-1;i<n;i++) ans=min(ans,f[i][keep]);
    cout<<ans<<'\n'; return 0;
}
