// P1125 笨小猴 · std（频次表 + sqrt 试除判质数）：
// 题面逐字：只统计出现过的字母；maxn-minn 为质数则 Lucky Word。
#include <bits/stdc++.h>
using namespace std;
bool prime(int x){ if(x<2) return false; for(int i=2;i*i<=x;i++) if(x%i==0) return false; return true; }
int main(){
    string s; if(!(cin>>s)) return 0;
    int c[26]={0}; for(char ch:s) c[ch-'a']++;
    int mx=0, mn=1000;
    for(int i=0;i<26;i++) if(c[i]){ mx=max(mx,c[i]); mn=min(mn,c[i]); }
    int d=mx-mn;
    if(prime(d)) cout<<"Lucky Word\n"<<d<<"\n";
    else cout<<"No Answer\n0\n";
    return 0;
}
