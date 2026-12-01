// P1108 低价购买 · std（最长严格下降子序列 DP + 方案数去重）：
// f[i]=以 i 结尾的最长长度；cnt[i]=达到 f[i] 的方案数，按「价格队列」去重：
// 枚举前驱 j 时对相同 a[j] 只累计一次；汇总答案时对相同 a[i] 也只累计一次。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int N; if(!(cin>>N)) return 0;
    vector<long long> a(N+1), f(N+1,1), cnt(N+1,1);
    for(int i=1;i<=N;i++) cin>>a[i];
    long long L=1;
    for(int i=1;i<=N;i++){
        long long last=-1;                 // 已累计过的前驱价格（去重）
        for(int j=i-1;j>=1;j--){
            if(a[j]<=a[i]) continue;
            if(f[j]+1>f[i]){ f[i]=f[j]+1; cnt[i]=0; last=-1; }
            if(f[j]+1==f[i] && a[j]!=last){ cnt[i]+=cnt[j]; last=a[j]; }
        }
        L=max(L,f[i]);
    }
    long long ways=0, last=-1;
    for(int i=N;i>=1;i--) if(f[i]==L && a[i]!=last){ ways+=cnt[i]; last=a[i]; }
    cout<<L<<" "<<ways<<"\n"; return 0;
}
