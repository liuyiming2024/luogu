// P1128 [HNOI2001] 求正整数 · std（DFS 分解约数个数 + 指数降序配小质数 + 手写高精度）：
// 若 m = ∏ p_i^{e_i}，约数个数 = ∏(e_i+1) = n；为使 m 最小，指数非增地配给 2,3,5,…
// 手写十进制大整数（沙盒无 boost 头文件），只做乘小整数与比较。
#include <bits/stdc++.h>
using namespace std;
struct Big {
    vector<int> d;                     // 低位在前，空 = 0
    Big(long long v=0){ while(v){ d.push_back((int)(v%10)); v/=10; } }
    bool empty() const { return d.empty(); }
    void mul(int m){
        long long carry=0;
        for(size_t i=0;i<d.size();i++){ long long x=(long long)d[i]*m+carry; d[i]=(int)(x%10); carry=x/10; }
        while(carry){ d.push_back((int)(carry%10)); carry/=10; }
    }
    bool less(const Big& o) const {
        if(d.size()!=o.d.size()) return d.size()<o.d.size();
        for(int i=(int)d.size()-1;i>=0;i--) if(d[i]!=o.d[i]) return d[i]<o.d[i];
        return false;
    }
    string str() const {
        if(d.empty()) return "0";
        string s; for(int i=(int)d.size()-1;i>=0;i--) s+=(char)('0'+d[i]); return s;
    }
};
int n;
vector<int> primes;
Big best;
bool have=false;
void dfs(int rest, int maxExp, int pi, Big cur){
    if(rest==1){ if(!have || cur.less(best)){ best=cur; have=true; } return; }
    if(pi>=(int)primes.size()) return;
    for(int d=2; d<=rest; d++) if(rest%d==0){
        int e=d-1;
        if(e>maxExp) continue;
        Big v=cur;
        for(int k=0;k<e;k++) v.mul(primes[pi]);
        if(have && !v.less(best)) continue;
        dfs(rest/d, e, pi+1, v);
    }
}
int main(){
    if(!(cin>>n)) return 0;
    for(int x=2; (int)primes.size()<20; x++){
        bool ok=true; for(int q=2;q*q<=x;q++) if(x%q==0){ ok=false; break; }
        if(ok) primes.push_back(x);
    }
    Big one(1);
    dfs(n, n, 0, one);
    cout<<best.str()<<"\n"; return 0;
}
