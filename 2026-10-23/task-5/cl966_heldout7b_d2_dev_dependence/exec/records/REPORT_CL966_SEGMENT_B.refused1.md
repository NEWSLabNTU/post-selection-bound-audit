# 报告 CL966 第 2 步 B 段：开发集真实标签表读取一次，比较器 16 行全对，日级表与 F1 结果已出

Tier 3 - 本件记录一次已经发生的开发集真值读取及其产出；写错的代价是 D2 的方向判断建立在错误的日级表或错误的 F1 数上；恢复途径是按本报告所列的已存输出、脚本与摘要逐项重核（F1 一步不读标签，可在本机由日级表重算），再读真实表须负责人另行授权。
Action: truth-read [C27]
写于 2026-12-05 17:41，执行会话「D2诊断」（Claude Code），交负责人转「留出线7b」。补充 02 `T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_02_CL966_STEP2_SEGMENT_B.md`，本机实测摘要与收到的一致，CLAIMS_2 末行 PASS [C01][C02][C03]。

## 结论

1. 按补充 02 第 3 节五步一次走完：新 P7 自检通过 → 启动前复核全部相符 → 访问日志追加第 67 条 → 17:30:12 启动一次 → 17:30:35 结束，返回 `s1=0 s2=0` [C04][C05][C06][C07][C08]。
2. 真实标签表在一个进程里打开一次，开表时四个数组的摘要等于 CL231 配置所记 [C09]。比较器 16 行（4 个 θ × 3 个系统与三系统均值）与 CL231 `report_P7.json` 的差全部为 0.0，在 1e-9 mm 之内 [C10]。
3. 本机验收 15 行全部 OK（P1、开表摘要、运行记录摘要、P6、P7、F1 的 P2–P5）[C11][C12]。另在真实日级表的车日结构上跑 F1 自检（数值是生成的），26 行 OK、0 行 FAIL [C13][C14]。
4. F1 结果见第 3 节：12 个系统 × θ 与 4 个三系统均值 × θ，三种重抽的 SE、两个方差比、2E 范围，NA 为 0 条 [C15][C30]。三系统均值这个范围是把关会话加的，负责人尚未确认，照算照报 [N01]。
5. 交付后停下 [N01]。

## 1 各步时刻与输出

| 步 | 时刻 | 做了什么 | 输出 |
|---|---|---|---|
| 0 | 17:25:23 | 核补充 02 摘要与 CLAIMS_2；读补充全文；对访问日志的路径与受保护名字规则做第 0 步（见第 5 节第 1 条） | — [N02] |
| 1 | 17:27:47–17:28:05（#5891） | 新自检 `d2_selftest_p7_daylevel.py`（3fd8663c…）部署到 241 并核摘要，在 A2 替身日级表上运行：正向（日等权均值 = 点值）差 0.0；应失败变体“车日按其窗口数加权”12 列全部与点值相差 > 1e-9，最小 0.0029、最大 0.164 [C16][C17][C31] | `exec\records\s10_p7sel_precheck_241.out`；241 `b_pre/selftest_p7_daylevel.txt` |
| 2 | 同一调用（#5891），本机判定 17:28 | 241 上 33 项不涉真实表的输入摘要 = `P10_B_INPUTS.tsv`；241 解锁文件 = 本机副本 ca2992db…9342；`report_P7.json` = 本机副本 e6ab9d68…85e3；`b_real` 不存在 [C18][C19][C20] | `exec\records\precheck_b.txt`（`exec\precheck_b.py` b058299b…） |
| 3 | 17:29:19 追加 | 访问日志第 67 条（条目原文 `exec\records\log_entry_67.md`，1417 字节）；追加前 a6167e0b…，末条编号 66；追加后 25df0941…，末条编号 67，字节数增加 1417 [C21][C22][C23] | `exec\records\log_probe_before.txt`、`log_probe_after.txt` |
| 4 | 17:30:12（#5892） | 补充所给命令原样发起，nohup 输出在 `/home/thsxw/cl131/cl966_d2/b_real.nohup`；环境变量 `CL162_REAL_LABEL_UNLOCK` 未设；`run_d2.sh` 摘要 00c87c36… [C24][C25] | `exec\records\s11_launch_b_241.out` |
| 5 | 17:34:30 读状态（#5893）；17:34:41 取回（#5894） | 本机等 4 分钟后读一次，`rc` 已在：`s1=0 s2=0`；取回 28 个文件，本机逐个核摘要全部相符 [C08][C26] | `exec\records\s12_status_b_241.out`、`fetched_b\` |

