// P1095 守望者的逃离 · std（闪烁/休息最优序列 + DP 允许任意秒改跑步）：
// flash[t] = 前 t 秒「只闪烁或休息」能走的最远距离（魔法不足 10 就休息回 4 点）；
// dp[t] = max(dp[t-1]+17, flash[t])，即前 t 秒最优距离（跑步不消耗也不恢复魔法，
// 故「先闪烁再跑步」总不劣于「先跑步再闪烁」）。dp[t]≥S 的最早 t 即答案。
#include <bits/stdc++.h>
using namespace std;
int main(){
    long long M,S,T; if(!(cin>>M>>S>>T)) return 0;
    vector<long long> dp(T+1,0);
    long long m=M, dist=0;
    for(long long t=1;t<=T;t++){
        if(m>=10){ m-=10; dist+=60; }
        else m+=4;
        dp[t]=max(dp[t-1]+17, dist);
        if(dp[t]>=S){
            cout<<"Yes\n"<<t<<"\n"; return 0;
        }
    }
    cout<<"No\n"<<dp[T]<<"\n"; return 0;
}
