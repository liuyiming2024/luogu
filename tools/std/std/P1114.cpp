// P1114 非常男女 · std（前缀和 + 哈希最早出现位置）：
// 0 记 −1、1 记 +1，男女人数相等的区间 ⇔ 两端前缀和相等，取最大跨度。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    unordered_map<int,int> first;
    first[0]=0;
    int s=0, ans=0;
    for(int i=1;i<=n;i++){
        int x; cin>>x; s += x?1:-1;
        auto it=first.find(s);
        if(it==first.end()) first[s]=i;
        else ans=max(ans, i-it->second);
    }
    cout<<ans<<'\n'; return 0;
}
