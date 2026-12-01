# P1089 朴素（**逐张百元钞显式循环存入**，不用整除一步算；每月把预算逐项扣减）：
import sys

def main():
    b = list(map(int, sys.stdin.read().split()))[:12]
    cash = 0; save = 0
    for m, budget in enumerate(b, 1):
        cash += 300
        # 一张一张地存：只要存完这张后月末仍不缺钱，就存
        while cash - budget - 100 >= 0:
            save += 100; cash -= 100
        cash -= budget
        if cash < 0:
            print(-m); return
    # 年末：本金 + 20% 利息，逐张累加利息
    total = cash + save
    for _ in range(save // 100):
        total += 20
    print(total)

if __name__ == "__main__": main()
