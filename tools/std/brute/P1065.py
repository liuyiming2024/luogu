# P1065 朴素（每台机器维护**显式已占用区间列表**，找最早可插入空隙；不用时间轴数组）：
# 与 std 的「逐格布尔标记 + 扫描」是完全不同的数据结构与实现路径。
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    m, n = d[0], d[1]; idx = 2
    order = d[idx:idx+m*n]; idx += m*n
    mc = [[0]*(m+1) for _ in range(n+1)]
    tm = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for k in range(1, m+1): mc[i][k] = d[idx]; idx += 1
    for i in range(1, n+1):
        for k in range(1, m+1): tm[i][k] = d[idx]; idx += 1
    intervals = [[] for _ in range(m+1)]     # 每台机器 [(s,e), ...] 保持有序
    done = [0]*(n+1); stage = [0]*(n+1); ans = 0
    for j in order:
        k = stage[j] + 1; stage[j] = k
        mach, dur = mc[j][k], tm[j][k]
        st = done[j]
        while True:
            nxt = st + dur
            for (a, b) in intervals[mach]:
                if st < b and a < nxt:        # 有重叠
                    st = b; nxt = st + dur; break
            else:
                break
        intervals[mach].append((st, st+dur))
        intervals[mach].sort()
        done[j] = st + dur
        ans = max(ans, done[j])
    print(ans)

if __name__ == "__main__": main()
