// P1117 [NOI2016] 优秀的拆分 · std（字符串哈希 + 按长度分块 + 差分统计）：
// a[i] = 以 i 结尾的形如 AA 的串个数；b[i] = 以 i 开头的形如 AA 的串个数。
// 答案 = Σ a[i] * b[i+1]（每个 AABB 唯一对应一个分界点 i）。
// 对每个 len，枚举第二段起点 i（步长 len），用 LCS/LCP 求跨块边界能延伸的范围，
// 得到一整段合法起点 s，用差分数组批量给 a/b 加 1。O(n log n)。
#include <bits/stdc++.h>
using namespace std;
using ull = unsigned long long;
const ull BASE = 911382323ull;
string s; int n;
vector<ull> H, P;
ull sub(int l,int r){ // [l,r) 的哈希
    if(l>=r) return 0;
    return H[r]-H[l]*P[r-l];
}
int lcp(int i,int j,int lim){ // 最多 lim 个，且 j+lim<=n
    lim = min(lim, n-j);
    if(lim<=0) return 0;
    int lo=0,hi=lim;
    while(lo<hi){ int mid=(lo+hi+1)/2; if(sub(i,i+mid)==sub(j,j+mid)) lo=mid; else hi=mid-1; }
    return lo;
}
int lcs(int i,int j,int lim){ // 向前比较 s[i-k] 与 s[j-k]，最多 lim 个
    lim = min(lim, i+1);
    if(lim<=0) return 0;
    int lo=0,hi=lim;
    while(lo<hi){ int mid=(lo+hi+1)/2;
        if(sub(i-mid+1,i+1)==sub(j-mid+1,j+1)) lo=mid; else hi=mid-1; }
    return lo;
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int T; if(!(cin>>T)) return 0;
    while(T--){
        cin>>s; n=(int)s.size();
        H.assign(n+1,0); P.assign(n+1,1);
        for(int i=0;i<n;i++){ H[i+1]=H[i]*BASE+(ull)(unsigned char)s[i]; P[i+1]=P[i]*BASE; }
        vector<long long> da(n+2,0), db(n+2,0);
        for(int len=1; len*2<=n; len++){
            for(int i=len; i+len<=n; i+=len){
                int l=lcs(i-1, i+len-1, len);
                int r=lcp(i, i+len, len);
                if(l+r < len) continue;
                // 每个 AA 只归给「边界 t=s+len 落在 [i, i+len)」的那一块：
                // 故 s < i，即 hi 必须夹到 i-1；否则相邻两块会重复计数同一个 AA。
                int lo=i-l, hi=min(i+r-len, i-1);
                if(lo>hi) continue;
                // s -> AA 结束于 s+2len-1，故 a 在 [lo+2len-1, hi+2len-1] 加 1
                da[lo+2*len-1] += 1; da[hi+2*len] -= 1;
                // b 在 [lo, hi] 加 1
                db[lo] += 1; db[hi+1] -= 1;
            }
        }
        long long ans=0, ca=0, cb=0;
        vector<long long> a(n,0), b(n,0);
        for(int i=0;i<n;i++){ ca+=da[i]; a[i]=ca; cb+=db[i]; b[i]=cb; }
        for(int i=0;i+1<n;i++) ans += a[i]*b[i+1];
        cout<<ans<<'\n';
    }
    return 0;
}
