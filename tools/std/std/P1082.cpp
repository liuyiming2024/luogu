// P1082 同余方程 · std（扩展欧几里得求逆元，化为最小正整数解）：
#include <bits/stdc++.h>
using namespace std;
long long exgcd(long long a,long long b,long long&x,long long&y){
    if(!b){ x=1; y=0; return a; }
    long long x1,y1; long long g=exgcd(b,a%b,x1,y1);
    x=y1; y=x1-a/b*y1; return g;
}
int main(){
    long long a,b; if(!(cin>>a>>b)) return 0;
    long long x,y; exgcd(a,b,x,y);
    long long r=x%b; if(r<=0) r+=b;
    cout<<r<<'\n'; return 0;
}
