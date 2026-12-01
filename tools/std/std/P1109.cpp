// P1109 学生分组 · std（闭式公式）：总人数必须落在 [nL, nR]；
// 最少移动次数 = max(各组超出 R 的总量, 各组不足 L 的总量)。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<long long> a(n); long long total=0;
    for(int i=0;i<n;i++){ cin>>a[i]; total+=a[i]; }
    long long L,R; cin>>L>>R;
    if(total < n*L || total > n*R){ cout<<-1<<'\n'; return 0; }
    long long over=0, lack=0;
    for(long long x:a){ over+=max(0LL,x-R); lack+=max(0LL,L-x); }
    cout<<max(over,lack)<<'\n'; return 0;
}
