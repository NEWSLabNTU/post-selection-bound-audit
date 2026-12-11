# CL254 停工报告 01：第 1 步清点有两项与规格不符

派发：`PROMPT_CL254_v1_1.md`（`fd7ce72c219f42d463aec1600ec06d958837d1af0656912745456ca7ef35c828`）。规格：`SPEC_CL254_v1_1.md`（`a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`）。执行：Claude Code 会话，2026-11-18 01:39–01:44（+08:00，241 时钟）。

依派发"任何一项不符就停下报告"与"规格与现场对不上时停下报告，不要猜"，停在第 1 步。第 2–7 步都没有开始。

## 1. 不符项

### 1.1 训练 H5 不在 241 上

- 种子 2、种子 3 的 `job_payload` 各有 20 个 `roots`，`h5_dir` 都形如 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-00NN-autobot-full[-r2]`。20 个目录在 241 上都不存在（`os.path.isdir` 20 / 20 为 False）。
- 父目录 `/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder` 存在，但是空的，修改时间 2026-11-15 12:30:41（+08:00）。
- `/mnt/evo/thsxw/unitraj_av2_v1` 整个目录现在 63G（其中 dev H5 `0.h5` 为 23,043,800,111 字节）。同一卷上 `/mnt/evo/thsxw/womd_train` 为 386G，其子目录创建于 11-15 10:52–16:49。
- 在 `/mnt/evo`、`/mnt/toshiba`、`/home/thsxw`、`/mnt` 下按名称 `train-s02-batch-00*` 与 `h5_trainorder*` 搜索（深度 7，只列名称），只找到上面那个空目录。搜索有深度限制，更深的位置没有查。
- 所以规格第 1 节"三颗种子实际读的训练 H5……都在 241"在现场不成立。总体 TR、T1 / T2 的 TR 部分、表 T10 / T3、E_T 都依赖训练 H5，无法在 241 上计算。

### 1.2 种子 1 的 `job_payload` 不在 241 上

- 241 上只找到两份：
  - `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job/job_payload.json`，SHA `56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e`（与 `SHA256SUMS_BOUND.txt` 所列相同）；
  - `/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/job/job_payload.json`，SHA `2a9fb6bedcdbdc093475e48be9de8ffe5b932b85ad8911b8df42ea39d71244ce`。
- 搜索范围：`/home/thsxw/unitraj_formal`、`/home/thsxw/cl131`、`/home/thsxw/cl133`（深度 8，名称含 `payload`），以及 `/home/thsxw`（深度 7，名称含 `job_payload` 或 `s20261006`，不含 `womd_training`）。`/home/thsxw/cl131/formal_s20261006/` 下有 `ckpt`、`cl182`、`code`、`gate`、`ledger`、`ledger_run.sh`、`out`、`t3`、`work`，没有 `job_payload`。
- 本机 `T5` 下也只有种子 2（`cl128_…`）与种子 3（`cl129_…`）的 `job_payload` 副本，没有种子 1 的。
- 所以规格第 1 节"三份清单逐项相同"只能核对两份。

## 2. 已完成的清点（都通过）

| 项目 | 结果 |
|---|---|
| 规格、派发、修订、绑定清单的 SHA | 与 `SHA256SUMS_SPEC_v1_1.txt` 相同；`SHA256SUMS_BOUND.txt` 为 `9283872a…` |
| `SHA256SUMS_BOUND.txt` 所列 14 个本机文件 | 14 / 14 相同 |
| 241 的 `cl131` 工具 `tools_sha256` | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`，与 CL248 `config_real.json` 相同 |
| 种子 2 与种子 3 的 `roots` | 各 20 个；`root_id`、`artifact_sha256`、`h_count` 逐项相同；`h5_dir` 也相同；`h_count` 之和 705,832（等于 `samples`） |
| 三本账本的 `HEADER.json` | SHA `7feb17bc…` / `26583fe3…` / `9657d50f…`，与 CL248 `config_real.json` 相同；`batch_size` 128，`matmul_precision` highest，`store` full |
| checkpoint 路径与 SHA（取自账本头部，本次未重算文件哈希） | 种子 1 `/home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt` `84e51bcd…`；种子 2 `/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt` `e5faf007…`；种子 3 `/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt` `2fc343be…` |
| `a3_783.csv` | 在 241 进程内重算 SHA 为 `b40aafc4…`；783 行，783 个不同的 `scenario_id`，`sdc_id` 全为 `ego` |
| 783 / 2,132 对应 | 缓存 `cache_v2` 有 2,915 个窗口（状态全为 `cached`），2,915 个不同的 `scenario_id`。`a3_783.csv` 的场景在缓存中找到 783 个，缺 0 个；其余 2,132 个。783 行的 `recording_id｜时间戳｜ego` 与对应缓存窗口的 `window_id` 集合相同 |
| ego 判定规则在 dev H5 上的验证 | dev H5 共 33,678 条记录，`scenario_id` 都在缓存中。`center_objects_id` 等于缓存 `sdc_id` 的记录恰为 2,915 条，取值全为 `ego`，覆盖 2,915 个场景，每个场景 1 条；这 2,915 条的组名与缓存的 `h5_group` 全部相同。整个 dev H5 中 `center_objects_id == 'ego'` 的记录也是 2,915 条 |

没有做的清点项（都需要训练 H5）：20 个根目录的 ego 记录数、只看历史的排除数、训练记录能否得到所属录制。

## 3. 本次读了什么，没读什么

- 没有读任何未来字段，没有构造 `H5Truth`，没有调用 `check_split`，没有向 `DEV_TRUTH_ACCESS_LOG.md` 追加条目。
- dev H5 只读了每条记录的 `center_objects_id` 与 `scenario_id` 的值。另外对一条记录列出了全部数据集的名称与形状（只取 `.shape`，包括未来字段的名称与形状，没有读它们的值）。
- 没有用 GPU，没有做任何前向。01:39 的 `nvidia-smi`：GPU0 已用 21,322 / 32,607 MiB，GPU1 已用 16,813 / 32,607 MiB。
- 241 上没有创建 `/home/thsxw/cl131/cl254_trainbias/`，没有写任何文件；`/mnt/evo` 上没有写。全部命令经 `ssh_log.py`，编号 #402–#406、#408（#407 属于并行的 CL253 会话）。#402 因脚本换行符为 CRLF 以 rc 127 结束，只输出了前半部分；#405 的 Python 段因环境变量过长没有运行，改在 #406 运行。
- 没有连 139、243。没有使用多代理编排。
- 本机新增文件：本报告，以及 `remote\` 下 6 个探查脚本与 1 个生成脚本。

## 4. 待审查方裁定的事项

1. 训练 H5 从哪里读。现场已知的事实：241 上没有；按 CL247 的记录，139 的 `/mnt/wd/thsxw/unitraj_av2_v1/data` 有一份 AV2 训练 H5（449G），但 139 上没有三颗 checkpoint；派发禁止连 139、243，也禁止复制训练 H5。
2. 种子 1 的 `roots` 清单以哪份文件为准。
