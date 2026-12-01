// P1118 · std（杨辉三角系数 + 按字典序升序 DFS，首个命中即最小答案）：
// 最终和 = Σ C(N-1,i) * a[i]；剪枝用「剩余位置填最小/最大可能值」的上下界。
#include <bits/stdc++.h>
using namespace std;
int N, target;
long long C[13][13];
vector<int> a, ans;
bool used[13];
bool done=false;
bool dfs(int pos, long long cur){
    if(done) return true;
    if(pos==N){
        if(cur==target){ ans=a; done=true; return true; }
        return false;
    }
    // 剩余系数按降序配最小可用数字 → 下界；配最大 → 上界
    vector<long long> coef;
    for(int i=pos;i<N;i++) coef.push_back(C[N-1][i]);
    sort(coef.begin(),coef.end(),greater<long long>());
    vector<int> av;
    for(int v=1;v<=N;v++) if(!used[v]) av.push_back(v);
    long long lo=cur, hi=cur;
    for(size_t i=0;i<coef.size();i++){ lo+=coef[i]*av[i]; hi+=coef[i]*av[av.size()-1-i]; }
    if(lo>target || hi<target) return false;
    for(int v=1;v<=N;v++) if(!used[v]){
        used[v]=true; a.push_back(v);
        if(dfs(pos+1, cur+C[N-1][pos]*v)) return true;
        a.pop_back(); used[v]=false;
    }
    return false;
}
int main(){
    if(!(cin>>N>>target)) return 0;
    for(int i=0;i<=N;i++){ C[i][0]=C[i][i]=1; for(int j=1;j<i;j++) C[i][j]=C[i-1][j-1]+C[i-1][j]; }
    dfs(0,0);
    if(done){ for(int i=0;i<N;i++){ if(i) cout<<" "; cout<<ans[i]; } cout<<"\n"; }
    return 0;                                   // 题面逐字：无解时什么也不输出
}
