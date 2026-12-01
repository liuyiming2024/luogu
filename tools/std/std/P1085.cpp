// P1085 不高兴的津津 · std（一次扫描维护最大不高兴程度，平局取最早）：
// 题面逐字：一天上课超过 8 小时会不高兴；输出最不高兴的是周几，平局取时间最靠前。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int best=8, day=0;
    for(int i=1;i<=7;i++){
        int a,b; if(!(cin>>a>>b)) return 0;
        int s=a+b;
        if(s>best){ best=s; day=i; }     // 严格大于才更新 → 平局保留较早
    }
    cout<<day<<'\n'; return 0;
}
