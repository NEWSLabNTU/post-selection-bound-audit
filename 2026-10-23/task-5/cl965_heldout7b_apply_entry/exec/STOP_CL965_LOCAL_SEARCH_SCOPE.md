# CL965 停止记录：本机检索越出派工点名范围

Tier 1 - 部署和替身演练可重做，当前记录供负责人裁定续办范围。
Action: none

## R3 交接物字段

**尚未判定。** 2026-12-05 15:56:16（台北）最后一次远端观察只见首系统的启动记录。本轮尚未收到该系统的公开结果回执，也未打开任何替身交接物。`handoff.py` 与 `audit_r3.py` 是本机草稿，尚无实物读回证据。规格 §6.7 的 H_cv、G_direct、P_del 属于另行绑定的首轮参照。其绑定待裁定，这与 R3 的序列化字段完整性是两项独立的前提。[C01][C03][C04][C05][C06][C07][N01]

## 部署与 R1

- **部署已核。** SSH #5822 于 15:46:58 报 `DEPLOYMENT_48_MATCH`，返回码为 0。观察与 CL968 要求均为 48/48。新部署为 `/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen`。原 `v5`、`v5r2` 路径本轮部署未用。[C01][C02][C08][C09][C10][N01]
- **R1 已启动。** SSH #5823 于 15:50:35 返回 0 和 `R1_LAUNCHED`。启动前 GPU 0 空闲 14,873 MiB，GPU 1 空闲 11,215 MiB。计划在启动前记录，#5824 和 #5825 均读到相同的计划摘要。R1 使用冻结生成器 A 族、种子 1、GPU 0，按系统顺序等待公开回执。首系统为 20261006。最后一次观察距启动 5 分 41 秒，第二、第三系统的启动及三个结果均未核到。已启动的远端程序按原命令运行，未发信号。[C05][C11][C12][C13][C14][N01]
- **第 1 步读数。** 15:38:25 的 SSH #5819 记录 `/mnt/evo` 可用 51G、`/home` 可用 2.3T；内存共 125 GiB、可用 82 GiB。各次远端命令只连 241，写入范围为 `/home/thsxw/cl131/cl965_apply_entry`。[C02][C15][N01]

## 停止的具体原因

核对纪律 v4 第 D 节限递归内容检索和目录枚举于派工点名范围。我在定位 §6.1 和 §6.7 已引用的来源时使用了下面的命令，命令实际范围超过点名文件。发现后停止新增检索及执行。[C01][C03][C16][N02]

| 本机原命令 | 实际范围及回传 |
| --- | --- |
| `rg --files -g 'REPORT_CL231.md' -g 'eligibility_v1_0_1.py' -g 'base_dataset_provenance_cl133.py'` | 从任务根递归。回传首轮报告、写入器、资格源码路径，以及其他任务和备份中的同名路径。 |
| `rg -n 'corr\|\bM1\b' cl290* -g '*run.py'` | 目录通配尝试。`rg` 返回 Windows 路径错误 123，未回传文件内容。 |
| `rg --files -g '*cl78*' -g 'REPORT_CL133.md'` | 从任务根递归。回传 CL133 报告、CL78 工具及配置、备份和多份文件名碰巧匹配的路径。 |
| `rg -n -i 'stride\|resampl\|anchor_grid\|anchor.*step\|sample_interval\|window_interval' cl133_dev_to_241_and_783 -g '*.md' -g '*.py'` | 递归搜索 CL133 目录。命中写入器两个副本内的 `trajectory_sample_interval` 定义和调用。 |
| `rg --files -g '*ANCHOR*REG*.md' -g '*GRID*.md' -g '*SPLIT_REGISTRATION_V2_REPORT.md'` | 从任务根递归。该命令未回传匹配文件。 |
| `rg -n 'M1\|brhat\|g_v\|gfull' -g 'cl290_run.py'` | 从任务根递归搜索同名文件。回传 CL290 与 CL298 代码中的 M1/M2 行，命令输出限前 22 行。 |
| `rg -n 'REFERENCE\|P_del\|H_cv\|G_direct' cl231_policy_stage_real_run -g '*.md'` | 递归搜索 CL231 目录。回传该报告中的执行参数、文件清单和历史开发集汇总文字，命令输出限前 12 行。 |

上述命令只涉及本机，未打开真值文件、留出数据或封存数值。历史汇总文字未用于选策略或调参。请负责人裁定是否续办 CL965 及其本机读取范围，并为 §6.7 指定可读路径、摘要和适用系统或明确替身演练口径。[C01][C03][C16][N02]

## A1–A3 与 P1–P8

本机已有套用动作、独立替身构建进程和交接读回的草稿。完整入口、位移模块接线、接口说明及全批演练尚待交付。下表的期望出处为 CL965 第 4 节和计划；观察均为截至停止时的状态。[C01][C03][C06][C07][C12][C17][C18][N01]

