// P1102 A-B 数对 · std（值计数 + 枚举 B）：对每个 B，A=B+C 的个数相乘累加。
// 题面逐字：不同位置的数字一样的数对算不同的数对。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int N; long long C; if(!(cin>>N>>C)) return 0;
    map<long long,long long> cnt;
    for(int i=0;i<N;i++){ long long x; cin>>x; cnt[x]++; }
    long long ans=0;
    for(auto&p:cnt){ auto it=cnt.find(p.first+C); if(it!=cnt.end()) ans+=p.second*it->second; }
    cout<<ans<<'\n'; return 0;
}
