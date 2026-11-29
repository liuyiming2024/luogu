// P1069 细胞分裂 · std（试除分解 m1 → 指数向量 → 对每种 S 统计所需最小秒数）：
// M = m1^m2，若 m1=Π p^e 则 M=Π p^(e·m2)；S^t=Π p^(c·t)，
// 要求 e·m2 ≤ c·t 对所有 p 成立，即 t = max ceil(e·m2 / c)；缺任一 p 则该细胞不可用。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int N; if(!(cin>>N)) return 0;
    long long m1,m2; cin>>m1>>m2;
    vector<int> S(N); for(int i=0;i<N;i++) cin>>S[i];
    vector<pair<long long,long long>> fac;   // (p, e*m2)
    long long t=m1;
    for(long long p=2;p*p<=t;p++){
        if(t%p==0){ int e=0; while(t%p==0){ t/=p; e++; } fac.push_back({p,1LL*e*m2}); }
    }
    if(t>1) fac.push_back({t,m2});
    long long best=-1;
    for(int i=0;i<N;i++){
        long long s=S[i], need=0; bool ok=true;
        for(auto&pr:fac){
            long long p=pr.first, req=pr.second; int c=0;
            while(s%p==0){ s/=p; c++; }
            if(c==0){ ok=false; break; }
            need=max(need, (req+c-1)/c);
        }
        if(!ok) continue;
        if(best<0||need<best) best=need;
    }
    cout<<best<<'\n'; return 0;
}
