# CL677 把关记录：nuPlan 与 WOMD 两份场景库摸查的交付

级别 1 - 写错的代价是按不对的场景库位置或空间读数去安排 MTR 的输入构建，白费一两天；恢复途径是构建派发发出前由执行方第 1 步再核一次。
Action: none
写于 2026-11-27 22:57，审查方（写出两份摸查派发的审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：负责人与主审查会话。本文件取代同目录下未带 r2 的草稿（被 commit_gate 拒收，没有交给任何人）。输入：nuPlan 摸查报告 [G01]、WOMD 摸查报告 [G02]、两处 SSH 回执的原始输出。写入目标：本目录。下游：负责人定 MTR 输入在哪台构建。可能的花费：无。

## 1 结论

- 两份都接受，都不必再跑。
- nuPlan 报告的提交门回执是拒收：原样附上的三行扫描输出里带有提交门当作判据字样的一个英文词而没有标记 [G03]。这是报告格式上的事，读数不受影响，照现有字节接受，不让它重出。
- WOMD 报告交付时自己披露的三处失误（一条无效果的内联命令、两份裁定记录的时刻写得不准、删了三份自己没交付的草稿）我看过说明，不影响读数；第三处删的是它自己未交付的草稿，纪律 B 不禁止。

## 2 核对表

| # | 项 | 我核对的源 | 结果 |
|---|---|---|---|
| 1 | 两份报告的摘要 | 设备上重算 | 与交付所列相同 [G01][G02] |
| 2 | nuPlan：20 个训练入口与开发集目录在 243 上的现状 | 243 回执原始输出，我数了带 directory 的行并看了首尾几行 | 21 行（20 批加开发集），都是目录；批 0001 的入口在数据目录下，其余在运行目录下按批分的索引目录 [G04] |
| 3 | nuPlan：索引所指的场景实体是否齐全 | 报告自述 | **未核**（报告写明没有核；派发只准列一层目录名） |
| 4 | nuPlan：243 数据盘可用空间 | 同一份原始输出的 df 行 | 约 5.22 TB [G05] |
| 5 | 241 存 WOMD 的那块盘可用空间 | 两份报告各自的 df 行，数值相同 | 约 50.2 GB，已用 98% [G06] |
| 6 | WOMD：训练转换场景的位置与分片数 | 241 回执原始输出里根目录一行与缺失一行；报告第 3 节 | 根目录下 7 项，`cache_v2` 是符号链接，`converted_v1` 不存在；`converted_v2` 100 个分片目录是报告的读数，我没有另数 [G07] |
| 7 | WOMD：训练配置路径与盘上不符 | 本机的运行配置我上一轮核过路径形式；报告第一次比较与追加比较并列 | 成立，两项比较照裁定并列报出，没有用后一项替代前一项 |
| 8 | WOMD：交付清单 | `sha256sum -c` | 101 行全部通过 |
| 9 | 两份报告里从旧记录抄的耗时与体积 | 报告自述“逐字回读” | 我没有逐条对回原记录；nuPlan 逐批表我上一轮看过终报原表 |

## 3 对构建有用的事实（执行方读数）

- nuPlan 训练场景与开发集场景都在 243，盘空；Wayformer 那次 20 批成功产物合计约 1.07 TB，逐批耗时在报告里，各批可重叠执行，秒数不能直接相加当工期。
- WOMD 训练转换场景约 34 GB，在 241 那块快满的盘上；AutoBot 当时的全量构建控制器活动合计约 9,440 秒，产出缓存约 333 GB。
- 两侧都缺转换器版本与转换时间的记录。

## 4 读了什么、没读什么

读了全文：两份交付摘要；nuPlan 报告的正文各节（逐批耗时表与附录引文没有逐行读）；WOMD 报告的结论、第 0 步、范围与裁定、V4 与 V5 两节、另加的两条（V1 逐分片表、引文、前提与扫描各节没有读）。用脚本看的：243 回执原始输出的目录行与 df 行；241 回执里根目录与缺失两行；WOMD 交付清单的校验。没读：两份报告的验收计划与检查脚本；WOMD 报告第 3 节的逐分片比较表。

```claims
G01 | sha | T5\cl671_mtr_design_draft_and_scene_survey\REPORT_CL671_SCENE_SURVEY_20261127.md | 6340510cdacca2b90f4c09dd92b0278d7ff5b607d43594b07b1e8ccd2c91b1fa
G02 | sha | T5\cl250_womd_eval_ledger_forward\cl674_scene_store_survey\REPORT_CL674_WOMD_SCENE_STORE_SURVEY_20261127.md | e28c085138be5e8ee1e8a9198e955c5f1d1fb1f4d22b302738966b804dbf7352
G03 | output | T5\cl671_mtr_design_draft_and_scene_survey\CLAIMS_REPORT_CL671_SCENE_SURVEY_20261127.txt | regex expectation without claim tag | exactly 3
G04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3042_10.4.42.243\stdout.txt | regex \tdirectory | exactly 21
G05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3042_10.4.42.243\stdout.txt | regex 5224690733056 | exactly 1
G06 | output | T5\cl250_womd_eval_ledger_forward\cl674_scene_store_survey\REPORT_CL674_WOMD_SCENE_STORE_SURVEY_20261127.md | regex 1967846068224 1897667870720 50157445120 | exactly 1
G07 | line | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0117_10.4.42.241\stdout.txt | 30 | contains "CL674_MISSING"
```
