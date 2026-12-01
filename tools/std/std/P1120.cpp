// P1120 [CERC1995] 小木棍 · std（降序排序 + DFS 拼棒 + 剪枝）：
// 枚举原长 L（整除总和且 ≥ 最长段），把小段逐个拼成 sum/L 根棒；
// 剪枝：同长度失败一次即跳过、拼棒首段必须放最长、剩余恰好填满立即成功。
#include <bits/stdc++.h>
using namespace std;
int n, L, groups, a[70];
bool vis[70];
bool dfs(int done, int cur, int pos){
    if(done==groups) return true;
    if(cur==L) return dfs(done+1,0,0);
    int last=-1;
    for(int i=pos;i<n;i++){
        if(vis[i] || a[i]==last || cur+a[i]>L) continue;
        vis[i]=true;
        if(dfs(done, cur+a[i], i+1)) return true;
        vis[i]=false; last=a[i];
        if(cur==0 || cur+a[i]==L) return false;
    }
    return false;
}
int main(){
    if(!(cin>>n)) return 0;
    int sum=0, mx=0;
    for(int i=0;i<n;i++){ cin>>a[i]; sum+=a[i]; mx=max(mx,a[i]); }
    sort(a,a+n,greater<int>());
    for(L=mx; L<=sum; L++) if(sum%L==0){
        groups=sum/L; memset(vis,0,sizeof(vis));
        if(dfs(0,0,0)){ cout<<L<<'\n'; return 0; }
    }
    cout<<sum<<'\n'; return 0;
}
