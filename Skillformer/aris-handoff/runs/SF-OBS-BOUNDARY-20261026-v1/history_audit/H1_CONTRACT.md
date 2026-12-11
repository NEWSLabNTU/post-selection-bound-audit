# 历史审计 H1（本地项目树只读扫描）执行合同（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`H0_PASS / H1_NOT_AUTHORIZED`。日期：2026-10-28。

依据：方案第 6 版 `HISTORY_AUDIT_PLAN_20261028_161525_v6.md` 第 9 节第 2 步。批准对象是复审通过的工具 SHA-256 加上第 7 节的具体命令。在你单独、明确批准之前，不会执行任何一条命令。H2（读本地 mini）不在本合同范围内，之后另行请求。

## 0. 本合同绑定的版本

| 文件 | SHA-256 |
|---|---|
| `aris-handoff\tools\history_audit_v1.py`（经 stdin 运行的唯一程序；复审 039 PASS） | `a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d` |
| `aris-handoff\tools\test_history_audit_v1.py`（67 项合成测试） | `2d91211f01b5c9b7317b833e81e76309b67793c0cd4e9094ca4ce012d1aafab3` |
| 方案第 6 版 `history_audit\HISTORY_AUDIT_PLAN_20261028_161525_v6.md` | `4e148a33f02038ae76163fa1bab725a9eb1cc156934e0b106df670c790a01e7b` |
| 冻结配置 v3 `history_audit\audit_config_v3.json` | `60c7113be5820ca341e784fd444cdb067df94d7419f1319ba0b2c259efd7f2a4` |
| 当前 policy `config\execution_policy.json`（H1 未授权） | `6b4a55e17582eee00d5b7545798e7a7da73f1ab8482a7de3f3a7532b464f8eae` |

- 工具会在读取配置之前，对它实际从 stdin 读到的字节计算哈希。如果与 `--tool-sha256` 不一致，或者 stdin 不是普通文件（例如管道），立即以退出码 2 停止，不碰项目树。
- 配置文件里固定了方案、父日志清单、历史账本、pilot 账本和 P0 清单的哈希，任何一项不一致都会停止。
- 改动任何一项，都要重新生成本合同，再交你审批。

## 1. 目的

只读扫描本地项目树 `/home/thsxw/real-Skillformer-master/real-Skillformer-master`，完成方案第 3 节的 A、B、C、E、F 步：
- 找出 606 个父日志的 ID 出现在哪些文件、哪些上下文里；
- 导出第 A 步所列代码和配置的结构骨架（数字遮盖）；
- 列出 git 历史里出现过的路径；
- 记录项目树以外的路径（只列出，不读取）。

扫描结果只是证据清单，不做分级。分级在 H3 完成，并且需要 H2 的 token 映射。

## 2. 读取与写入范围

- **读取：**
  - 项目树内的文件和文件名，不跟随指向项目树以外的符号链接；
  - 项目树里的 `.git`，只通过 `git log --all -m --name-status` 列出路径，不读 blob 内容；
  - `aris-handoff` 中被配置固定的几份清单。
