// P1107 雷涛的小猫 · std（按高度递填 + 全局最优 g[h] 优化）：
// f[h][i] = 到达第 i 棵树高度 h 时最多吃到的柿子数；
// 转移：从同树 h+1 下落，或从任意树 h+Delta 跳树而来（用 g[h+Delta]=max_i f[h+Delta][i]）。
// 起点为任意树顶 H。题面逐字：同一高度可有多个柿子，逐个累加。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int N,H,D; if(!(cin>>N>>H>>D)) return 0;
    vector<vector<int>> cnt(N, vector<int>(H+2,0));
    for(int i=0;i<N;i++){
        int ni; cin>>ni;
        for(int q=0;q<ni;q++){ int h; cin>>h; if(h>=1&&h<=H) cnt[i][h]++; }
    }
    vector<vector<int>> f(N, vector<int>(H+2,0));
    vector<int> g(H+D+2,0);
    int ans=0;
    for(int h=H;h>=1;h--){
        int best=0;
        for(int i=0;i<N;i++){
            int fromDown=f[i][h+1];
            int fromJump=(h+D<=H)?g[h+D]:0;
            f[i][h]=cnt[i][h]+max(fromDown,fromJump);
            best=max(best,f[i][h]);
        }
        g[h]=best; ans=max(ans,best);
    }
    cout<<ans<<'\n'; return 0;
}
