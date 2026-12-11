# CL887 r2 重连后的停止记录

级别 1 - 开发集无标签计数未产出。恢复需先裁定行索引验收条件，再按同一科学定义重做。
Action: none

## 第 0 步与远端前提

1. 派发摘要与用户提供的值相符，原 CLAIMS 回执末行为 PASS，15 项本机摘要与执行绑定相符。首次连接超时已在前次停止记录留存。用户确认 VPN 重连并要求重试。[C01][C02][C03][N01]
2. SSH #5564 于 241 时钟 17:28:52（UTC+08:00）取得唯读输出。125 GiB 总内存、90 GiB 可用、无交换空间。GPU 0 占用 9912/32607 MiB、使用率 100%，GPU 1 占用 20551/32607 MiB、使用率 0%。三个账本头部、三个逐窗 CSV 和 `config_real.json` 指定的五个 v1.2 源文件摘要相符。特征与缓存目录存在，任务输出目录当时不存在。[C04][C05][N01]
3. SSH #5565 定位账本读取模块 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/cl131/ledger.py`，完整 SHA-256 见 #5564 原始输出及 C06。模块连带导入缓存相关代码，计算脚本用独立的逐窗 NPZ 读取和摘要检查。SSH #5566 确认每个账本清单 2915 行，并记录清单和三个特征索引文件的摘要。冻结 `Dev` 源码对 `index_oi.npy` 使用 `idx[:, 0]`、`idx[:, 1]`、`idx[:, 2]`，这些语句未要求文件总列数为三。[C06][C07][C08][N01]

## 验收计划与实跑结果

4. 验收计划和计算脚本在第一次替身与实跑之前分别记录摘要。P1–P5 的本机替身输出留存，预先指定的错例均按计划失败。P1 对计算脚本检查，观测禁止项为空；插入一个真值对象调用的错例返回该调用。P2–P5 的实数验收尚未到达。[C09][C10][C11][N01]
5. SSH #5567 校验计算脚本与配置摘要，随后启动 PID 933849。运行范围限任务新目录，CPU、`nice -n 19`，数值线程环境变量设为 1。远端运行从 17:33:47 到 17:33:48，进程退出码 1；实测 0.77 秒，峰值常驻内存 89,076 kB，`results.json` 为空。[C12][C13][C14][C15][N01]
6. 第一次实跑停止于 `replacement index size`：观察 `(1647996, 4)`；脚本预期 `(1647996, 3)`。行数一致。执行方误将 v1.2 使用的三个字段写成了整个索引必须有三列的前置检查。按派发「检查不过即停报」保留结果。没有修改实数验收判据，也没有重跑计数。[C07][C11][C14]
7. 中止发生在 `read_layout`，生成结果的 `count_seed` 尚未进入。远端仅做逐窗 CSV 摘要核对，未解析其中数据。没有打开真值、标签表或解锁文件，本次没有新增开发集真值访问日志条目。现有交付为停止记录、机器可读的输入配置、脚本、验收计划与原始输出。[C11][C14][N01]

## 自有状态查询修复

SSH #5568 的查询脚本误用 `run.pid`，在读取 PID 时失败，未到达进程或结果查询。部署脚本实际写入 `supervisor.pid`。依据首个错误原文与部署记录，只修正两处 PID 文件名，另存 `readback_r2.sh`；新查询 #5569 取得同一次实跑的终态。保留新旧查询及两份原始回执。[C12][C14][C16][C17][C18][N01]

## 前提文件、工具与未取得项

| 角色 | 文件或范围 | 支撑陈述 |
|---|---|---|
| 前提 | 派发 r2、相邻 CLAIMS、前次停止记录、核对纪律、ENVIRONMENT | 1、6、7 |
| 前提 | CL247 配置、报告表 A4、规格、运行代码和两个核心代码、三个逐窗副本及远端 SHA 记录、阶段二登记 | 1、2、4。配置和代码相关片段已读，逐窗副本只验摘要 |
| 前提 | SSH #5564–#5569 各编号目录中的 `request.txt`、`stdout.txt`、`stderr.txt`、`meta.json` | 2、3、5–7。服务器命令的完整原文和时间见各自回执 |
| 前提 | `count_overlap.py`、`input_hashes.json`、`ACCEPTANCE_PLAN.md`、`records/synthetic.txt` | 4–7 |
| 背景 | CL248 补充 02 报告和开发集访问日志的先例 | 7 |
| 工具 | research-core、SSH 包装器、提交检查 v5 与 README、本任务查询、生成配置、替身、部署和取回脚本 | 执行与证据留存 |
| 待取得 | 实数 P2–P5 验收和第 2 节所有计数与距离 | 实跑提前退出 |

