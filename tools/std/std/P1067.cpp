// P1067 多项式输出 · std（按次数从高到低逐项拼串）：
// 首项符号（负才输出 -）、非首项显式 +/-；|a|==1 且次数>0 省略数字；次数 0 只输出系数。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<int> a(n+1);
    for(int i=0;i<=n;i++) cin>>a[i];      // a[i] 是 x^(n-i) 的系数
    string out; bool first=true;
    for(int i=0;i<=n;i++){
        int c=a[i], deg=n-i;
        if(c==0) continue;
        if(first){
            if(c<0) out+='-';
        } else out += (c>0?'+':'-');
        int ab=abs(c);
        if(!(ab==1 && deg>0)) out+=to_string(ab);
        if(deg>1) out+="x^"+to_string(deg);
        else if(deg==1) out+='x';
        first=false;
    }
    if(first) out="0";
    cout<<out<<'\n'; return 0;
}
