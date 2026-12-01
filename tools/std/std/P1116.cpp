// P1116 车厢重组 · std（归并排序求逆序对 = 相邻交换的最少次数）：
// 题面注「数据不一定都在同一行」，故整段读入全部整数。
#include <bits/stdc++.h>
using namespace std;
long long merge_count(vector<int>& a, int l, int r){
    if(r-l<=1) return 0;
    int m=(l+r)/2; long long c=merge_count(a,l,m)+merge_count(a,m,r);
    vector<int> t; t.reserve(r-l);
    int i=l,j=m;
    while(i<m&&j<r) if(a[i]<=a[j]) t.push_back(a[i++]);
                    else { t.push_back(a[j++]); c+=m-i; }
    while(i<m) t.push_back(a[i++]);
    while(j<r) t.push_back(a[j++]);
    for(int k=0;k<r-l;k++) a[l+k]=t[k];
    return c;
}
int main(){
    int N; if(!(cin>>N)) return 0;
    vector<int> a(N); for(int i=0;i<N;i++) cin>>a[i];
    cout<<merge_count(a,0,N)<<'\n'; return 0;
}
