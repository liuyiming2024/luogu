# P1095 朴素（**枚举 (闪烁次数 f, 休息秒数 r, 跑步秒数 g) 三元组**，按题面定义直接算距离与时间）：
# 约束 10f ≤ M+4r（把休息全排在闪烁前总能满足），总时间 f+r+g ≤ T，距离 60f+17g。
# 不用 DP；三重循环，对拍限 T≤30（如实标注，不假装覆盖 T≤3×10^5）。
import sys

def main():
    M, S, T = map(int, sys.stdin.read().split())
    best_time = None; best_dist = 0
    for f in range(0, T+1):
        for r in range(0, T+1):
            if 10*f > M + 4*r: continue
            for g in range(0, T-f-r+1):
                t = f + r + g
                dist = 60*f + 17*g
                if dist > best_dist: best_dist = dist
                if dist >= S and (best_time is None or t < best_time):
                    best_time = t
    if best_time is not None:
        print("Yes"); print(best_time)
    else:
        print("No"); print(best_dist)

if __name__ == "__main__": main()
