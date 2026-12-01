// P1110 报表统计 · std（链表 + 两个 multiset 增量维护）：
// INSERT i k 挂在「原数列第 i 个元素及其已插入串」的末尾；
// gaps 维护当前序列相邻差绝对值，sv/sg 维护所有值的排序相邻差。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n,m; if(!(cin>>n>>m)) return 0;
    vector<long long> val(1,0), a(n+1);
    vector<int> nxt(1,0), tail(n+1);
    for(int i=1;i<=n;i++){
        cin>>a[i]; val.push_back(a[i]);
        nxt.push_back(i<n?i+1:0); tail[i]=i;
    }
    int tot=n;
    multiset<long long> gaps, sv, sg;
    auto llabs2=[](long long x){ return x<0?-x:x; };
    for(int i=1;i<n;i++) gaps.insert(llabs2(val[i]-val[i+1]));
    auto add_sorted=[&](long long x){
        auto it=sv.lower_bound(x);
        bool hasPred=(it!=sv.begin()), hasSucc=(it!=sv.end());
        long long pred=hasPred?*prev(it):0, succ=hasSucc?*it:0;
        if(hasPred&&hasSucc){ auto g=sg.find(succ-pred); if(g!=sg.end()) sg.erase(g); }
        if(hasPred) sg.insert(x-pred);
        if(hasSucc) sg.insert(succ-x);
        sv.insert(x);
    };
    for(int i=1;i<=n;i++) add_sorted(a[i]);
    string op;
    for(int q=0;q<m;q++){
        cin>>op;
        if(op=="INSERT"){
            int i; long long k; cin>>i>>k;
            int u=tail[i], v=nxt[u];
            if(v){ auto g=gaps.find(llabs2(val[u]-val[v])); if(g!=gaps.end()) gaps.erase(g); }
            gaps.insert(llabs2(val[u]-k));
            if(v) gaps.insert(llabs2(k-val[v]));
            val.push_back(k); nxt.push_back(v); ++tot;
            nxt[u]=tot; tail[i]=tot;
            add_sorted(k);
        } else if(op=="MIN_GAP") cout<<*gaps.begin()<<"\n";
        else cout<<*sg.begin()<<"\n";
    }
    return 0;
}
