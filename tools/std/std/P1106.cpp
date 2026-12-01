// P1106 删数问题 · std（单调栈贪心）：遇到更小的数字就弹掉前面更大的，最多弹 k 次；
// 剩余不足再截尾。输出时去掉前导零，全零则输出单个 0。
#include <bits/stdc++.h>
using namespace std;
int main(){
    string s; int k; if(!(cin>>s)) return 0; cin>>k;
    string st;
    for(char c:s){
        while(!st.empty() && k>0 && st.back()>c){ st.pop_back(); k--; }
        st+=c;
    }
    while(k>0 && !st.empty()){ st.pop_back(); k--; }
    size_t p=st.find_first_not_of('0');
    if(p==string::npos) cout<<0<<"\n";
    else cout<<st.substr(p)<<"\n";
    return 0;
}
