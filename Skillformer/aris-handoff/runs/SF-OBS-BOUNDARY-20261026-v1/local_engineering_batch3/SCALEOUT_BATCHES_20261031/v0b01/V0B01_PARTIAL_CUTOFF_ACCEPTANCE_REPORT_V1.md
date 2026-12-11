# v0b01 cutoff 部分批次工程验收报告 v1

结论：已验证前 30 个父日志的工程证据，状态为 `PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY`。原计划 40 个，因 `cooldown reaches the start cutoff` 干净停止；剩余 10 个仍为 `NOT_STARTED`。这不是整批 PASS，不登记 batch-extract result，不释放 `v0b01-hold`。

## 固定边界

- role/batch：`V0 / v0b01`；固定 plan SHA `64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147`。
- pre-run ledger revision 6 SHA `a19669b7cf0664a5e81902d205a4949118f2574683ce21a751314c0f86281821`。
- post-run ledger revision 66 SHA `8169adf659a4b2ed34e426c30b0827bb8deabad6f07932cdb09017d92a743345`，恰好等于 30 个父日志、每个两次状态转换。
- batch summary SHA `70b7d9dd7aee7977a04879131a59394b99ed8832144c1e2763792929291e723a`，`unclosed_running_parent=null`，无重试或自动清理。
- validator v4 SHA `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`，退出码 `0`。

## 验收结果

- 30/30 accepted-prefix worker 回执、worker stdout/stderr、handshake、limits 和 worker request 绑定均通过；30 个 worker stderr 均为空。
- 每条 `worker_argv → worker_request(path, SHA) → extraction_argv` 绑定通过；每条 extraction argv 中 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空。
- records/exclusions/extractor-grid 合计为 `25,935 / 4,298 / 30,233`，逐父日志均满足 `records + exclusions = extractor grid`。
- 物理读、rchar、输出合计分别为 `41,367,625,728 B / 244,324,043,757 B / 4,441,088,196 B`。
- 单父日志最大 read/rchar/output 上限比例分别为 `0.356089 / 0.425202 / 0.705946`；最大 RSS `1,452,452 KiB`；GNU 提取墙钟合计约 `4,096.29 s`。这些是工程量，不作科学解释。
- 30 条 SSH 的本机起止为 `14:19:28.199322–17:24:22.912048+08:00`；固定 offset 推算服务器时钟为 `14:15:26.199322–17:20:20.912048+08:00`。逐条时间、等待和样本在 `V0B01_SSH_GATE_TIMING_REPORT_V1.json`。
- policy 已在证据读取前重新上锁：SHA `7dc89d15e0e4546d70b353fc7f1c43d82abd93ed249a3fc9daa10c8b10eac3f4`，`execution_forbidden=true`、active action null、授权开关全 false；control-upload 已 PASS，batch-extract 为 `PENDING_EVIDENCE_INTERPRETATION`。

## 剩余 NOT_STARTED 父日志

1. `2021.06.15.14.48.10_veh-38`
2. `2021.06.15.15.06.36_veh-47`
3. `2021.06.15.17.10.27_veh-47`
4. `2021.06.15.17.59.36_veh-38`
5. `2021.06.17.11.59.07_veh-38`
6. `2021.06.17.14.05.18_veh-38`
7. `2021.06.17.17.00.28_veh-38`
8. `2021.06.29.13.53.51_veh-26`
9. `2021.06.29.14.49.56_veh-38`
10. `2021.06.29.16.05.06_veh-26`

下一步只能从已验证的 revision 66 新建计划；不得把本次停止当作失败父日志重试，也不得自动清理。本报告不授权下一批、K、A4、loader、GPU 或训练。

## 本地证据 SHA

- evidence assembler：`prepare_v0b01_partial_acceptance_evidence_v1.py` — `3ae322e944ac3e0fa6b0466977fd9ea3c4b74f75974fe5d60b618ecf31a58fe6`。
- acceptance spec：`db795c87af81c31ee9ccdbf59197f5aa77d587091e69a057384c6ccb6a9199d2`。
- worker chain check：`8b46bb3c402691d60cd787c96bf57a371a6d8a1751eb9d037d6c8d3b91f21c5b`。
- validator result：`622256a9b6dd1475c4b75522aa40e88c060eba17a38e14344da18f5d26b7ce46`。
- per-SSH timing report：`ded5c7cfdb2b1f316c7f21ac275f3cc96e33629cc7c45774b5b7df614dda0cc1`。
