# CL804 第 1 步：Planted signal design review(2) 的结果源文件说明

级别 1 - 写错的代价是结果登记表指向错的数或错的口径；恢复途径是登记表由脚本按本目录的 CSV 重建，可随时重核。
Action: none
写于 2026-11-30 15:15，审查会话 Planted signal design review(2)（读交接 CL744 接手植入信号对照、写补充说明 07 的那个会话），skills 发布 `T5\cl635_skills_release_active`。指令：CL804 第 1 步 r2 [C01]。

## 列了什么

- `RESULT_SOURCES.csv` [C02]，23 行，全部 `current`，全属 CL739 线（植入信号对照）里本会话把关过的无标签结果：第二族可行性的两个 κ、任何窗内均匀置换族的 κ 上限、同一对象跨窗口再现的份额（相邻版上界、任意两窗版、不论角色）、两种角色都出现的身份数、三个级别的等效样本比例、槽位降幅里单一录制的份额与去掉它后的比例、四个时间间隔中位数。
- 每一行的数都由 `build_sources.py` [C03] 按 `locator` 从源文件读出、打印核对，摘要由脚本算；我逐个看了读出的数，并打开了生成脚本确认算的是所写的量：`stage0.py`（κ，推导 v1.2 第 4 节的整数式）、执行方 `tools/coverage_stage0.py`（份额、等效样本、间隔）、`tools/neff_by_recording.py`（单一录制份额）、我自己的 `check_stage0_coverage.py`、`cross_role_coverage.py`、`recompute_neff.py`、`object_pair_gaps.py`。
- 全部是开发集评估窗口的结构量，不依赖模型与种子；`seed` 一列写 `-`。`model` 按指令写 `AutoBot`：这些量服务于 AutoBot 管线的植入信号对照。[N01]
- PSDR2-021（有共同槽位对象的相邻窗口对，中位约 75 秒）与 PSDR2-022、PSDR2-023（对象成对，中位 60 秒）[C02]是不同总体，都是 current，不是修正关系。

## 没列的与原因

- 植入信号对照的真实读数（各档 U、V、阶梯、真实对零档、07 第 3 节的次要读数）：本会话没有把关过任何这类读数；CL739 线 11-30 起归 `审查CL739` 会话管，若已算出由它列。[N01]
- 演练读数（合成收益）：不是结果。
- 阶段 0 的植入大小 A(f)、档位 a_k、门开窗口数、负对照符号平衡：设计常数，不是结果。
- CL715（单样本装批）：本会话只审阅过它的交接 CL775，没有把关过它的结果，归 CL715 的审查会话。

## 拿不准、未进 CSV 的

- 与 `审查CL739` 会话可能重复：这 23 个量它也可能列。请第 2 步按（量、源文件、locator）去重；两边若指向同一文件同一位置，保留任一行即可。
- 修正记录：本线没有改过数，只改过写法——07 主句里候选级比例 0.9493 曾写成 95%，向外取整改为 94%；早期草稿把等效样本降幅的方向写反（“至多”应为“至少”）。源文件的数没变，所以不列 `corrected` 行。[N01]

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl804_results_register\sources\Planted signal design review(2)\RESULT_SOURCES.csv | 32f51abeacba017defe09c42a4038ec7917d332953df4eaf44c9edef512efb26
C03 | sha | T5\cl804_results_register\sources\Planted signal design review(2)\build_sources.py | 17c01c7f282072f133f0128a054addc0fd78c4c95c8103d1ea4b10abd66fc439
N01 | nocode | these lines describe which rows were listed or not and why, and wording history of the paper sentence; they state nothing about what any code does
```
