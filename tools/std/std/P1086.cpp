// P1086 花生采摘 · std（按花生数降序固定顺序 + 闭式时间累加）：
// 题面逐字：路边→第一行某株 1 单位，相邻株移动 1 单位/步，采摘 1 单位，第一行→路边 1 单位。
// 故从路边到 (r,c) 恰 r 单位；从 (r,c) 回路边恰 r 单位；采摘过程不能回路边。
// 每株加入前先判定「加入后仍能回到路边」（预留当前 r），不够就停止。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int M,N,K; if(!(cin>>M>>N>>K)) return 0;
    vector<tuple<int,int,int>> pts;      // (花生数, 行, 列)，1-indexed
    for(int i=1;i<=M;i++) for(int j=1;j<=N;j++){
        int p; cin>>p; if(p>0) pts.push_back({p,i,j});
    }
    sort(pts.begin(),pts.end(),[](auto&a,auto&b){ return get<0>(a)>get<0>(b); });
    int t=0, ans=0, pr=0, pc=0;         // pr=0 表示还在路边
    for(auto&e:pts){
        int p=get<0>(e), r=get<1>(e), c=get<2>(e);
        int move = pr==0 ? r : abs(r-pr)+abs(c-pc);
        if(t + move + 1 + r > K) break;  // 采完这株后还必须能回路边
        t += move + 1; ans += p; pr=r; pc=c;
    }
    cout<<ans<<'\n'; return 0;
}
