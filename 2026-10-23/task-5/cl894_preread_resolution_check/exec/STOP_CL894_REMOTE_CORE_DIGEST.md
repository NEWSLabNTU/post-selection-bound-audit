# CL894 停止记录：241 的 core.py 摘要与派发绑定不同

级别 1 - 开发集替身分组测算尚待执行；重新绑定正确版本后可重做前置核对。
Action: none

## 第 0 步

1. 派发文件摘要与用户提供的值一致。旁置 CLAIMS 回执记录同一摘要，末行为 `RESULT: PASS`。逐项复核 C01–C11 的本机摘要和执行绑定，观察 11 项相符，期望 11 项相符。[C01][C02][C03][N01]
2. 既有 SSH #5570 记录的远端 `core.py` 摘要与此次 C06 不同。本次使用派发指定的第 6 节唯读前置查询，重新读取指定远端路径的摘要以确认现况。[C04][C05][C06]

## 241 唯读前置核对

SSH #5603 在 2026-12-04 19:19:26（台北）取得输出，SSH 返回码 0。核对范围为派发第 6 节指定的三个程序。预期三个摘要相符，观察两个相符。[C01][C06][C07][C08][C09]

| 文件 | 派发期望（SHA-256） | 241 观察（SHA-256） | 比较 |
| --- | --- | --- | --- |
| `cl162/core.py` | `44d0ecd49766…`（C06 完整值）[C04] | `933547dfeb81…`（SSH #5603 完整值）[C06] | 不同 |
| `cl162/report.py` | `96f859966533…` [C10] | `96f859966533…` [C07] | 相同 |
| `inputs/stat_inference.py` | `f102a34b8bc0…` [C11] | `f102a34b8bc0…` [C08] | 相同 |

资源观察为总内存 125 GiB、可用 87 GiB、交换空间 0。两张 GPU 分别使用 12,840/32,607 MiB 和 20,551/32,607 MiB，利用率分别为 100% 和 15%。指定特征目录和任务父目录均存在。查询脚本是 `preflight.sh`。[C12][C13][N01]

按派发第 6 节「不同即停」与核对纪律 v4 停止。未上传 CL259 数据，未解析逐窗收益，未执行 Q1–Q5 或带的计算，未读取真值或追加开发集真值访问日志。验收计划、测算结果与运行用时和峰值内存均未产生。待重新明确远端 `core.py` 的版本绑定。[C01][C06][C12][C14][N01]

## 前提清单与扫描范围

| 角色 | 文件或范围 | 对应内容 |
| --- | --- | --- |
| 前提 | CL894 派发及相邻 CLAIMS、核对纪律 v4 | 任务范围、绑定、停止条件 |
| 前提 | CL891 报告、CL889 裁定、CL259 三个逐窗文件和 SUMMARY、三个本机代码文件、SSH 包装器 | C01–C11 的本机绑定。本机逐窗文件与汇总以整文件摘要核对 [C01] |
| 前提 | SSH #5603 的 `request.txt`、`stdout.txt`、`stderr.txt`、`meta.json` | 唯读查询范围、输出、时刻和返回码 |
| 背景 | SSH #5570 的 `stdout.txt`、CL247 `config_real.json` 内相关摘要行 | 既有远端版本记录 |
| 工具 | research-core、本机 `preflight.sh`、提交检查 v5 | 执行纪律、唯读查询、停止记录核对 |
| 待取得 | 与裁定一致的远端 `core.py` 绑定，之后才能编定验收计划、上传输入、启动测算 | 第 6 节代码摘要前置核对停止 |

Codex 手工扫描范围为本会话命令、补丁和 SSH #5603 请求原文。远端操作是资源、摘要和目录的唯读查询；本机写入为 `exec` 下的查询脚本、停止记录和提交回执及包装器日志。未使用子代理。[C12][N01]

```claims
C01 | sha | T5\cl894_preread_resolution_check\DISPATCH_CL894_PREREAD_RESOLUTION_CHECK.md | 11df17139359123cb49a87eaee214654c8fe5e646c356c85c7a96c5e91e6c706
C02 | output | T5\cl894_preread_resolution_check\CLAIMS_DISPATCH_CL894_PREREAD_RESOLUTION_CHECK.txt | regex ^RESULT: PASS$ | exactly 1
C03 | output | T5\cl894_preread_resolution_check\CLAIMS_DISPATCH_CL894_PREREAD_RESOLUTION_CHECK.txt | regex ^draft sha256 after fill: 11df17139359123cb49a87eaee214654c8fe5e646c356c85c7a96c5e91e6c706$ | exactly 1
C04 | sha | T5\cl162_policy_pipeline_code\code\cl162\core.py | 44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5570_10.4.42.241\stdout.txt | regex ^933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60  .*/cl162/core\.py$ | exactly 1
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5603_10.4.42.241\stdout.txt | regex ^933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60  .*/cl162/core\.py$ | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5603_10.4.42.241\stdout.txt | regex ^96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa  .*/cl162/report\.py$ | exactly 1
C08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5603_10.4.42.241\stdout.txt | regex ^f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df  .*/inputs/stat_inference\.py$ | exactly 1
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5603_10.4.42.241\stdout.txt | regex ^2026-12-04T19:19:26\+08:00$ | exactly 1
C10 | sha | T5\cl162_policy_pipeline_code\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C11 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C12 | sha | T5\cl894_preread_resolution_check\exec\preflight.sh | b8c39be9c8675dd015789678c4270dacbe12abe6975765baba2198fee7ff89d2
C13 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5603_10.4.42.241\stdout.txt | regex ^Mem:\s+125\s+35\s+4\s+1\s+85\s+87$ | exactly 1
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 执行记录和未到达的交付阶段
```
