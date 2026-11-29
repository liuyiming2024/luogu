// P1080 国王游戏 · std（按 a*b 升序贪心 + 手写高精度乘/除/比较）：
// 经典交换论证：相邻两大臣 i,j 的最优次序由 a_i*b_i ≤ a_j*b_j 决定。
#include <bits/stdc++.h>
using namespace std;
struct Big{
    vector<int> d;                 // 低位在前，十进制
    Big(long long v=0){ if(v==0)d={0}; while(v){ d.push_back((int)(v%10)); v/=10; } }
};
Big mul(const Big&x,int m){
    Big r; r.d.assign(x.d.size()+6,0); long long carry=0;
    for(size_t i=0;i<r.d.size();i++){
        long long v=carry+(i<x.d.size()?x.d[i]:0LL)*m;
        r.d[i]=(int)(v%10); carry=v/10;
    }
    while(r.d.size()>1 && r.d.back()==0) r.d.pop_back();
    return r;
}
Big divi(const Big&x,int m){      // 返回 x / m 的商
    Big q; q.d.assign(x.d.size(),0); long long rem=0;
    for(int i=(int)x.d.size()-1;i>=0;i--){
        long long cur=rem*10+x.d[i];
        q.d[i]=(int)(cur/m); rem=cur%m;
    }
    while(q.d.size()>1 && q.d.back()==0) q.d.pop_back();
    return q;
}
bool lessBig(const Big&a,const Big&b){
    if(a.d.size()!=b.d.size()) return a.d.size()<b.d.size();
    for(int i=(int)a.d.size()-1;i>=0;i--) if(a.d[i]!=b.d[i]) return a.d[i]<b.d[i];
    return false;
}
void printBig(const Big&x){ for(int i=(int)x.d.size()-1;i>=0;i--) cout<<x.d[i]; cout<<"\n"; }
int main(){
    int n; if(!(cin>>n)) return 0;
    long long a0,b0; cin>>a0>>b0;
    vector<pair<long long,long long>> v(n);   // (a,b)
    for(int i=0;i<n;i++) cin>>v[i].first>>v[i].second;
    sort(v.begin(),v.end(),[](auto&x,auto&y){ return x.first*x.second < y.first*y.second; });
    Big prod(a0), best(0);
    for(auto&p:v){
        // 题面逐字：「排在该大臣**前面**的所有人的左手上的数的乘积」除以自己右手 —— 不含自己
        Big q=divi(prod,(int)p.second);
        if(lessBig(best,q)) best=q;
        prod=mul(prod,(int)p.first);
    }
    printBig(best); return 0;
}
