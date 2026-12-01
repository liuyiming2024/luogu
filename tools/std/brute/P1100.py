# P1100 朴素（**32 位二进制字符串拼接交换**，不用位运算）：
import sys

def main():
    x = int(sys.stdin.read().split()[0])
    b = format(x, '032b')
    print(int(b[16:] + b[:16], 2))

if __name__ == "__main__": main()
