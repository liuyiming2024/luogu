// P1112 波浪数 · std（按进制生成所有 [L,R] 内的波浪数，再统计重数）：
// B 进制波浪表示 = 两个不同数字 a,b 交替构成的串 ababab…（首位 a≥1），
// 题面逐字「只有一位的数也算作波浪数」单独处理；重数 = 在 [l,r] 中满足的进制个数。
#include <bits/stdc++.h>
using namespace std;
int main(){
    long long l,r,L,R,k; if(!(cin>>l>>r>>L>>R>>k)) return 0;
    set<pair<long long,int>> seen;
    auto mark=[&](long long v,int B){ if(L<=v && v<=R) seen.insert({v,B}); };
    for(int B=(int)l;B<=(int)r;B++){
        for(int v=1;v<B && v<=R;v++) mark(v,B);       // 一位数
        for(int a=1;a<B;a++) for(int b=0;b<B;b++) if(a!=b){
            long long v=a;
            for(int len=2;;len++){
                int dig=(len%2==0)?b:a;
                v=v*B+dig;
                if(v>R) break;
                mark(v,B);
            }
        }
    }
    map<long long,int> cnt;
    for(auto&pr:seen) cnt[pr.first]++;
    for(auto&p:cnt) if(p.second>=k) cout<<p.first<<"\n";
    return 0;
}
