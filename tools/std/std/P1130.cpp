// P1130 红牌 · std（逐阶段 DP）：f[j][g] = 完成第 j 步时落在组 g 的最少天数。
// 题面逐字：只能从组 I 换到 I+1（M→1），或不换。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int N,M; if(!(cin>>N>>M)) return 0;
    vector<vector<long long>> cost(M, vector<long long>(N));
    for(int i=0;i<M;i++) for(int j=0;j<N;j++) cin>>cost[i][j];
    const long long INF=4e18;
    vector<long long> f(M); for(int g=0;g<M;g++) f[g]=cost[g][0];
    for(int j=1;j<N;j++){
        vector<long long> nf(M,INF);
        for(int g=0;g<M;g++){
            int prev=(g-1+M)%M;
            nf[g]=cost[g][j]+min(f[g], f[prev]);
        }
        f=nf;
    }
    cout<<*min_element(f.begin(),f.end())<<"\n"; return 0;
}
