// P1097 统计数字 · std（std::map 有序计数）：键有序即输出有序。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; if(!(cin>>n)) return 0;
    map<long long,int> cnt;
    for(int i=0;i<n;i++){ long long x; cin>>x; cnt[x]++; }
    for(auto&p:cnt) cout<<p.first<<" "<<p.second<<"\n";
    return 0;
}
