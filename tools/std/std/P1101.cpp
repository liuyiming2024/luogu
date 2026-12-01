// P1101 单词方阵 · std（逐字符沿 8 方向比对，命中则标记 7 格）：
// 题面逐字：单词沿同一方向连续摆放，可交叉共用字母；非单词字母输出 '*'。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<string> g(n); for(int i=0;i<n;i++) cin>>g[i];
    const string W="yizhong";
    int dx[8]={-1,-1,-1,0,0,1,1,1}, dy[8]={-1,0,1,-1,1,-1,0,1};
    vector<vector<bool>> mk(n, vector<bool>(n,false));
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) for(int d=0;d<8;d++){
        bool ok=true;
        for(int s=0;s<7;s++){
            int x=i+dx[d]*s, y=j+dy[d]*s;
            if(x<0||x>=n||y<0||y>=n||g[x][y]!=W[s]){ ok=false; break; }
        }
        if(ok) for(int s=0;s<7;s++) mk[i+dx[d]*s][j+dy[d]*s]=true;
    }
    for(int i=0;i<n;i++){
        for(int j=0;j<n;j++) cout<<(mk[i][j]?g[i][j]:'*');
        cout<<"\n";
    }
    return 0;
}
