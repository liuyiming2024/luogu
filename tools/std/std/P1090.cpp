// P1090 合并果子 · std（最小堆 Huffman）：每次取最小两堆合并，累加和。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    priority_queue<long long,vector<long long>,greater<long long>> q;
    for(int i=0;i<n;i++){ long long x; cin>>x; q.push(x); }
    long long ans=0;
    while(q.size()>1){
        long long a=q.top(); q.pop(); long long b=q.top(); q.pop();
        ans += a+b; q.push(a+b);
    }
    cout<<ans<<'\n'; return 0;
}