运行内时刻（241 文件）：第 1 步 17:30:12 开始，17:30:30 特征校验完，17:30:34 开表，17:30:35 报告与比较完成并写表；第 2 步 17:30:35 开始并结束 [C28]。

## 2 验收（真实日级表上）

原始逐行：`exec\records\verdict_b_1.txt`（`exec\verdict_b.py`，49fc39c4…，运行前后摘要相同）。

| 行 | 观察 | 期望（来源） |
|---|---|---|
| P1 | 比较 16 行全部通过，最大差 0.0 [C10] | 1e-9 mm（派发第 2 节）[C29] |
| 开表摘要 | D 120beefd…、Gdel a0503572…、JS0 b1c858d7…、switch 19273799…，与 CL231 CONFIG 相同；`synthetic` 为 False [C09] | CL231 `CONFIG.json` 的 `label_header` |
| 运行记录 | 解锁 ca2992db…、参照 e6ab9d68…、stat_inference f102a34b…、特征 MANIFEST 9b52932d…；core 933547df…、labels 8aaa2dfd…、report 96f85996… [C32] | P10 清单与 CL231 记录 |
| P6 | 六对重建动作摘要 = selection 的 `oof_actions_sha256`，CSV 与 selection 文件 = CL231 runs_sha256 [C33] | 补充 01 P6 |
| P7 正向 | 16 行内部检查全部通过，最大差 3.9e-16，n_days 40 [C34] | 补充 01 P7，容差 1e-9 |
| P7 应失败 | 补充 02 的新变体（车日按窗口数加权）在 A2 替身表上 12 列全部被判出 [C17][C31]；原变体（车日内录制按窗口数加权）记为“本数据结构下不可判”[N03] | 补充 02 第 2 节 |
| P2 | 48 个 SE 由独立的慢循环（重新生成索引、带重数的日实例逐个求和再除以实例数，ddof 1）重算，与记录的相对差最大 2.8e-16 [C35] | 派发 P2；≤ 1e-12 |
| P3 | 12 条随机流（4 个范围 × 3 种方案）均为新建 PCG64(20261021)、B = 10,000，索引摘要由新生成器复现；每种方案一条流，四个 θ 共用 [C36] | 派发 P3 |
| P4 | 没有 NA；凡有 SE 处重抽次数均为 10,000 [C37] | 派发 P4 |
| P5 | 32 条 2A 与 DE_veh 记录全部带 Boston 固定披露；城市未知组单列，4 个车日（与事实文件相同）[C38] | 派发 P5 |

P2–P5 的变体检出（固定分母、簇等权、各 θ 各抽、先删后算、漏披露、G < 2）在真实日级表的车日结构上另跑一遍，全部 OK [C13][C14]。

## 3 F1 结果

来源 `exec\records\fetched_b\b_real\s2\f1_summary.csv`（ad92… 为同目录 `f1_results.json`）[C30][C39]。表中数值四舍五入到 4 位有效数字；2E 范围的两端向外取整。DE 的名称照 F1 规格写作“本重抽设计下的描述性方差比”；2E 是留一影响范围，不是置信区间；全部 2A 与 DE_veh 结果附 Boston 固定披露（见 `f1_results.json`）[N04]。

