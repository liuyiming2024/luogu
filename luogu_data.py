#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""luogu 分库后的「数据根」解析（代码仓 <-> 数据仓库 luogu-data）。

背景
  数据（题面/题解/批次清单/索引/对拍数据/发布包/站点产物）已拆分到独立仓库
  `luogu-data`；本仓库只保留代码与文档。数据仓库保持与老仓库相同的相对目录
  结构，因此脚本内部的 `os.path.join(ROOT, "02_文章编号索引", ...)` 等拼接
  不用改，只需把这里的 ROOT 换成 data_root() 返回值。

数据根解析顺序（第一个命中即返回）
  1. 环境变量 LUOGU_DATA：显式指定数据仓库根目录（最可靠，推荐 CI/脚本用）
  2. sibling 仓库 ../luogu-data，或公开数据库 ../public-archive/luogu-data（子目录布局）
  3. 本仓库根（老布局兼容：数据仍在同仓内时）

用法
  from luogu_data import data_root
  ROOT = data_root()          # 数据根，脚本的数据路径都挂在它下面
"""
import os

DATA_DIR_MARKER = os.path.join("02_文章编号索引", "article_index.csv")


def _looks_like_data_root(p):
    return bool(p) and os.path.isdir(p) and os.path.isfile(os.path.join(p, DATA_DIR_MARKER))


def data_root(start=None):
    """返回数据仓库根目录的绝对路径。"""
    # 1) 显式环境变量
    env = os.environ.get("LUOGU_DATA")
    if env and _looks_like_data_root(env):
        return os.path.abspath(env)

    # 2) 从起点向上找本仓根，再看其 sibling luogu-data
    if start is None:
        start = os.path.dirname(os.path.abspath(__file__))
    d = os.path.abspath(start)
    chain = []
    for _ in range(8):
        chain.append(d)
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    # 优先在当前仓的 sibling 位置寻找（贴近仓库根的那一级）
    for anc in chain:
        cand = os.path.normpath(os.path.join(anc, "..", "luogu-data"))
        if _looks_like_data_root(cand):
            return cand
        # 也支持数据仓就在某祖先目录下的 luogu-data/
        cand2 = os.path.join(anc, "luogu-data")
        if _looks_like_data_root(cand2):
            return cand2
        # 公开数据库布局：数据仓作为 public-archive 的子目录
        for c in (os.path.join(anc, "..", "public-archive", "luogu-data"),
                  os.path.join(anc, "public-archive", "luogu-data")):
            if _looks_like_data_root(c):
                return c
    # 3) 老布局兜底：数据在本仓库内
    for anc in chain:
        if _looks_like_data_root(anc):
            return anc
    # 都没找到：返回本文件所在仓库根（让错误路径清晰暴露，而不是静默）
    return chain[0] if chain else os.path.abspath(os.path.dirname(__file__))


if __name__ == "__main__":
    print(data_root())
