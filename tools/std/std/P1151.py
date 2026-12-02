# P1151 子数整数 · std：枚举 10000..30000，按数位切出三个三位数（含前导 0 的数值），全部被 K 整除则输出；无解 No。
import sys
def main():
    K=int(sys.stdin.read().strip()); out=[]
    for x in range(10000,30001):
        s=str(x)
        if all((int(s[i])*100+int(s[i+1])*10+int(s[i+2]))%K==0 for i in range(3)):
            out.append(str(x))
    sys.stdout.write(("\n".join(out)+"\n") if out else "No\n")
main()
