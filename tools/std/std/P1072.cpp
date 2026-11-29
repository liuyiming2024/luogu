// P1072 Hankson 的趣味题 · std（枚举 b1 的约数 x + gcd/lcm 校验）：
// lcm(x,b0)=b1 ⟹ x 必为 b1 的约数；试除 √b1 收集约数对，逐个检查 gcd(x,a0)=a1。
#include <bits/stdc++.h>
using namespace std;
long long gcdll(long long a,long long b){ return b?gcdll(b,a%b):a; }
int main(){
    int n; if(!(cin>>n)) return 0;
    while(n--){
        long long a0,a1,b0,b1; cin>>a0>>a1>>b0>>b1;
        vector<long long> divs;
        for(long long d=1;d*d<=b1;d++) if(b1%d==0){
            divs.push_back(d); if(d*d!=b1) divs.push_back(b1/d);
        }
        int cnt=0;
        for(long long x:divs){
            if(gcdll(x,a0)!=a1) continue;
            long long g=gcdll(x,b0);
            if(x/g*b0==b1) cnt++;
        }
        cout<<cnt<<"\n";
    }
    return 0;
}
