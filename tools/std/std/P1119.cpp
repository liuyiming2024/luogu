// P1119 灾后重建 · std（按重建时间递增的 Floyd 增量松弛）：
// 题面逐字保证 t_i 非降、询问 t 非降；当第 k 个村庄可用时，以 k 为中间点松弛全图。
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int N,M; if(!(cin>>N>>M)) return 0;
    const long long INF=4e18;
    vector<int> t(N); for(int i=0;i<N;i++) cin>>t[i];
    vector<vector<long long>> d(N, vector<long long>(N,INF));
    for(int i=0;i<N;i++) d[i][i]=0;
    for(int q=0;q<M;q++){ int i,j; long long w; cin>>i>>j>>w; d[i][j]=d[j][i]=w; }
    int Q; cin>>Q;
    int k=0;
    for(int q=0;q<Q;q++){
        int x,y; long long tt; cin>>x>>y>>tt;
        while(k<N && t[k]<=tt){
            for(int i=0;i<N;i++) for(int j=0;j<N;j++)
                if(d[i][k]+d[k][j]<d[i][j]) d[i][j]=d[i][k]+d[k][j];
            k++;
        }
        if(t[x]>tt || t[y]>tt || d[x][y]>=INF/2) cout<<-1<<"\n";
        else cout<<d[x][y]<<"\n";
    }
    return 0;
}
