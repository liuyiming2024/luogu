// P1089 津津的储蓄计划 · std（逐月整除算整百存款）：
// 月初 +300；若预计月末还剩 ≥100 就把整百存妈妈处；年末返还 120%。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int cash=0, save=0;
    for(int m=1;m<=12;m++){
        int budget; if(!(cin>>budget)) return 0;
        cash += 300;
        int rest = cash - budget;
        if(rest<0){ cout<<-m<<'\n'; return 0; }
        int dep = (rest/100)*100;            // 整百
        cash = rest - dep; save += dep;
    }
    cout << cash + save + save/5 << '\n';   // 20% 利息，save 为整百必整除
    return 0;
}
