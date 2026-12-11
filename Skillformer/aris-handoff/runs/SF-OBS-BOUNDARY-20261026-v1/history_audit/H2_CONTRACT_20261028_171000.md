# 历史审计 H2（本地 mini 元数据）执行合同（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`H1_COMPLETED / H2_NOT_AUTHORIZED`。日期：2026-10-28。

依据：方案第 6 版第 9 节第 3 步和第 11.7 节。批准对象是复审通过的工具 SHA-256 加上第 6 节的具体命令，并且需要你确认读取期间没有进程写入本地 mini。在你单独、明确批准之前，不会执行。

## 0. 本合同绑定的版本

| 文件 | SHA-256 |
|---|---|
| `aris-handoff\tools\history_audit_v1.py`（与 H1 相同；复审 039 PASS） | `a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d` |
| 冻结配置 v3 `history_audit\audit_config_v3.json` | `60c7113be5820ca341e784fd444cdb067df94d7419f1319ba0b2c259efd7f2a4` |
| H1 产出 `run01\scan\hits.jsonl`（H2 的输入） | 执行前记录，并写入 `mini_map_summary.json` 的 `provenance.hits_sha256` |

工具会先核对它实际从 stdin 读到的字节，再核对配置哈希，任何一项不符都会停止。

## 1. 目的

为 H1 中出现的 16 位 token 和 12 位前缀建立“token → 父日志”的映射，用于 H3 分级和阳性对照 1。结果称为“logfile 关联”，弱于阶段 B 的完整元数据核验，不能替代后者（方案第 11.7 节）。

## 2. 读取范围

- **mini 根目录：** `/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`。根目录的每一级都不得是符号链接；DB 必须正好 64 个，否则在读取任何 DB 之前就停止。
- **SQLite 读取方式：** 以 `mode=ro&immutable=1` 打开，并用列级授权器限制。只允许读两列：`lidar_pc.token` 和 `log.logfile`。每个 DB 必须恰好有 1 行 `log`。
- **H1 输入：** `run01\scan\hits.jsonl`，只用其中的 ID。
- **不读：**
  - 任何其他列，包括时间戳、位姿、标注和传感器文件名；
  - 项目树、服务器和网络。
- **写入：** 只写 `run01\map\`（`token_map.csv`、`mini_identity.csv`、`mini_map_summary.json`）和 `run01\map.stdout.json`、`map.stderr.txt`。

## 3. 限界与 fail-closed

- **时间：** 外部 `timeout` 600 s（再加 5 s 强制结束）；工具内部截止时间 595 s。
- **读盘：** 预算 2,048 MiB，按 rchar 计。
- **估计读盘：** 约 0.5–0.7 GB。依据有两项：
  - 阶段 B 读 489 条 recording 的同类列，共 3.59 GB，约每条 7.3 MB；64 个 DB 约 0.5 GB；
  - `hits.jsonl` 约 0.15–0.2 GB。
- **优先级：** `nice -n 19`、`ionice -c3`。
- **其他：** 一次只跑一个进程，不自动重试；运行目录已有结果时，以退出码 9 拒绝。

## 4. 对本机的影响

- 读盘约 0.5–0.7 GB，最低优先级，预计一两分钟，最长 10 分钟。
- 单个 Python 进程。
- mini DB 的 atime 可能更新，内容不变（immutable 只读打开）。

## 5. 放行条件

1. 你确认：读取期间（最多约 10 分钟）没有进程写入本地 mini。
2. 你明确批准第 6 节的命令。
3. 执行前，我先把授权写入新版 `execution_policy.json`，核对 `run01\map` 不存在，并记录 `hits.jsonl` 的哈希。执行后立即重新上锁。

## 6. 待批准的命令

由我在 Git Bash 中执行（`MSYS_NO_PATHCONV=1`），在 WSL 中运行：

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01; cd "$O" || exit 9; [ -e map ] && exit 9; [ -e map.stdout.json ] && exit 9; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - mini-map --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v3.json --config-sha256 60c7113be5820ca341e784fd444cdb067df94d7419f1319ba0b2c259efd7f2a4 --mini-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini --hits "$O/scan/hits.jsonl" --out "$O/map" --tool-sha256 a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v1.py > map.stdout.json 2> map.stderr.txt'
```

**退出码：**
- 0：成功；
- 2：工具 fail-closed（哈希、配置、DB 数量、符号链接、授权器、`log` 行数、截止时间或读盘预算）；
- 124 或 137：超时；
- 9：拒绝覆盖。

批准只覆盖这一次运行。

## 7. 本地验收

全部满足才算 H2 完成：
1. 退出码 0；
2. `mini_map_summary.json` 中：
   - `tool_sha256` 等于第 0 节的工具哈希；
   - `provenance.config_sha256` 等于配置 v3 的哈希；
   - `provenance.hits_sha256` 等于执行前记录的 `hits.jsonl` 哈希；
3. `databases` 等于 64，`columns_read` 恰好是 `lidar_pc.token` 和 `log.logfile`；
4. 读盘不超过 2,048 MiB；
5. `mini_identity.csv` 中每个 DB 的 logfile 都与文件名一致；不一致的如实报告。

## 8. 之后的步骤（本次不请求）

H3 在本地运行 grade，只读 `run01` 的产出和配置引用的清单，不读真实数据。按方案第 5、6 节分级，按 `H3_REPORT_NOTES_20261028_165800.md` 写 `AUDIT_REPORT.md`，交你审阅。
