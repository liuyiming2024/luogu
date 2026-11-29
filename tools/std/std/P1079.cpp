// P1079 Vigenère 密码 · std（逐字符算术解密，密钥循环使用）：
// 密文 = (明文 + 密钥) mod 26，大小写沿用密文；明文 = (密文 − 密钥) mod 26。
#include <bits/stdc++.h>
using namespace std;
int main(){
    string k,c; if(!(cin>>k)) return 0; cin>>c;
    string out;
    for(size_t i=0;i<c.size();i++){
        int shift=tolower((unsigned char)k[i%k.size()])-'a';
        int base=isupper((unsigned char)c[i])?'A':'a';
        out+=char((c[i]-base-shift%26+26)%26+base);
    }
    cout<<out<<'\n'; return 0;
}
