// P1070 道路游戏 · std（DP over 时间 × 起点工厂 × 行走步数）：
// f[t] = 前 t 个单位时间结束时的最大净收益；枚举「本轮机器人从时刻 a、工厂 s 出发」，
// 逐步累加经过马路上的金币（第 step 步走 (s+step-1)%n 号马路、时刻 a+step-1），
// 长度 1..min(p, m-a+1)。按 a 递增枚举保证 f[a-1] 已收敛。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n,m,p; if(!(cin>>n>>m>>p)) return 0;
    vector<vector<int>> g(n, vector<int>(m+1));
    for(int i=0;i<n;i++) for(int t=1;t<=m;t++) cin>>g[i][t];
    vector<int> cost(n); for(int i=0;i<n;i++) cin>>cost[i];
    const int NEG=-1e9;
    vector<int> f(m+1,NEG); f[0]=0;
    for(int a=1;a<=m;a++){
        if(f[a-1]==NEG) continue;
        for(int s=0;s<n;s++){
            int gain=0;
            for(int L=1;L<=p && a+L-1<=m;L++){
                gain += g[(s+L-1)%n][a+L-1];
                int &ref=f[a+L-1];
                ref=max(ref, f[a-1]-cost[s]+gain);
            }
        }
    }
    cout<<f[m]<<'\n'; return 0;
}
