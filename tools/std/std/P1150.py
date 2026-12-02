# P1150 Peter 的烟 · std：整批兑换，total 累加换得的新烟，烟蒂 = 新烟 + 余下烟蒂；多组数据读到 EOF。
import sys
def solve(n,k):
    tot=n; butt=n
    while butt>=k:
        new=butt//k; tot+=new; butt=new+butt%k
    return tot
def main():
    d=sys.stdin.buffer.read().split(); out=[]
    for i in range(0,len(d)-1,2): out.append(str(solve(int(d[i]),int(d[i+1]))))
    sys.stdout.write("\n".join(out)+"\n")
main()
