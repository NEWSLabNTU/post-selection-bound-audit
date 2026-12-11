# CL v0.97 固定路径、读取范围与写域

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`CTRL` = `P/runtime/task_CL75_h5_serial`；`CODE` = `P/code/task_CL83_h5_serial_v4_1`；`OUT` = `P/data/h5/train-s02-batch-0001-autobot-full`；`TOKEN` = `675f6a5dba724b13a7c382cb01884083`；`LDIR` = `CTRL/acceptance/TOKEN/run-launcher-1793457600000000000`。

三个门的共同点：`<python> -B -I -S -`，SSH 命令行不含产物路径，一次 SSH，无重试，先 `nvidia-smi`。文件只用 `'rb'` 读，并经过精确允许清单和逐级 lstat。`0.h5`、`file_list.pkl`、`provenance.jsonl` 永不打开，只 stat。

## G1

| 类别 | 内容 | 上限 |
|---|---|---|
| **服务器写** | 只有 `CTRL/serial_config_c2r_v4_1_accept_0001.json`：`O_CREAT\|O_EXCL\|O_WRONLY`，0600 写入，fsync，`fchmod` 0444 | 固定 109,657 B |
| 读 | 目标是否存在；`CTRL/serial_config_c2r_v4_1.json`；`CODE` 16 个绑定文件（含 `unitraj_root`、`c_dir` 各一）与目录清单；`CTRL/acceptance/TOKEN` 与记录是否存在；`OUT` 树（只 stat，写前写后各一次）；本账号 `/proc` | 配置 16 MiB；单文件 SHA 64 MiB；树 5,000 条 |
| 子进程 | `load_config`：`<python> -B -I -c …`，cwd = `CTRL`，只读 | 输出 256 KiB |
| SSH 等待上限 | 1,800 s（提议，待批） | |
| 不写 | 代码目录、裁定文件、账本、`acceptance/`、`OUT` | |

## G3a

| 类别 | 内容 | 写入者 / 约束 |
|---|---|---|
| **服务器写：G3a 与 wrapper** | `CTRL/acceptance/TOKEN/`（`mkdir`，已存在即失败）；`LDIR/`；`LDIR/launch_spec.json`（0444）；`LDIR/wait_wrapper.py`（0444）；`LDIR/wrapper.log`；`LDIR/driver.stdout.log`、`driver.stderr.log`；`LDIR/started.json`；`LDIR/exit_record.json` | 全部排他创建，不覆盖、不删除。无运行中聚合上限 |
| **服务器写：驱动（计划 §1 原表）** | `TOKEN/run-<ns>/` 下的 plan、外壳 stderr、`expected_set.json`、`verification.json`、回执、`ACCEPT_RESIDUAL_REPORT.json`；`CTRL/acceptance/ACCEPTANCE_TOKEN.json` | 驱动和外壳；RLIMIT_FSIZE 只约束外壳内进程且只限单个文件 |
| 读 | 已部署配置与基底配置；回执；`OUT/checker_plan.json`、`OUT/identities.json`；绑定输入；`OUT` 树（前后各一次）；`0.h5` 的 stat；本账号 `/proc` 两次；RPC `status`；隔离账本（`mode=ro&immutable=1`）；`statvfs`；`CTRL`、`acceptance` 清单；背景项（meminfo、PSI、oomctl、systemctl show，只登记）；linger 的 stat、`logind.conf` 的 Kill 行（只登记） | |
| 启动 | wrapper：`<python> -B -I -S LDIR/wait_wrapper.py LDIR`；驱动 argv 按计划 §4.1，不带 `--ruling`，只写在 `launch_spec.json` 里 | wrapper 和驱动各自 `start_new_session`，stdin `/dev/null`，`close_fds`，cwd = `CTRL` |
| 观察 | 最多 120 s，每 5 s 读一次两个身份和退出记录 | 只读 |
| SSH 等待上限 | 7,200 s，含启动前检查，不含等待验收 | |
| 不做 | 不写 `OUT`、账本、`CODE`、已有配置；不发信号，不重启，不清理，不设远端定时器 | |

## G3b（服务器零写入）

| 状态 | 读取内容 | 上限 |
|---|---|---|
| 任何状态 | `launch_spec.json`、`started.json`、`exit_record.json`、`wait_wrapper.py`、三个日志；两个绑定 PID 的 `/proc/<pid>/stat`；`boot_id` | 记录 64 KiB；其他 2 MiB |
| `RUNNING` / 其他 UNKNOWN | 不再读别的 | |
| `EXIT_RECORDED` | `expected_set.json`、`verification.json` | 各 64 MiB |
| | `ACCEPT_RESIDUAL_REPORT.json` | 8 MiB |
| | `ACCEPTANCE_TOKEN.json` | 2 MiB |
| | plan、外壳 stderr、回执 | 各 2 MiB（工具自定） |
| | TOKEN 目录树清单、`acceptance` 与 `CTRL` 清单、RPC `status`、`OUT` 树（只 stat）、`CODE` SHA | |
| UNKNOWN，记录缺失且驱动已不在，或身份矛盾且驱动已不在 | 同上但**不读 `OUT` 树和 `CODE`**，结果不能算通过 | |

run 目录必须恰好一个，否则不选、不读。超限不读内容，读取中变化不发送内容，都记不完整。SSH 等待上限 7,200 s（提议，待批）。

## 本机写域

只在 `D:\Codex\2026-10-23\task-5\cl97_0001_accept_g1_g3\` 内：

- `evidence\local_scan\`：只读列表，不带 `--confirmed` 也会写。
- `evidence\g1\attempt_01\`、`evidence\g3a\attempt_01\`。
- `evidence\g3b\read_NN\attempt_01\`，其中 `files\` 放取回的文件。

其余目录只读。G4 的本地登记簿不由这些工具写。

## 退出码

| 码 | G1 | G3a | G3b |
|---|---|---|---|
| 0 | 已部署、写后核通过、`load_config` 返回 0 | **只表示取得启动回执** | 三条件成立且本次树值相符 |
| 1 | SSH 结果不明 | SSH 结果不明，**算已尝试，不得再启动** | SSH 结果不明 |
| 2 / 3 / 4 / 5 | 参数 / 本地核 / attempt 已存在 / 停在本地列表 | 同左（3 含 G1 未记 `deployed_ok`） | 同左（3 含 G3a 没有 attempt） |
| 6 | 写前核不过，未写 | 启动判定不过，未启动 | 运行中 |
| 7 | 写入或写后核失败，文件原样保留 | 已尝试但没有可用回执 | 未知 |
| 8 | 已部署，`load_config` 失败 | — | 已有退出记录，但三条件未全成立 |
