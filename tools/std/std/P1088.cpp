// P1088 火星人 · std（STL next_permutation 做 M 次）：题面逐字，排列序即数的大小序。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int N,M; if(!(cin>>N>>M)) return 0;
    vector<int> a(N); for(int i=0;i<N;i++) cin>>a[i];
    while(M--) next_permutation(a.begin(),a.end());
    for(int i=0;i<N;i++){ if(i) cout<<" "; cout<<a[i]; }
    cout<<"\n"; return 0;
}
