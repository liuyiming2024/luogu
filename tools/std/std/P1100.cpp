// P1100 高低位交换 · std（位运算）：低 16 位左移 16，高 16 位右移 16。
#include <bits/stdc++.h>
using namespace std;
int main(){
    unsigned long long x; if(!(cin>>x)) return 0;
    cout << (((x & 0xFFFFULL) << 16) | (x >> 16)) << '\n';
    return 0;
}
