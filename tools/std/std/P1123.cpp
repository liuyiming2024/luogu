// P1123 取数游戏 · std（逐行状态压缩 DP）：
// 题面逐字：任意两选中格在 8 邻域内即非法 → 同行内列差 ≥2，相邻行间列差 ≥2。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int T; if(!(cin>>T)) return 0;
    while(T--){
        int N,M; cin>>N>>M;
        vector<vector<int>> a(N, vector<int>(M));
        for(int i=0;i<N;i++) for(int j=0;j<M;j++) cin>>a[i][j];
        vector<int> masks;
        for(int m=0;m<(1<<M);m++) if((m&(m<<1))==0) masks.push_back(m);
        vector<int> val;
        for(int m:masks){ int s=0; for(int j=0;j<M;j++) if(m>>j&1) s+=0; val.push_back(s); }
        vector<vector<long long>> dp(N, vector<long long>(masks.size(),-1));
        for(size_t mi=0;mi<masks.size();mi++){
            int m=masks[mi]; long long s=0;
            for(int j=0;j<M;j++) if(m>>j&1) s+=a[0][j];
            dp[0][mi]=s;
        }
        for(int i=1;i<N;i++) for(size_t mi=0;mi<masks.size();mi++){
            int m=masks[mi]; long long s=0;
            for(int j=0;j<M;j++) if(m>>j&1) s+=a[i][j];
            for(size_t pj=0;pj<masks.size();pj++){
                int pm=masks[pj];
                if(((pm|(pm<<1)|(pm>>1))&m)!=0) continue;   // 8 邻域冲突
                if(dp[i-1][pj]<0) continue;
                dp[i][mi]=max(dp[i][mi], dp[i-1][pj]+s);
            }
        }
        cout<<*max_element(dp[N-1].begin(),dp[N-1].end())<<"\n";
    }
    return 0;
}