| 范围 | θ | 点值 (mm) | SE_2A | SE_2B | SE_日 | DE_veh | DE_date | NA |
|---|---|---|---|---|---|---|---|---|
| 20261006 | theta1 | -2.319 | 0.8778 | 0.7809 | 0.7056 | 1.548 | 1.225 | 无 [C30] |
| 20261006 | theta2 | -2.002 | 0.8262 | 0.7434 | 0.6749 | 1.499 | 1.213 | 无 [C30] |
| 20261006 | theta3 | -0.1231 | 0.07105 | 0.16 | 0.1542 | 0.2123 | 1.076 | 无 [C30] |
| 20261006 | theta4 | -0.1067 | 0.13 | 0.195 | 0.1856 | 0.4908 | 1.104 | 无 [C30] |
| 20261007 | theta1 | -0.6034 | 0.5678 | 0.6809 | 0.686 | 0.685 | 0.9852 | 无 [C30] |
| 20261007 | theta2 | -0.3148 | 0.5319 | 0.6537 | 0.6572 | 0.6549 | 0.9893 | 无 [C30] |
| 20261007 | theta3 | 0.05521 | 0.03296 | 0.06431 | 0.06398 | 0.2653 | 1.01 | 无 [C30] |
| 20261007 | theta4 | -0.1526 | 0.2293 | 0.2837 | 0.2754 | 0.6929 | 1.061 | 无 [C30] |
| 20261008 | theta1 | -0.09511 | 0.6627 | 0.6814 | 0.705 | 0.8834 | 0.934 | 无 [C30] |
| 20261008 | theta2 | 0.3103 | 0.6076 | 0.6659 | 0.6729 | 0.8154 | 0.9794 | 无 [C30] |
| 20261008 | theta3 | -0.4352 | 0.8623 | 0.711 | 0.7898 | 1.192 | 0.8103 | 无 [C30] |
| 20261008 | theta4 | -0.246 | 0.9578 | 0.8646 | 0.937 | 1.045 | 0.8515 | 无 [C30] |
| mean3 | theta1 | -1.006 | 0.4032 | 0.416 | 0.4103 | 0.9655 | 1.028 | 无 [C30] |
| mean3 | theta2 | -0.6687 | 0.3888 | 0.4161 | 0.4057 | 0.9182 | 1.052 | 无 [C30] |
| mean3 | theta3 | -0.1677 | 0.2797 | 0.2364 | 0.2627 | 1.134 | 0.8097 | 无 [C30] |
| mean3 | theta4 | -0.1684 | 0.3331 | 0.2761 | 0.3048 | 1.194 | 0.8205 | 无 [C30] |

| 范围 | θ | 2E 车辆：变化范围 (mm) | 最大影响车辆 | 2E 日期：变化范围 (mm) | 最大影响日期 |
|---|---|---|---|---|---|
| 20261006 | theta1 | -0.3753 至 0.8092 | veh-12 | -0.1489 至 0.5536 | 2021.06.30 [C30] |
| 20261006 | theta2 | -0.3396 至 0.7853 | veh-12 | -0.1463 至 0.5167 | 2021.06.30 [C30] |
| 20261006 | theta3 | -0.04234 至 0.05498 | veh-35 | -0.06649 至 0.1271 | 2021.07.10 [C30] |
| 20261006 | theta4 | -0.06196 至 0.1275 | veh-35 | -0.08857 至 0.1695 | 2021.07.10 [C30] |
| 20261007 | theta1 | -0.1789 至 0.5177 | veh-28 | -0.2298 至 0.519 | 2021.10.13 [C30] |
| 20261007 | theta2 | -0.1354 至 0.4831 | veh-28 | -0.288 至 0.4635 | 2021.10.13 [C30] |
| 20261007 | theta3 | -0.01904 至 0.022 | veh-38 | -0.03115 至 0.04528 | 2021.07.14 [C30] |
| 20261007 | theta4 | -0.07642 至 0.2614 | veh-38 | -0.06444 至 0.2749 | 2021.07.14 [C30] |
| 20261008 | theta1 | -0.3465 至 0.2898 | veh-28 | -0.3087 至 0.2848 | 2021.09.23 [C30] |
| 20261008 | theta2 | -0.3235 至 0.2807 | veh-28 | -0.3117 至 0.2655 | 2021.09.23 [C30] |
| 20261008 | theta3 | -0.6804 至 0.51 | veh-35 | -0.2912 至 0.4496 | 2021.06.29 [C30] |
| 20261008 | theta4 | -0.7188 至 0.5724 | veh-35 | -0.3279 至 0.5657 | 2021.06.29 [C30] |
| mean3 | theta1 | -0.1465 至 0.3174 | veh-12 | -0.1261 至 0.1662 | 2021.05.28 [C30] |
| mean3 | theta2 | -0.1539 至 0.3193 | veh-12 | -0.1554 至 0.1665 | 2021.05.28 [C30] |
| mean3 | theta3 | -0.2137 至 0.1648 | veh-35 | -0.09696 至 0.1395 | 2021.06.29 [C30] |
| mean3 | theta4 | -0.2226 至 0.2026 | veh-35 | -0.1189 至 0.1749 | 2021.06.29 [C30] |

