// P1134 [USACO3.2] 阶乘问题 · std（去掉全部因子 2/5 后维护末位，再乘回多余的 2）：
// 题面逐字：求 N! 最右边的非零位；N≤5×10^7。
#include <bits/stdc++.h>
using namespace std;
int main(){
    long long N; if(!(cin>>N)) return 0;
    long long c2=0, c5=0;
    int last=1;
    for(long long i=1;i<=N;i++){
        long long x=i;
        while((x&1)==0){ c2++; x>>=1; }
        while(x%5==0){ c5++; x/=5; }
        last = (int)((long long)last*(x%10)%10);
    }
    for(long long k=0;k<c2-c5;k++) last=last*2%10;
    cout<<last<<"\n"; return 0;
}
