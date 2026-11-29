// P1076 寻宝 · std（预计算每层楼梯房间有序列表 + x 对 cnt 取模定位）：
// 题面逐字：从当前房间按逆时针（编号递增）数第 x 个有楼梯的房间，当前房间有楼梯算第 1 个；
// 累加每层**第一个进入的房间**指示牌数字，上楼到达同编号房间。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int N,M; if(!(cin>>N>>M)) return 0;
    vector<vector<int>> has(N+1, vector<int>(M)), num(N+1, vector<int>(M));
    vector<vector<int>> stairs(N+1);
    for(int i=1;i<=N;i++) for(int j=0;j<M;j++){
        cin>>has[i][j]>>num[i][j];
        if(has[i][j]) stairs[i].push_back(j);
    }
    int start; cin>>start;
    const int MOD=20123;
    long long ans=0; int cur=start;
    for(int i=1;i<=N;i++){
        long long x=num[i][cur]; ans=(ans+x)%MOD;
        int cnt=(int)stairs[i].size();
        if(cnt==0){ break; }                 // 题面数据保证每层有楼梯
        int want=(int)((x-1)%cnt);          // 第 x 个 ≡ 索引 want（从 0 起）
        // 找从 cur 起（含 cur）编号递增方向的第 want+1 个楼梯房间
        auto &v=stairs[i];
        int pos=(int)(lower_bound(v.begin(),v.end(),cur)-v.begin());
        int idx=(pos+want)%cnt;
        cur=v[idx];
    }
    cout<<ans%MOD<<'\n'; return 0;
}
