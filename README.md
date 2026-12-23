# luogu · 洛谷题解离线归档（代码仓）

把「逐篇 hack 洛谷题解」的全部资料按口径分类整理，供离线查看与校对。本仓库**只保留代码、站点生成器与文档**；题面、题解、索引、对拍数据、STD 与站点产物全部放在公开数据库 [`public-archive`](https://github.com/liuyiming2024/public-archive) 的 `luogu-data/` 子目录。

- 归档站：<https://liuyiming2024.github.io/luogu/>
- 源码：<https://github.com/liuyiming2024/luogu>

## 接线：代码仓怎么访问数据

数据根由 `luogu_data.py` 的 `data_root()` 解析，命中即返回（靠 `02_文章编号索引/article_index.csv` 作标记文件）：

1. 环境变量 `LUOGU_DATA`（自动化里用，最可靠）
2. 同级 `../luogu-data`，或公开数据库 `../public-archive/luogu-data`
3. 老布局兜底（数据仍在同仓内）

`_build_site.py` 把 `REPO = data_root()` 当数据根，`CODE` 仍指向本仓取 `site_src/`、`api/` 等源文件。自动发布时 `pages.yml` 检出本仓与 `public-archive`，设 `LUOGU_DATA` 指向其 `luogu-data/` 子目录，重生成后上传该子目录下的 `site/`；另有每 6 小时定时重建，让归档站跟上最新数据，**不需要跨仓凭据**。

数据的取回、署名、STD 与代提交四个流程在 `public-archive` 根目录 `.github/workflows/`，产物直接写进 `luogu-data/` 子目录；本仓不承载写入 CI。

## 目录（本仓）

| 路径 | 内容 |
|---|---|
| `luogu_data.py` | 数据根解析 |
| `_build_site.py` | 站点生成器（读数据仓 → 写数据仓 `site/`） |
| `tools/` | 爬取、对拍、署名、STD 工单、代提交等工具 |
| `03_验证脚本/` | 各批对拍脚本 |
| `api/` | API 契约与参考服务 |
| `site_src/` / `site/` | 站点源码骨架、补录与低频取回脚本、页面模板 |
| `02_文章编号索引/` | 是否题解判定脚本（数据在数据仓） |
| `06_离线复现说明.md` | clone、编译、重跑、补录流程 |

数据侧目录（`public-archive/luogu-data/`）：`00_总览/` 口径与统计、`01_批次清单/` 第 1–17 批、`02_文章编号索引/` 主表与台账、`04_复现代码/` 题解源码、`05_对拍原始数据/`、`06_小号发布包/`、`site/` 题面 HTML 与产物。

## 口径与约束

- 甲（已 hack）/ 乙（轻微笔误·主动防抄袭，单列）/ 丙（未 hack）三类；题面外输入一律作废。
- 全程本地编译 + 独立正确解对拍，**不登录、不提交、不刷接口**；代码只是辅助，不判完整度。
- 保存站仅作编号体系旁证，正文以可直读文章页逐字取回为准。
- 仓库内不含任何账号、凭据或令牌；凭据只在仓库设置的 Secret 中。

## 延伸阅读

- `docs/归档沿革与历史记录.md`：原 README 全文（约 2.1 万字），含第 13–18 条流程沿革、各轮题面/STD 补齐记录与实证问题清单。
- `public-archive/luogu-data/00_总览/帮助手册.md`、`00_总览/std工单与迁入流程.md`：归档与 STD 口径。
- `public-archive/README.md`：公开数据库子目录总表。

## 许可

本仓源码与文档保留所有权利，见 [LICENSE](LICENSE)。逐字归档的题解与题面版权归原作者及洛谷所有，仅作个人学习与学术研究的离线校对留痕，权利人可申请移除（详见 `public-archive/luogu-data/00_总览/归档与版权声明.md`）。
