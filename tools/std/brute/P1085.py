# P1085 朴素（先算出全部 7 天的 (总时长, 星期)，再按 (-时长, 星期) 全排序取首位）：
# 与 std 的「一次扫描维护当前最优」是不同的实现路径。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    days = [(d[2*i] + d[2*i+1], i+1) for i in range(7)]
    days.sort(key=lambda x: (-x[0], x[1]))
    print(0 if days[0][0] <= 8 else days[0][1])

if __name__ == "__main__": main()
