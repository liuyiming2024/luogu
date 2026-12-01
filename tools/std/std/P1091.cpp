// P1091 合唱队形 · std（正向 LIS + 反向 LDS）：
// 以 i 为峰顶，最多保留 up[i]+down[i]-1 人，答案 n - max(...)。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<int> t(n), up(n,1), down(n,1);
    for(int i=0;i<n;i++) cin>>t[i];
    for(int i=0;i<n;i++) for(int j=0;j<i;j++) if(t[j]<t[i]) up[i]=max(up[i],up[j]+1);
    for(int i=n-1;i>=0;i--) for(int j=n-1;j>i;j--) if(t[j]<t[i]) down[i]=max(down[i],down[j]+1);
    int keep=0;
    for(int i=0;i<n;i++) keep=max(keep, up[i]+down[i]-1);
    cout<<n-keep<<'\n'; return 0;
}
