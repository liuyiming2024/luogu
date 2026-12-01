// P1113 杂务 · std（按输入顺序递推）：准备工作编号都 < 当前编号，故 f[k]=len+max(f[pre])。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<int> len(n+1), f(n+1,0);
    int ans=0;
    for(int q=1;q<=n;q++){
        int id; cin>>id>>len[id];
        int best=0, pre;
        while(cin>>pre && pre) best=max(best,f[pre]);
        f[id]=len[id]+best; ans=max(ans,f[id]);
    }
    cout<<ans<<'\n'; return 0;
}
