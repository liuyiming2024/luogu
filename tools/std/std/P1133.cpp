// P1133 教主的花园 · std（枚举前两棵高度 + 线性 DP + 环闭合校验）：
// 题面逐字：任一位置要比相邻两棵都高或都低；n 为偶数 → 峰谷交替。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; if(!(cin>>n)) return 0;
    vector<array<long long,3>> v(n+1);
    for(int i=1;i<=n;i++) cin>>v[i][0]>>v[i][1]>>v[i][2];
    const long long NEG=-4e18;
    long long ans=NEG;
    for(int h0=0;h0<3;h0++) for(int h1=0;h1<3;h1++){
        if(h0==h1) continue;
        // dp[a][b] = 位置 i−1 高度 a、位置 i 高度 b 时的最大价值
        long long dp[3][3]; for(int a=0;a<3;a++) for(int b=0;b<3;b++) dp[a][b]=NEG;
        dp[h0][h1]=v[1][h0]+v[2][h1];
        for(int i=3;i<=n;i++){
            long long nd[3][3]; for(int a=0;a<3;a++) for(int b=0;b<3;b++) nd[a][b]=NEG;
            for(int a=0;a<3;a++) for(int b=0;b<3;b++) if(dp[a][b]>NEG){
                // 位置 i−1 高度 a 必须由 (h_{i−2}=a 的前驱, b) 判定；这里用「位置 i−1 是峰/谷」
                // 由 a 与 b 的关系决定峰谷方向，再枚举 c=h_i 检查位置 i−1 合法
                for(int c=0;c<3;c++){
                    bool ok = ((b>a && b>c) || (b<a && b<c));   // 位置 i−1(高度 b) 是峰或谷
                    if(ok) nd[b][c]=max(nd[b][c], dp[a][b]+v[i][c]);
                }
            }
            for(int a=0;a<3;a++) for(int b=0;b<3;b++) dp[a][b]=nd[a][b];
        }
        for(int a=0;a<3;a++) for(int b=0;b<3;b++) if(dp[a][b]>NEG){
            // 环闭合：位置 n(高度 b) 与位置 1(高度 h0)、位置 n−1(高度 a) 相邻
            bool lastOK = ((b>a && b>h0) || (b<a && b<h0));
            // 位置 1(高度 h0) 与位置 n(b)、位置 2(h1) 相邻
            bool firstOK = ((h0>b && h0>h1) || (h0<b && h0<h1));
            if(lastOK && firstOK) ans=max(ans, dp[a][b]);
        }
    }
    cout<<ans<<"\n"; return 0;
}
