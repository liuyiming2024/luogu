# P1151 朴素：字符串切片取整（子数含前导 0 时按整数值），逐个五位数检查三段整除。
import sys
def main():
    K=int(sys.stdin.read().strip()); out=[]
    for x in range(10000,30001):
        s=str(x)
        if int(s[:3])%K==0 and int(s[1:4])%K==0 and int(s[2:])%K==0: out.append(str(x))
    print("\n".join(out) if out else "No")
main()
