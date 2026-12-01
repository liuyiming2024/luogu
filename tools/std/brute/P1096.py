# P1096 朴素（**闭式公式 A_n = 2^(n+1) − 2**，用 Python 原生大整数直接算；不递推、不手写高精度）：
import sys

def main():
    n = int(sys.stdin.read().split()[0])
    print(2 ** (n + 1) - 2)

if __name__ == "__main__": main()
