// P1126 [CERC1996] 机器人搬重物 · std（BFS 状态 (x,y,dir)）：
// 球直径 1.6 → 中心落在格点 (i,j) 时需 (i,j),(i+1,j),(i,j+1),(i+1,j+1) 四格皆空。
// 动作：左转/右转 1 秒；前进 1/2/3 格 1 秒（沿途每格都必须可站）。终点方向任意。
#include <bits/stdc++.h>
using namespace std;
int N,M;
bool ok[55][55];
int dx[4]={0,1,0,-1}, dy[4]={1,0,-1,0};   // E,S,W,N
int ddx(char c){ return c=='E'?0:c=='S'?1:c=='W'?2:3; }
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    if(!(cin>>N>>M)) return 0;
    int g[55][55]={0};
    for(int i=1;i<=N;i++) for(int j=1;j<=M;j++) cin>>g[i][j];
    int sx,sy,tx,ty; char c; cin>>sx>>sy>>tx>>ty>>c;
    for(int i=1;i<N;i++) for(int j=1;j<M;j++)
        ok[i][j] = (g[i][j]==0 && g[i+1][j]==0 && g[i][j+1]==0 && g[i+1][j+1]==0);
    int sdir=ddx(c);
    const int INF=1e9;
    vector<vector<vector<int>>> dist(N+2, vector<vector<int>>(M+2, vector<int>(4,INF)));
    queue<tuple<int,int,int>> q;
    if(ok[sx][sy]){ dist[sx][sy][sdir]=0; q.push({sx,sy,sdir}); }
    int ans=-1;
    while(!q.empty()){
        auto [x,y,d]=q.front(); q.pop(); int cur=dist[x][y][d];
        if(x==tx && y==ty){ ans=cur; break; }
        for(int nd : {(d+3)%4, (d+1)%4})
            if(cur+1<dist[x][y][nd]){ dist[x][y][nd]=cur+1; q.push({x,y,nd}); }
        for(int step=1;step<=3;step++){
            int nx=x+dx[d]*step, ny=y+dy[d]*step;
            bool good=true;
            for(int k=1;k<=step;k++){
                int px=x+dx[d]*k, py=y+dy[d]*k;
                if(px<1||px>=N||py<1||py>=M||!ok[px][py]){ good=false; break; }
            }
            if(good && cur+1<dist[nx][ny][d]){ dist[nx][ny][d]=cur+1; q.push({nx,ny,d}); }
        }
    }
    cout<<ans<<"\n"; return 0;
}
