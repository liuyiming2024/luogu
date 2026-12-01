# P1134 朴素（**直接用 Python 原生大整数算出 N!**，转成字符串去掉末尾 0 后取末位）：
# 不做因子计数；对拍限 N≤20（如实标注）。
import sys, math

def main():
    N = int(sys.stdin.read().split()[0])
    f = math.factorial(N)
    s = str(f).rstrip('0')
    print(int(s[-1]))

if __name__ == "__main__": main()
