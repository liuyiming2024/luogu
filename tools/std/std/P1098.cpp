// P1098 字符串的展开 · std（逐字符扫描原串，展开结果直接追加不再回扫）：
// 仅当 '-' 两侧同为小写字母或同为数字且右>左时展开；右为左的后继只删 '-'；否则保留 '-'。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int p1,p2,p3; string s;
    if(!(cin>>p1>>p2>>p3)) return 0; cin>>s;
    string out;
    for(size_t i=0;i<s.size();i++){
        if(s[i]!='-' || i==0 || i+1>=s.size()){ out+=s[i]; continue; }
        char L=s[i-1], R=s[i+1];
        bool same = (islower((unsigned char)L)&&islower((unsigned char)R)) ||
                    (isdigit((unsigned char)L)&&isdigit((unsigned char)R));
        if(!same || R<=L){ out+='-'; continue; }
        if(R==L+1) continue;                   // 只删除中间的减号
        vector<char> seq;
        for(char c=(char)(L+1); c<R; c++) seq.push_back(c);
        if(p3==2) reverse(seq.begin(),seq.end());
        for(char c:seq){
            char f;
            if(p1==3) f='*';
            else if(isdigit((unsigned char)c)) f=c;      // 数字 p1=1/2 相同
            else f = (p1==2) ? (char)toupper((unsigned char)c) : c;
            for(int q=0;q<p2;q++) out+=f;
        }
    }
    cout<<out<<'\n'; return 0;
}
