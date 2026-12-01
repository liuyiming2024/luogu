// P1094 纪念品分组 · std（排序 + 双指针贪心）：最贵的尽量与最便宜的配一组。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int w,n; if(!(cin>>w>>n)) return 0;
    vector<int> p(n); for(int i=0;i<n;i++) cin>>p[i];
    sort(p.begin(),p.end());
    int i=0,j=n-1,ans=0;
    while(i<=j){
        if(p[i]+p[j]<=w) i++;
        j--; ans++;
    }
    cout<<ans<<'\n'; return 0;
}
