# P1097 朴素（**线性表逐项查找已有键**，不用平衡树/map；O(n·m)）：
import sys

def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]; vals = d[1:1+n]
    table = []                                  # [(值, 次数)]，按插入顺序维护
    for x in vals:
        for k in range(len(table)):
            if table[k][0] == x:
                table[k] = (x, table[k][1] + 1); break
        else:
            table.append((x, 1))
    table.sort(key=lambda kv: kv[0])            # 仅排序去重后的小表
    for x, c in table: print(x, c)

if __name__ == "__main__": main()
