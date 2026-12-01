// P1105 平台 · std（按高度降序、编号升序排好，每个边缘取第一个满足开区间条件的平台）：
// 题面逐字：平台范围是开区间 (L,R)；落点高度必须更低；同高度可落时取编号靠前的。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int N; if(!(cin>>N)) return 0;
    vector<tuple<int,int,int,int>> p(N);   // (H, L, R, 编号)
    for(int i=0;i<N;i++){
        int h,l,r; cin>>h>>l>>r; p[i]={h,l,r,i+1};
    }
    vector<int> ord(N); iota(ord.begin(),ord.end(),0);
    sort(ord.begin(),ord.end(),[&](int a,int b){
        if(get<0>(p[a])!=get<0>(p[b])) return get<0>(p[a])>get<0>(p[b]);
        return get<3>(p[a])<get<3>(p[b]);
    });
    for(int i=0;i<N;i++){
        int hi=get<0>(p[i]);
        int ans[2]={0,0};
        int xs[2]={get<1>(p[i]), get<2>(p[i])};
        for(int e=0;e<2;e++){
            int x=xs[e];
            for(int id:ord){
                int hj=get<0>(p[id]), lj=get<1>(p[id]), rj=get<2>(p[id]);
                if(id==i) continue;
                if(hj<hi && lj<x && x<rj){ ans[e]=get<3>(p[id]); break; }
            }
        }
        cout<<ans[0]<<" "<<ans[1]<<"\n";
    }
    return 0;
}