| 性质 | 期望 | 观察 |
| --- | --- | --- |
| P1 | 证明套用进程实际读集和权限边界 | 未执行 |
| P2 | 与交接物逐项核对参数，阻止批内重取门槛 | 未执行 |
| P3 | 三系统字段和形状齐全，缺项拒绝 | 未执行，R3 未判定 |
| P4 | 本系统合格供体、跨日及原索引一致 | 未执行 |
| P5 | 难度有限池、UTF-8 同分、两种匹配及登记分位 | 未执行 |
| P6 | 双精度权重、私有错误分类和公开单一位 | 未执行 |
| P7 | 四项绑定和双向覆盖、30 位核对 | 未执行 |
| P8 | 完整标签前替身产物和摘要 | 未执行 |

## 前提清单与命令扫描

| 角色 | 文件或范围 | 对应陈述 |
| --- | --- | --- |
| 前提 | CL965、CL968 补充 01、相邻 CLAIMS、v4 核对纪律 | 派工、展开授权、读写边界、停止条件 |
| 前提 | §3、§6 的盲终拟合规格、v1.0 和 v1.1 登记、CL949 接口、CL449 报告与代码 | 序列化字段、首轮参照来源、验收期望 |
| 前提 | 48 项清单、冻结 tar、SSH #5819、#5822、#5823、#5824、#5825 中各自的 `request.txt`、`meta.json`、`stdout.txt`、`stderr.txt` | 实际远端命令、读数、部署和 R1 状态 |
| 工具 | `deploy_v5.sh`、`run_r1.py`、`launch_r1.sh`、`read_r1.sh`、SSH 包装器、提交检查 v5 | 展开、启动、读回、停止留档 |
| 背景 | 上表的越界检索回传 | 报告实际搜索范围，未用作验收证据 |
| 尚缺 | 三份公开回执、字段形状证据、§6.7 的授权绑定、P1–P8 的实测证据 | R1 完成、R3、R2 与交付均待核 |

Codex 手工扫描范围为本轮本机命令、补丁及 SSH #5822–#5825 完整请求。远端写入为任务根下的新部署、启动脚本、计划及运行产物。已授权的后台启动见 #5823。未发现删除、进程信号、账号提权、向 `/mnt/evo` 写入或本轮对其他计算主机的请求。未使用子代理。[C08][C11][C14][N02]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C02 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL965_DEPLOY_V5_TAR.md | 1b36d723a2e0de591ec90641b8f3417f9d80c6ce7226d6695753e539b91fa201
C03 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C04 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 328 | contains "bound separately by the label-free apply entry"
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5825_10.4.42.241\stdout.txt | 02a0fd5c9eab9ffe08be515a7fc2a101d678a3774ecd4677708917b86229ae7a
C06 | sha | T5\cl965_heldout7b_apply_entry\exec\handoff.py | 0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978
C07 | sha | T5\cl965_heldout7b_apply_entry\exec\audit_r3.py | 62636d9d309fa82e249b8c26331e90f4ea3c3934a0553e213e6c531696b8a3de
C08 | sha | T5\cl965_heldout7b_apply_entry\exec\deploy_v5.sh | ab292b4367b9ad5546cabf13a4dbe81cb60099f7ac0acc7e31cb4e1a603550c8
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5822_10.4.42.241\stdout.txt | f1d391126ba85da1b3305af747c7bbcfdfd926b1b97006c049188a5c940d8489
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5822_10.4.42.241\stdout.txt | regex ^DEPLOYMENT_48_MATCH$ | exactly 1
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5823_10.4.42.241\stdout.txt | a65a493bcb9562a080f2dcbc773b44075e436c15518dbbb972398501683fd5f2
C12 | sha | T5\cl965_heldout7b_apply_entry\exec\ACCEPTANCE_PLAN_CL965.md | 9eb6f77112d9be55947a8e966f99fa555c351b45124aca2534f98cf58507aaa3
C13 | sha | T5\cl965_heldout7b_apply_entry\exec\run_r1.py | 95da1870cc153ea4a1613cd2d501050348eaf6e63787a09b7ca257fe52e1b1ca
C14 | sha | T5\cl965_heldout7b_apply_entry\exec\launch_r1.sh | ea52c5e1a386853f649f9c02acbcd31e74d591b3e4aeefa810343f5bf4a58e86
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stdout.txt | de4a296dedd732557fadbe6e472123c40fede68860eecc68bd096427903fc9de
C16 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 43 | contains "越了范围：立即停下"
C17 | sha | T5\cl965_heldout7b_apply_entry\exec\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C18 | sha | T5\cl965_heldout7b_apply_entry\exec\protected_builder.py | 0f150125fc8a3164a14a92e4a20814716bc783e43abf3fb68e0dc37e8f7c0def
N01 | nocode | 本轮范围、SSH 时间和观察状态、草稿与验收进度
N02 | nocode | 本机检索与命令扫描的执行记录、停止与裁定请求
```
