// P1065 作业调度方案 · std（按给定安排顺序模拟 + 机器时间轴逐格找空位）：
// 题面逐字：同工件工序必须先后、同机器同一时刻至多一个工件、后面操作不能改动前面已安排。
// 每个操作在其工件上一工序结束之后、机器轴上找**最早**能容纳该时长的连续空档插入。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int m,n; if(!(cin>>m>>n)) return 0;
    vector<int> order(m*n);
    for(int i=0;i<m*n;i++) cin>>order[i];
    vector<vector<int>> mc(n+1, vector<int>(m+1)), tm(n+1, vector<int>(m+1));
    for(int i=1;i<=n;i++) for(int k=1;k<=m;k++) cin>>mc[i][k];
    for(int i=1;i<=n;i++) for(int k=1;k<=m;k++) cin>>tm[i][k];
    const int MAXT = m*n*20 + 25;
    vector<vector<char>> busy(m+1, vector<char>(MAXT+25,0));
    vector<int> done(n+1,0), stage(n+1,0);   // done=该工件上一工序结束时刻；stage=已安排工序数
    int ans=0;
    for(int q=0;q<m*n;q++){
        int j=order[q]; int k=++stage[j];
        int mach=mc[j][k], dur=tm[j][k], st=done[j];
        while(true){
            bool free=true;
            for(int t=st;t<st+dur;t++) if(busy[mach][t]){ free=false; break; }
            if(free) break;
            st++;
        }
        for(int t=st;t<st+dur;t++) busy[mach][t]=1;
        done[j]=st+dur; ans=max(ans,done[j]);
    }
    cout<<ans<<'\n'; return 0;
}
