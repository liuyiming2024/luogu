// P1093 奖学金 · std（一次排序取前 5）：总分降 → 语文降 → 学号升。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<tuple<int,int,int,int>> v;    // (总分, 语文, -学号, 学号)
    for(int id=1;id<=n;id++){
        int c,m,e; cin>>c>>m>>e;
        v.push_back({-(c+m+e), -c, id, id});
    }
    sort(v.begin(),v.end());
    for(int i=0;i<5;i++) cout<<get<3>(v[i])<<" "<<-get<0>(v[i])<<"\n";
    return 0;
}
