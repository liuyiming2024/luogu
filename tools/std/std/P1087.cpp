// P1087 FBI 树 · std（递归构造 + 后序输出）：全 0→B、全 1→I、混合→F。
#include <bits/stdc++.h>
using namespace std;
string s, out;
char cls(int l,int r){
    bool has0=false,has1=false;
    for(int i=l;i<=r;i++) (s[i]=='0'?has0:has1)=true;
    if(has0&&has1) return 'F';
    return has0?'B':'I';
}
void build(int l,int r){
    if(l==r){ out+=s[l]=='0'?"B":"I"; return; }
    int mid=(l+r)/2;
    build(l,mid); build(mid+1,r); out+=cls(l,r);
}
int main(){
    int n; if(!(cin>>n)) return 0; cin>>s;
    build(0,(1<<n)-1); cout<<out<<'\n'; return 0;
}
