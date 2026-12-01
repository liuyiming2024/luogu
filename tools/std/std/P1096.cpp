// P1096 Hanoi 双塔问题 · std（手写高精度递推 A_n = 2·A_{n-1} + 2，A_0 = 0）：
// 题面提示「设法建立 A_n 与 A_{n-1} 的递推关系式」；两个相同尺寸圆盘使一步变两步。
#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(!(cin>>n)) return 0;
    vector<int> d(1,0);                       // 低位在前，十进制
    for(int i=1;i<=n;i++){
        int carry=2;                          // 先整体 ×2，再 +2
        for(size_t j=0;j<d.size();j++){
            int v=d[j]*2+carry; d[j]=v%10; carry=v/10;
        }
        while(carry){ d.push_back(carry%10); carry/=10; }
    }
    for(int i=(int)d.size()-1;i>=0;i--) cout<<d[i];
    cout<<"\n"; return 0;
}
