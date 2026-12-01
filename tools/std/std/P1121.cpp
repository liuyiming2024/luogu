// P1121 环状最大两段子段和 · std（O(n)）：
// 环上两段要么不跨 a_n→a_1（链上最大两段），要么有一段跨边界；
// 后者等价于「补集是链内部 a[2..n-1] 的两段」，故 = 总和 − 内部最小两段和。
// 链上最大/最小两段用「前缀最优单段 + 后缀最优单段」在分割点处组合。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; if(!(cin>>n)) return 0;
    vector<long long> a(n+1); long long total=0;
    for(int i=1;i<=n;i++){ cin>>a[i]; total+=a[i]; }
    const long long INF=4e18;
    auto two=[&](bool mx){                 // 链上「最大/最小两段」：返回 (值, 是否存在合法两段)
        vector<long long> pre(n+2, mx?-INF:INF), suf(n+3, mx?-INF:INF);
        vector<long long> f(n+2), g(n+3);
        // 前缀：f[i] = 以 i 结尾的最优单段，pre[i] = [1..i] 内最优单段
        for(int i=1;i<=n;i++){
            f[i] = mx ? max(a[i], f[i-1]+a[i]) : min(a[i], f[i-1]+a[i]);
            pre[i] = mx ? max(pre[i-1],f[i]) : min(pre[i-1],f[i]);
        }
        // 后缀：g[i] = 以 i 开始的最优单段，suf[i] = [i..n] 内最优单段
        g[n+1] = mx ? -INF : INF; suf[n+1] = mx ? -INF : INF;
        for(int i=n;i>=1;i--){
            g[i] = mx ? max(a[i], g[i+1]+a[i]) : min(a[i], g[i+1]+a[i]);
            suf[i] = mx ? max(suf[i+1],g[i]) : min(suf[i+1],g[i]);
        }
        pair<long long,bool> best = {mx?-INF:INF, false};
        for(int i=1;i<n;i++){
            long long v = pre[i] + suf[i+1];
            if(mx ? v>best.first : v<best.first){ best={v,true}; }
        }
        return best;
    };
    auto pmax = two(true), pmin = two(false);
    long long ans = pmax.first;
    // 跨边界情形：内部区间 [2, n-1] 至少要有 2 个元素才能取到两段
    if(n>=4){
        int m=n-2;
        vector<long long> b(m+1);
        for(int i=2;i<=n-1;i++) b[i-1]=a[i];
        long long innerTotal=0; for(int i=1;i<=m;i++) innerTotal+=b[i];
        // 内部最小两段
        vector<long long> f(m+2), pre(m+2,INF), g(m+3), suf(m+3,INF);
        for(int i=1;i<=m;i++){ f[i]=min(b[i],f[i-1]+b[i]); pre[i]=min(pre[i-1],f[i]); }
        g[m+1]=INF; suf[m+1]=INF;
        for(int i=m;i>=1;i--){ g[i]=min(b[i],g[i+1]+b[i]); suf[i]=min(suf[i+1],g[i]); }
        for(int i=1;i<m;i++) ans=max(ans, total-(pre[i]+suf[i+1]));
    }
    cout<<max(ans,pmax.first)<<'\n'; return 0;
}
