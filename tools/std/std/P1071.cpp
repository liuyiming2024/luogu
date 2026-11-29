// P1071 潜伏者 · std（双向数组映射 + 26 字母全覆盖 + 矛盾检查）：
// 原文字母 x 的密字为 y（加密信息 A[i] 对应原信息 B[i]）；
// 破译需 dec[y]=x。矛盾：同一 x 两个密字 / 不同 x 同一密字 / B 未覆盖 26 字母。
#include <bits/stdc++.h>
using namespace std;
int main(){
    string A,B,C;
    if(!(cin>>A)) return 0; cin>>B; cin>>C;
    vector<int> enc(26,-1), dec(26,-1);
    bool bad=false, seen[26]={0};
    for(size_t i=0;i<A.size() && !bad;i++){
        int x=B[i]-'A', y=A[i]-'A';
        seen[x]=true;
        if(enc[x]!=-1 && enc[x]!=y) bad=true;
        if(dec[y]!=-1 && dec[y]!=x) bad=true;
        enc[x]=y; dec[y]=x;
    }
    for(int i=0;i<26;i++) if(!seen[i]) bad=true;
    if(bad){ cout<<"Failed\n"; return 0; }
    string out;
    for(char c:C){ int v=dec[c-'A']; if(v<0){ cout<<"Failed\n"; return 0; } out+=char('A'+v); }
    cout<<out<<'\n'; return 0;
}
