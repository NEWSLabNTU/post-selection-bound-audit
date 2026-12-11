# CL678 补充 01：派发改由一个新开的 Claude Code 会话执行时要补的三件事

级别 1 - 写错的代价是新会话找错登录方式或漏读记录，多一轮；恢复途径是它第 0 步停下来问。
Action: none
写于 2026-11-28 07:23，审查方（写出 CL678 派发的审查会话）。收件：负责人新开的 Claude Code 执行会话。本文件与派发 [S01] 一起读，派发原文件不改；两者冲突处以本文件为准。输入：摸查报告及其记录脚本。写入目标：本文件。下游：该会话执行派发。可能的花费：无。

## 1 收件人

派发写的收件人是交付过摸查报告的会话。现改为：你（新开的会话）。你没有这条线的会话记录，“本线记录”一律指下面第 2、3 节点名的文件与目录。任务目录由你在 T5 下新建，先用 `ls -d` 看已有编号，取一个没人用的。

## 2 登录方式（从摸查会话留下的回执位置推得，你第 0 步核实）

- 243：回执目录在 `T5\cl131_post_seed2_tools\phase_b\ssh_log\` 下，同目录上一层有包装器 `ssh_log.py` [S02]。
- 142：回执目录在 `T5\cl447_wayformer_train_h5_build\remote\ssh142_log\` 下，上一层有包装器 `ssh142.py` [S03]。
- 这两个文件是不是摸查会话实际调用的包装器，我是从回执目录的位置推断的，没有读它的调用记录。你先读两个包装器全文与各自最近一份回执的 request 文件，弄清调用方式、主机与用户、拒绝词表；与这里写的不符，或任何一处拿不准，停下问。不自己写新的登录方式，不绕过包装器。
- 包装器按词表拒绝请求时：不改写命令去躲词表，停下报告。

## 3 开工前必读（全文）

1. 摸查报告 [S04]：第 0001 批场景根目录、各批入口、三机分区读数、它用过的回执位置。
2. Wayformer 构建报告 [S05]：第 0001 批成功产物与文件清单在 243 上的位置、构建配置及其与原生路径的差异表、当时的构建方式与耗时。派发第 1 节第 1、2 条的对照都从这里和它点名的文件取，不凭这份补充里的转述。
3. 142 的环境与数据落点：`T5\cl464_a100_pilot\REPORT_CL464.md` 与 `T5\cl471_wayformer_training\` 下最近的报告，读到能回答“142 上 UniTraj 副本与环境在哪、Wayformer 训练从哪里读数据”为止，读了哪些写进前提文件节。
4. 设计页草稿 r5（派发的 C04）第 2、3 节。

不要打开的：T5 下名字带 sealed 的目录；任何开发集、确认集、留出集的标签或分数文件。在 T5 根目录不做递归搜索，点名子目录再搜。

## 4 其余不变

派发的科学约束、B 段的两个条件、性质表与交付要求照旧。读完上面这些，若发现派发第 2 节我写的任何一条与文件不符，照纪律 C 第 0 步指出。

```claims
S01 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\DISPATCH_CL678_NUPLAN_MTR_PILOT_BUILD_TWO_HOSTS.md | 7fc95071c846584324339acdd2e41ce15b38fcf8d8baeb742ebf6f3dad8a408c
S02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
S03 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
S04 | sha | T5\cl671_mtr_design_draft_and_scene_survey\REPORT_CL671_SCENE_SURVEY_20261127.md | 6340510cdacca2b90f4c09dd92b0278d7ff5b607d43594b07b1e8ccd2c91b1fa
S05 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447.md | 1c56db7d01d1526d7af5d994f87e50281ddfddb9514616b68d716b21783afc37
```
