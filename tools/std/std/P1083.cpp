// P1083 借教室 · std（差分前缀 + 二分「前 k 份订单是否可行」）：
// 订单按先到先得，第一个不可行的订单编号即答案；可行性对 k 单调。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n,m; if(!(cin>>n>>m)) return 0;
    vector<long long> r(n+1); for(int i=1;i<=n;i++) cin>>r[i];
    vector<long long> d(m+1), s(m+1), t(m+1);
    for(int j=1;j<=m;j++) cin>>d[j]>>s[j]>>t[j];
    auto ok=[&](int k)->bool{
        vector<long long> diff(n+3,0);
        for(int j=1;j<=k;j++){ diff[s[j]]+=d[j]; diff[t[j]+1]-=d[j]; }
        long long cur=0;
        for(int i=1;i<=n;i++){ cur+=diff[i]; if(cur>r[i]) return false; }
        return true;
    };
    if(ok(m)){ cout<<0<<'\n'; return 0; }
    int lo=1,hi=m;
    while(lo<hi){ int mid=(lo+hi)/2; if(ok(mid)) lo=mid+1; else hi=mid; }
    cout<<-1<<"\n"<<lo<<"\n"; return 0;
}