Codex 手工扫描覆盖本会话命令、补丁、SSH #5564–#5569 的请求定义。远端唯读命令限于派发命名路径与本任务程序状态。部署写入限于新建的 `/home/thsxw/cl131/cl887_flip_overlap`。本机写入为 `exec/` 下的脚本、配置、报告和记录及包装器日志。未使用子代理。[C12][C16][C17][N01]

初次提交检查回执保留。报告的账本读取模块摘要正文改为指向保留完整摘要的 SSH 输出及 C06，未改实质或验收条件。[C06][N01]

```claims
C01 | sha | T5\cl887_flip_definition_overlap_count\DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md | bc8b1022c7b0d60fdf4d789d05e3919c3d780d104fcdd1f0dbcf574e96bf1c09
C02 | output | T5\cl887_flip_definition_overlap_count\CLAIMS_DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl887_flip_definition_overlap_count\exec\STOP_CL887_STEP1.md | 77ce7d3337a937eb0a0ffa7c1c478b8984f1d410c27531baa82d6e7892e200e8
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5564_10.4.42.241\stdout.txt | regex ^2026-12-04T17:28:52\+08:00$ | exactly 1
C05 | sha | T5\cl247_bias_audit_native_rerank\code\config_real.json | 391d9aff413b3f0ca0a57207b66178d7f983587511c842c4b9e40840f6659194
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5564_10.4.42.241\stdout.txt | regex ^45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5  .*/ledger\.py$ | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5566_10.4.42.241\stdout.txt | regex self\.row_o = idx\[:, 1\] | exactly 1
C08 | sha | T5\cl887_flip_definition_overlap_count\exec\input_hashes.json | 1565af5780071ff5b1121418a94288d3718e9c6e5d1cad757cddae4ff47f6616
C09 | sha | T5\cl887_flip_definition_overlap_count\exec\ACCEPTANCE_PLAN.md | 3706059f5c851da145c42dbb90cdf2a1e90b82dc98ee9f6fd223a235d9c13d6d
C10 | sha | T5\cl887_flip_definition_overlap_count\exec\records\synthetic.txt | 2d38158d31841db30631d00bab62a963d250ef47218a980133a043bb8bc7bb5a
C11 | sha | T5\cl887_flip_definition_overlap_count\exec\count_overlap.py | 2f5ef5b52423504d4f64135cbeb299ac0beeffe3a8c6fd5b85e4571bfb28ef31
C12 | sha | T5\cl887_flip_definition_overlap_count\exec\deploy.sh | a3aac58f3583f23ee1867ed3464b12181dbfb58c842140626285dba269665de7
C13 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5567_10.4.42.241\stdout.txt | regex ^started supervisor pid 933849$ | exactly 1
C14 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5569_10.4.42.241\stdout.txt | regex ^ValueError: replacement index size: observed \(1647996, 4\); expected \(1647996, 3\)$ | exactly 1
C15 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5569_10.4.42.241\stdout.txt | regex Maximum resident set size \(kbytes\): 89076 | exactly 1
C16 | sha | T5\cl887_flip_definition_overlap_count\exec\readback.sh | d9c90b4f6b6b3ed1a9c1f18d025863a13612053cfb534e5303f18e3d4f5aa9a6
C17 | sha | T5\cl887_flip_definition_overlap_count\exec\readback_r2.sh | 500fa8bb001752327f4bf793e5cca0969022da5044cf0656eb11d8c933a6e5eb
C18 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5568_10.4.42.241\stderr.txt | regex ^cat: run\.pid: No such file or directory$ | exactly 1
N01 | nocode | 执行记录、任务范围与待取得的交付项
```
