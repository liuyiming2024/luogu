// P1075 质因数分解 · std（试除找最小质因子，较大者 = n / p）：
// 题面逐字保证 n 是两个不同质数的乘积。
#include <bits/stdc++.h>
using namespace std;
int main(){
    long long n; if(!(cin>>n)) return 0;
    for(long long d=2;d*d<=n;d++) if(n%d==0){ cout<<n/d<<'\n'; return 0; }
    cout<<n<<'\n'; return 0;
}