表由 `exec\render_f1_table_r2.py`（8879bea7…）从 `f1_summary.csv` 生成，输出 `exec\records\f1_tables_b_r2.md` [N04]。点值与 CL231 所记相同（P1）。读法与对 D2 方向的含义留给把关会话，本报告不下判断 [N01]。

## 4 SSH 与用时

- SSH（经 `ssh_log.py`，只连 241，只用 CPU）：#5891 第 1、2 步；#5892 启动；#5893 读状态（包装器记 rc 1，来自脚本末条 `grep` 找不到仍在跑的进程，状态本身已读全）；#5894 取回。四次调用的请求摘要分别等于本机脚本 s10、s11、s12、s13 的摘要 [C40][C41][C42][C43]。
- 241 读数：17:27:47 GPU0 已用 14484 MiB、利用率 100%，GPU1 已用 20936 MiB，均为别人的进程；内存 available 85 G [C44]。
- 用时：17:25 收到，17:30:35 读取进程结束，17:34 取回，之后本机验收与报告 [N02]。
- 241 写入：`cl966_d2/code/d2_selftest_p7_daylevel.py`（新文件）、`cl966_d2/b_pre/`、`cl966_d2/b_real/`、`cl966_d2/b_real.nohup`。真实表数组没有复制或写出；日级表是 3 × 40 × 4 的汇总，不含逐窗收益 [N02]。

## 5 第 0 步、偏差与说明