- **不读：** mini 数据、服务器、网络，以及项目树以外的任何路径。
- **写入：** 只写 `aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\`，这个目录已建好，目前是空的。项目树一个字节也不写。git 以 `GIT_OPTIONAL_LOCKS=0` 运行，不取锁，也不刷新索引。
- **输出中没有：**
  - 文件内容中的数值；
  - 内容片段。
- **输出中有：**
  - 文件路径和文件名，按原样写入。其中个别文件名本身含有数字，例如 `epoch=52-val_loss=0.0449.ckpt`，这个名字已出现在 P0 资产账本中。
  - 第 A 步代码文件的原样副本。

## 3. 先做规模检查（ARIS SANITY_FIRST）

P0 清单只覆盖 git 跟踪和未跟踪、未忽略的文件，共 2,089 个、0.25 GiB。被 git 忽略的文件（检查点、缓存等）不在其中，所以项目树的实际大小未知。

扫描会把每个普通文件完整读一遍：256 MiB 以下的文件读取并解析，更大的文件只读取并计算哈希。读盘预算是 4 GiB，超出时整次运行会中止，而重跑需要重新审批。所以先用第 7 节的 H1-0 做一次只看元数据的规模检查：
- 用 `du` 统计项目树和 `.git` 的总字节数；
- 用 `find` 统计文件数和大于 256 MiB 的文件数。

输出只有这几个数字，不输出文件名，也不读文件内容。

## 4. 限界与 fail-closed

- **解释器：** WSL 系统 Python 3.10.12，参数 `-I -S -B`，工具经 `<` 重定向从文件传入（方案第 4 节）。
- **时间：** 外部 `timeout` 1,800 s（再加 5 s 强制结束）；工具内部截止时间 1,795 s。
- **读盘：** 预算 4,096 MiB，按 `/proc/self/io` 的 rchar 计，`.git` 的大小另行计入；超出即中止。
- **优先级：** `nice -n 19`、`ionice -c3`。
- **单文件：**
  - 单个文件出错时，只记录到该文件并从严分级，不会中止整次运行；
  - 只有安全问题、截止时间和读盘预算会中止整次运行。
- **一次只跑一个进程**（`MAX_PARALLEL_RUNS=1`），一律不自动重试。
- **覆盖保护：** 运行目录里已有结果时，以退出码 9 拒绝执行。

## 5. 对本机和另一主线的影响

- **读盘：** 本机 WSL 磁盘，最多约 4 GiB，以最低 CPU 和 I/O 优先级进行。预计几分钟到十几分钟，最长 30 分钟。
- **CPU 和内存：** 一个 Python 进程，单核。解析最大的 JSON 文件（约 95 MB）时，内存可能升到约 1–1.5 GB。
- **atime：** 被读文件的 atime 可能更新。atime 不作为任何证据（方案第 4 节）。
- **page cache：** 被读的页会进入 WSL 的页缓存。
- **写入：** 只写 `run01\`。
- **需要你确认的前提：** 运行期间（规模检查加扫描，最多约 40 分钟）没有进程写这个项目树。如果文件在扫描中被改动，工具会把它记为“读取时文件被更换”，审计就不完整，需要重跑。

## 6. 放行条件与停止规则

1. 本地测试通过（Windows 和 WSL），复审 039 PASS（same-family provisional）。已满足。
2. 你确认第 5 节的前提，并且现在可以跑低优先级的本地读盘。
3. 你明确批准第 7 节的命令。
4. **H1-0 之后的停止规则（事先写定）：** 满足下面两条，才执行 H1 扫描：
   - 项目树（含 `.git`）总字节数不超过 3.5 GiB（给 4 GiB 预算留 0.5 GiB 余量）；
   - H1-0 退出码为 0，`census.txt` 正好有 4 个数字，`census.stderr.txt` 为空。

   不满足时就停下，把数字报告给你，并起草修改建议，例如调整读盘预算，或者把某些被忽略的大文件目录改为只记文件名。由你决定，不自动放宽。
5. 执行前，我先把授权写入新版 `execution_policy.json`，然后再次核对 `run01\` 为空。执行后立即重新上锁。

## 7. 待批准的命令

两条命令都由我在 Git Bash 中执行（`MSYS_NO_PATHCONV=1`，防止路径被改写），都在 WSL 中运行，只使用绝对路径，都带覆盖保护（退出码 9）。

**H1-0 规模检查（只读元数据，最长约 10 分钟，通常几秒）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'R=/home/thsxw/real-Skillformer-master/real-Skillformer-master; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01; cd "$O" || exit 9; [ -e census.txt ] && exit 9; { printf "tree_bytes_incl_git "; timeout 300s nice -n 19 ionice -c3 du -sbx "$R" | cut -f1; printf "git_bytes "; timeout 300s nice -n 19 ionice -c3 du -sbx "$R/.git" | cut -f1; printf "regular_files "; timeout 300s nice -n 19 ionice -c3 find "$R" -xdev -type f | wc -l; printf "files_over_256MiB "; timeout 300s nice -n 19 ionice -c3 find "$R" -xdev -type f -size +256M | wc -l; } > census.txt 2> census.stderr.txt'
```

**H1 扫描（只在第 6 节第 4 条满足时执行）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01; cd "$O" || exit 9; [ -e scan ] && exit 9; [ -e scan.stdout.json ] && exit 9; timeout --signal=TERM --kill-after=5s 1800s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - scan --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v3.json --config-sha256 60c7113be5820ca341e784fd444cdb067df94d7419f1319ba0b2c259efd7f2a4 --root /home/thsxw/real-Skillformer-master/real-Skillformer-master --out "$O/scan" --tool-sha256 a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v1.py > scan.stdout.json 2> scan.stderr.txt'
```

**退出码：**
- 0：成功；
- 2：工具 fail-closed（哈希不符、配置不符、安全、截止时间或读盘预算）；
- 124 或 137：超时；
- 9：运行目录已有结果，拒绝覆盖；
- 其他非 0 值也都算失败。

不管成功还是失败，结果都会如实报告。批准只覆盖这两次运行；如需重跑，要换新的运行目录，并重新审批（方案第 9 节第 5 条）。

## 8. 输出与本地验收

- **H1-0：** `run01\census.txt`（4 个数字）和 `census.stderr.txt`。
- **H1：**
  - `run01\scan.stdout.json` 和 `scan.stderr.txt`；
  - `run01\scan\` 目录：`scan_summary.json`、`hits.jsonl`、`containers.csv`、`git_paths.json`、`id_token_order.json`、`unreadable.json`、`uncovered_paths.json`、`unexamined_result_files.json`、`allowlist_exempt_keys.json`、`exports_index.json` 和 `exports\`。
- **验收条件（全部满足才算 H1 完成）：**
  1. 退出码 0；
  2. `scan_summary.json` 存在，并且其中：
     - `tool_sha256` 等于第 0 节的工具哈希；
     - `provenance.config_sha256` 等于配置 v3 的哈希；
     - 读盘计数不超过 4,096 MiB；
     - 耗时小于 1,795 s；
     - `numbers_from_file_content_written` 为 false；
  3. `git_status` 为 `ok` 或 `no_git_directory`。其他值不算失败，但审计结论会标为“不完整”；
  4. `unreadable.json` 和 `unexamined_result_files.json` 的数量如实报告；
  5. `uncovered_paths.json` 中项目树以外的路径只列出，再停下来问你（方案第 9 节第 6 条）。
- 只有当 `H3_REPORT_NOTES_20261028_165800.md` 中的报告事项将来全部写进 `AUDIT_REPORT.md`，H3 才算完成。

## 9. 之后的步骤（本次不请求）

- **H2：** 读取本地 mini 的 `lidar_pc.token` 和 `log.logfile`，需要你单独确认读取期间没有进程写入本地 mini，并单独批准。
- **H3：** 在本地分级并写报告，如有需要，起草 `AMENDMENT_REQUEST.md`。
- **之后：** 由你决定是否接受审计结论、是否冻结角色。
