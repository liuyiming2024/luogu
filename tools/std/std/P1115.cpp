// P1115 最大子段和 · std（Kadane O(n)）：
// f = 以当前位置结尾的最大子段和，ans = 全局最大；允许全负（初值取首个元素而非 0）。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; if(!(cin>>n)) return 0;
    long long x, f, ans; cin>>x; f=ans=x;
    for(int i=1;i<n;i++){ cin>>x; f=max(f+x, x); ans=max(ans,f); }
    cout<<ans<<'\n'; return 0;
}