1. 访问日志的路径：补充 02 第 3 步要求追加，但补充与派发都没有写出日志路径，补充的访问块也没有列它。派发明文把这次追加从受保护名字规则中除外（读写范围“访问日志的追加除外”，追加前后各记摘要与末条编号、不读其他条目）[C45][C46]，补充 02 写明派发其余各节不变。路径取自我的会话记忆：`T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`，CL231 的第 26–29 条记在这里。我判断这不构成停下的理由，照做；若路径应为别处，请把关会话指出 [N02]。
2. 日志只经脚本 `exec\log_probe.py`（bc2751de…）读取：打印摘要、字节、行数，以及最后三个标题行与表格行的“掩码形”（字母换成 a、非 ASCII 字符换成 X，数字保留），用以得到末条编号；没有打印任何条目文字。条目格式按掩码形仿写为“## 第 67 条（CL966，…）”。末条 66 之后另有一个不带编号的 CL417 标题，我没有读它 [N02]。
3. 记忆中另有一条 11-24 的规则：CL286 的 N 演练运行期间，CL436 不向该日志追加。它针对 CL436，本任务的补充明确要求追加，我照补充做；若 N 此刻仍在运行且这条规则也约束本任务，请把关会话裁定 [N02]。
4. 找表头全长摘要时，我在 CL231 `results\` 下做了一次 `grep -r`，命中的是 `results\unlock\REAL_LABEL_UNLOCK_v1.json` 中的 `label_header_sha256`（851b774a…0149，与 REPORT_CL231 所记前后缀相同）。`results\*` 在补充 02 的 PC 读取范围内；这次 grep 不是对真实标签表的访问 [N02]。
5. 本机工具文件：`precheck_b.py`、`log_probe.py`、`verdict_b.py`、`render_f1_table.py` 与其替代 `render_f1_table_r2.py`（两端向外取整；r1 只跑过一次，输出没有使用）。本段没有内联 python，没有用子代理或工作流 [N02]。
6. 没有碰留出集、confirmation、sealed，没有打开开发集 H5；没有重读；第 3 节第 5 步的三种分支只走到 `s1=0 s2=0` 一种 [N02]。

## 6 前提文件节

底单由 `T5\cl637_reviewer_tools_v4\scan_session.py`（9b46d340…）生成：`exec\records\scan_session_03.txt`，起点标记为补充 02 文件名，43 次工具调用，子代理 0 [C47]。下表手工补齐 ssh 输出范围。

| 文件或命令 | 标记 | 支撑 |
|---|---|---|
| `SUPPLEMENT_02_CL966_STEP2_SEGMENT_B.md` 与 CLAIMS_2；`DISPATCH_CL966_D2_DEV_DEPENDENCE.md`；`SUPPLEMENT_01…` | 前提 | 全部步骤与验收定义 [N05] |
| `exec\records\s10_p7sel_precheck_241.out`（#5891 全部） | 前提 | 第 1、2 步 [N05] |
| `exec\records\s11_launch_b_241.out`（#5892 全部） | 前提 | 第 4 步 [N05] |
| `exec\records\s12_status_b_241.out`（#5893 全部）、`fetched_b\`（#5894 全部） | 前提 | 结论 1–4、第 2、3 节 [N05] |
| `exec\records\log_probe_before.txt`、`log_probe_after.txt`、`log_entry_67.md` | 前提 | 第 3 步 [N05] |
| `cl231_policy_stage_real_run\results\runs\own\CONFIG.json`、`report_P7.json`、`logs\runs_sha256.txt`、`REAL_LABEL_UNLOCK_v1.json`（只算摘要） | 前提 | 开表摘要、P1、P6、第 2 步 [N05] |
| `exec\code\*`、`P10_B_INPUTS.tsv`、`verdict_a.py`（`p10_check`） | 前提 | 被运行的代码与第 2 步判定 [N05] |
| `f1_facts\f1_cluster_structure.json`（`exec\code` 副本） | 前提 | P5 的未知组计数 [N05] |
| 记忆文件（`server241-ssh-deploy-pattern.md`、`cl286-n-no-access-log-writes.md`、`rule13-scope-application.md`） | 背景 | 日志路径与第 5 节第 3 条 [N05] |
| `ssh_log.py`、`s1*_*.sh`、`scan_session.py`、提交检查工具、`render_f1_table*.py` | 工具 | — [N05] |

应有却不存在：无 [N05]。

## 7 破坏性命令扫描

原样见 `exec\records\scan_session_03.txt`，被标 19 次 [C48]。都是在 `exec\` 下写新文件、生成本段远端脚本（其中一次 `sed -i` 删去 s10 草稿中一行对表目录的 `ls -ld`，发生在运行之前），以及第 3 步对访问日志的一次 `>>` 追加。没有 rm、mv、kill，没有覆盖已有文件 [N06]。

## 8 访问块（本段实际读写范围，在补充 02 访问块之内，另加记忆中的日志路径与提交工具）

```access
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence\*
READ   | pc  | T5\cl231_policy_stage_real_run\REPORT_CL231.md
READ   | pc  | T5\cl231_policy_stage_real_run\results\*
READ   | pc  | T5\cl231_policy_stage_real_run\REAL_LABEL_UNLOCK_v1.json
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ   | pc  | T5\cl637_reviewer_tools_v4\scan_session.py
READ   | pc  | T5\cl958_reviewer_tools_v6\r3\*
WRITE  | pc  | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl966_heldout7b_d2_dev_dependence\exec\*
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
READ   | 241 | /home/thsxw/cl131/cl183_seed1/table_real
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
WRITE  | 241 | /home/thsxw/cl131/cl966_d2
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_02_CL966_STEP2_SEGMENT_B.md | 65c1c527240b2f27d621c006a5232e52e3a60e77600f6b57f62d405859e47abd
C02 | line | T5\cl966_heldout7b_d2_dev_dependence\CLAIMS_SUPPLEMENT_02_CL966_STEP2_SEGMENT_B_2.txt | 29 | contains "RESULT: PASS"
C03 | line | T5\cl966_heldout7b_d2_dev_dependence\CLAIMS_SUPPLEMENT_02_CL966_STEP2_SEGMENT_B_2.txt | 2 | contains "draft sha256 after fill: 65c1c527"
C04 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s10_p7sel_precheck_241.out | regex ^selftest rc 0 | exactly 1
C05 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\precheck_b.txt | regex ^OK | exactly 3
C06 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\log_probe_after.txt | regex ^head 1312 ## X 67 | exactly 1
C07 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\start | regex ^2026-12-05 17:30:12 \+0800 | exactly 1
C08 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\rc | regex ^s1=0 s2=0 | exactly 1
C09 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   label (arrays at open == CL231 CONFIG\|table opened as real) | exactly 2
C10 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P1 16 comparator rows .*16 pass, max .diff. 0\.0 | exactly 1
C11 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK | exactly 15
C12 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^FAIL | exactly 0
C13 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\selftest_f1_on_b_structure.txt | regex ^OK | exactly 26
C14 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\selftest_f1_on_b_structure.txt | regex ^FAIL | exactly 0
C15 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex info NA entries in schemes: none | exactly 1
C16 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_selftest_p7_daylevel.py | 3fd8663c8db13c6411428cd077cdeb41aed8e58077354a3e65cf3feb541e63f2
C17 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s10_p7sel_precheck_241.out | regex ^OK   must-fail: vehicle-days weighted by window count.*12 of 12 columns | exactly 1
C18 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\precheck_b.txt | regex ^OK   P10 items not involving the real table.*33 check_in_A=yes | exactly 1
C19 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\precheck_b.txt | regex ^OK   (unlock file on 241 == local copy\|report_P7.json on 241 == local copy) | exactly 2
C20 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s10_p7sel_precheck_241.out | regex ^b_real absent | exactly 1
C21 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\log_probe_before.txt | regex ^sha256 a6167e0b80550a7d25183108c31211ff36cab328748c0dfc4501773de0e8ce82 | exactly 1
C22 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\log_probe_after.txt | regex ^sha256 25df09410e5a026ad764e186b835b7476409031f8705ba28ed1cac15e8575c79 | exactly 1
C23 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\log_probe_before.txt | regex ^head 1287 ## X 66 | exactly 1
C24 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s11_launch_b_241.out | regex CL162_REAL_LABEL_UNLOCK set\? \[no\] | exactly 1
C25 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s11_launch_b_241.out | regex ^00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8  /home/thsxw/cl131/cl966_d2/code/run_d2.sh | exactly 1
C26 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b.tar | c1e080e996084f37ec2d570f69d4b28b1c9060c7d5c5d5e489e38553aed89116
C27 | exec | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8
C28 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s12_status_b_241.out | regex 17:30:34\+0800 label table opened \(synthetic=False\) | exactly 1
C29 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 26 | contains "相差不超过 1e-9 mm 才继续"
C30 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s2\f1_summary.csv | 4539f427f11ed36c229d5351923cc050c7676608d985056e1cef8df6d264a24a
C31 | plan | CL966.P7
C32 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   run record (input\|module) digests | exactly 2
C33 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P6 six rebuilt action digests | exactly 1
C34 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P7 16 internal rows pass.*3\.885780586188048e-16 | exactly 1
C35 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P2 independent slow-loop SE.*over 48 SEs | exactly 1
C36 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P3 stream records.*12 of 12 | exactly 1
C37 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P4 every missing SE | exactly 1
C38 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\verdict_b_1.txt | regex ^OK   P5 fixed Boston disclosure.*32 records carry it; unknown group count 4 | exactly 1
C39 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\records\fetched_b\b_real\s2\f1_results.json | ad92c3d232226853dfc5e6a5e4251e710d62fe089edfee62d6255b51fa369b12
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5891_10.4.42.241\meta.json | regex "request_sha256": "846180e9575afc20fd59ab507dc59843c2dbb1d865d1841f0241e2a0504554eb" | exactly 1
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5892_10.4.42.241\meta.json | regex "request_sha256": "c1ef0fac226c363f7305512b00d2404b16140aa397e3b3cdd00344dc8271ce5b" | exactly 1
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5893_10.4.42.241\meta.json | regex "request_sha256": "d3188ff61585f94e5579e112807b78a10ceb5e3fb23172427016c1c406a403a6" | exactly 1
C43 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5894_10.4.42.241\meta.json | regex "request_sha256": "a99ef684047f47d06a3318977bed6d17072218d1ae38bc58e4e357a8f82b9c53" | exactly 1
C44 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s10_p7sel_precheck_241.out | regex ^0, 14484 MiB, 32607 MiB, 100 % | exactly 1
C45 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 32 | contains "访问日志的追加除外"
C46 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 46 | contains "开发集真值访问日志由你按第 1 步的规定追加"
C47 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\scan_session_03.txt | regex ^tool calls from the marker: 43 | exactly 1
C48 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\scan_session_03.txt | regex ^flagged calls: 19 | exactly 1
N01 | nocode | 执行方对交付范围、下一步与解读分工的陈述，照补充 02 第 6 节
N02 | nocode | 执行方的工作记录、判断与偏差披露，不是对代码行为的断言；相关代码事实另有 C 标
N03 | nocode | 照补充 02 第 2 节的决定记录原变体的处置
N04 | nocode | 表格的生成方式与 F1 规格规定的名称、披露的转述；数值本身由 C30 绑定
N05 | nocode | 前提文件节的行分类，不是对代码行为的断言
N06 | nocode | 对扫描记录中被标调用的说明，原文见 scan_session_03.txt
```
