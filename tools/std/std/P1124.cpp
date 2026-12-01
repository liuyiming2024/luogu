// P1124 [ZJOI2001] 文件压缩 · std（题面规则：逐位 rank 自洽 + 回溯 + O(n) 正向校验）：
// 题面逐字：轮转矩阵「按首字符排序，首字符相同按其在 S 中的位置」= 按 (S[q],q) 稳定排序，
// 不是标准 BWT 的整串字典序，故标准 LF-mapping 不成立（实测 120 组仅 17 组还原）。
// 记 ord[i]=按 (S[q],q) 排序的第 i+1 个位置，F[i]=S[ord[i]]、L[i]=S[ord[i]−1]，
// rank(q)=C[S[q]]+occ_{1..q}(S[q]) 即 q 对应的行号(1-based)。
// p 是「S 首字符作为尾字符」的轮转行（起点 pos=2），故 S[1]=L[p−1]。
// 逐位：已知 S[1..k−1]，枚举 S[k]=c，算 rank(k)、取行 i0=rank(k)−1，
// 要求 F[i0]==c、L[i0]==S[k−1]、且 i0 未被其它位置占用；多候选时回溯。
// 最后 O(n) 由 S 重算 (L', p') 与输入逐字比对，不满足即回溯换解。
#include <bits/stdc++.h>
using namespace std;
int n, p0;
string L, F, S;
vector<int> C, occ;
vector<char> used;
bool verify(){
    if(n==1) return L[0]==S[0] && p0==1;      // 只有一个轮转，p 必为 1
    vector<int> ord(n);
    vector<int> oc(26,0);
    for(int q=1;q<=n;q++){
        int c=S[q-1]-'a'; oc[c]++;
        int rank=C[c]+oc[c];           // 1-based
        if(rank<1||rank>n) return false;
        ord[rank-1]=q;
    }
    string Lp(n,' ');
    for(int i=0;i<n;i++){ int q=ord[i]; Lp[i]=S[(q-2+n)%n]; }
    if(Lp!=L) return false;
    int p2=-1;
    for(int i=0;i<n;i++) if(ord[i]==2) p2=i+1;
    return p2==p0;
}
bool dfs(int k){
    if(k>n) return verify();
    char prev=S.back();
    for(int c=0;c<26;c++){
        if(C[c]<0) continue;
        int rank=C[c]+occ[c]+1;
        if(rank<1||rank>n) continue;
        int i0=rank-1;
        if(used[i0]) continue;
        if(F[i0]-'a'!=c) continue;
        if(L[i0]!=prev) continue;
        used[i0]=1; occ[c]++; S.push_back((char)('a'+c));
        if(dfs(k+1)) return true;
        S.pop_back(); occ[c]--; used[i0]=0;
    }
    return false;
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    if(!(cin>>n)) return 0; cin>>L>>p0;
    F=L; sort(F.begin(),F.end());
    C.assign(26,-1);
    for(int i=0;i<n;i++){ int c=F[i]-'a'; if(C[c]<0) C[c]=i; }
    S.clear(); S.push_back(L[p0-1]);
    occ.assign(26,0); occ[S[0]-'a']=1;
    used.assign(n,0);
    int init=C[S[0]-'a'];               // rank(1)-1
    if(init>=0 && init<n) used[init]=1;
    dfs(2);
    cout<<S<<"\n"; return 0;
}
