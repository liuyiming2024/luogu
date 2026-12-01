// P1104 生日 · std（一次排序）：出生越早年龄越大；同年同月同日则输入靠后的先输出。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<tuple<int,int,int,int,string>> v;   // (年,月,日, -序号, 姓名)
    for(int i=1;i<=n;i++){
        string s; int y,m,d; cin>>s>>y>>m>>d;
        v.push_back({y,m,d,-i,s});
    }
    sort(v.begin(),v.end());
    for(auto&e:v) cout<<get<4>(e)<<"\n";
    return 0;
}
