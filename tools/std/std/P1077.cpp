// P1077 摆花 · std（一维 DP，每种花可放 0..a_i 盆，总数恰好 m，对 1e6+7 取模）：
// 用新数组 ndp 逐种花转移，避免同一轮内重复计数。
#include <bits/stdc++.h>
using namespace std;
const int MOD=1000007;
int main(){
    int n,m; if(!(cin>>n>>m)) return 0;
    vector<int> a(n+1); for(int i=1;i<=n;i++) cin>>a[i];
    vector<int> dp(m+1,0), ndp(m+1,0); dp[0]=1;
    for(int i=1;i<=n;i++){
        fill(ndp.begin(),ndp.end(),0);
        for(int j=0;j<=m;j++) if(dp[j])
            for(int k=0;k<=a[i] && j+k<=m;k++)
                ndp[j+k]=(ndp[j+k]+dp[j])%MOD;
        dp.swap(ndp);
    }
    cout<<dp[m]<<'\n'; return 0;
}
