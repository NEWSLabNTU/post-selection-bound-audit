# 历史审计 R2（`/home/thsxw/real-Skillformer`）执行合同 修订 3（待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`PLAN_V7R1 / R2_READ_NOT_AUTHORIZED`。日期：2026-10-28。

本文件取代修订 2 `R2_CONTRACT_20261028_174000.md`（复审 042 判 PASS）和修订 1 `R2_CONTRACT_20261028_173000.md`（复审 041 判 PASS），两份原文件都保留。修订 2 吸收了复审 041 的非阻断意见：合并脚本改用加固后的 v2，写明 H3b 和合并的具体命令，读取 R2 之前先检查它是不是符号链接。

修订 3 只做两件事，不改任何代码：
- 把复审 042 要求在批准前加上的关卡写进来，包括 E2 标签的关卡和 H3b 的验收；
- 补上复审 042 指出的几处说明。

方案仍是第 7 版修订 1，规则不变。R2 在项目树以外，读取须你单独、明确批准。

## 0. 绑定的版本

| 文件 | SHA-256 |
|---|---|
| 工具 `aris-handoff\tools\history_audit_v1.py`（与 H1、H2 相同，不作修改） | `a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d` |
| 方案第 7 版修订 1 `history_audit\HISTORY_AUDIT_PLAN_20261028_172625_v7r1.md` | `c72ec301f594269486a4c235684c2a25754c037f8ac560798b620bd04050ca4a` |
| R2 冻结配置 `history_audit\audit_config_v5_r2.json` | `5abb152349e3849aa168711b41df9a3d4f65c041ab05616aa126e19b6f6d88ea` |
| R2 空 P0 清单 `history_audit\p0_manifest_r2_empty.json` | `a2da1482a5d7c8d3bc8c7aba34f2cfb4b66b0683006783f51200806e2ee62955` |
| 合并脚本 v2 `aris-handoff\tools\merge_history_grades_v2.py`（实现方案 15.6，在读取 R2 之前写定） | `c5902379105a673e05dd3da8a19cecaf101ff0c03173e2978208cf04c8cf1cf4` |
| 合并脚本 v2 的合成测试 `aris-handoff\tools\test_merge_history_grades_v2.py`（7 项） | `ba1d6a28ff9e556874f976c730806f4c8442efd101d258f9ab8f18584e743e9b` |
| 主项目树 E2 文件 `history_audit\run01\e2_labels_step_a.json` | `601176876c81de6af1b46e74ffe5a02cae9a7ebc0c195d2f985dfa4f022afac5` |
| 它的依据文件 `history_audit\run01\STEP_A_E2_BASIS_20261028.json`（其中的 `e2_file_sha256` 记录了上一行的哈希） | `885e57791ba507dbfad388ee939fa38c9dfc9f6a7d83f48438402589d5336c5f` |
| 主项目树分级汇总 `history_audit\run01\grade\grade_summary.json` | `ad27a816ba5005f37765ce7dc892ae121c03f2d11edd845088c4b2f55b7d419b` |
| 批准前的 policy `config\execution_policy.json`（R2 未授权） | 执行前重新记录 |

合并脚本 v1（`524d1903…`，复审 041 PASS）保留不用。

**与方案 15.6 的一处偏离（明确记录）：** 方案 15.6 写的是“证据文件数相加”，v2 改为按根目录分别记录（`evidence_files_main`、`evidence_files_r2`），以免早期副本中的相同文件被重复计数。复审 042 把 v1 和 v2 放在同样的输入上比较：两者的分级结果完全相同，v1 的合计正好等于两列之和。这一偏离会写进 `AUDIT_REPORT.md` 和 `AMENDMENT_REQUEST.md`。

除此之外，v2 新增的都是核对：
- 输入的归属：工具、两份配置，以及每份分级所绑定的扫描；
- 每份输入只读一次并据此计算哈希，全部计算完才写出；
- 有重复的父日志行，或 E2 标签不是日志名，就停止；
- 每个 E2 文件都要有一份依据文件，并且其中记录了这个 E2 文件的哈希；
- 证据文件数按根目录分开记录，并列出 U 和 E2 的来源；
- 两个根目录的 cache 顺序标记都写入汇总。

## 1. 读取与写入范围

- **H1b 读取：**
  - R2 内的文件和文件名，不跟随符号链接；
  - R2 的 `.git`：读取 `config` 和 `config.worktree`，检查 `objects/info/alternates`，为了计入读盘预算对 `.git` 做 `lstat` 遍历，再以 `git log --all -m --name-status` 列出路径。不读取任何对象的内容。
  - R2 中如果有 `.db` 或 `.sqlite` 文件，**只按原始字节扫描其中的 ID 字样，不会用 SQLite 打开**。这与读 mini 不是同一种读取。
- **H2b 读取：** 本地 mini 64 个 DB 的 `lidar_pc.token` 和 `log.logfile` 两列，以及 H1b 产出的 `hits.jsonl`。
- **写入：** 只写 `run01\r2\`（已建好，目前为空）和合并输出 `run01\merged\`。R2 和 mini 都不写。
- **输出内容：**
  - 文件内容中的数值和内容片段都不写出；
  - 文件路径和文件名按原样写出，名字本身含数字的也照原样写出。
- **规模：** R2 共 310,224,755 字节、91 个文件。超过 256 MiB 的文件只扫描文件名，读取全文只用来计算哈希；H1b 会报告这类文件的数量。

## 2. 限界

| 运行 | 外部超时 | 读盘预算 |
|---|---|---|
| H1b | 600 s | 1,024 MiB |
| H2b | 600 s | 2,048 MiB |

两者都以 `nice -n 19`、`ionice -c3` 运行，一次只跑一个进程，不自动重试。

## 3. 批准方式与前提

- **一次批准覆盖 H1b 和 H2b**，按顺序执行：只有 H1b 满足第 5 节的门槛条件，才执行 H2b。
- **需要你确认：**
  - 运行期间（合计最多约 20 分钟）没有进程写入 `/home/thsxw/real-Skillformer` 和本地 mini；
  - 现在可以跑低优先级的本地读盘。
- **执行前：** 把授权写入新版 `execution_policy.json`，有效期为批准后 60 分钟；然后再次核对 `run01\r2` 为空，以及第 0 节的全部哈希。
- **执行后：** 立即重新上锁。

## 4. 待批准的命令

**H1b：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'R=/home/thsxw/real-Skillformer; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/r2; [ -L "$R" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in scan scan.stdout.json scan.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - scan --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v5_r2.json --config-sha256 5abb152349e3849aa168711b41df9a3d4f65c041ab05616aa126e19b6f6d88ea --root "$R" --out "$O/scan" --tool-sha256 a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v1.py > scan.stdout.json 2> scan.stderr.txt'
```

**H2b：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/r2; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in map map.stdout.json map.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - mini-map --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v5_r2.json --config-sha256 5abb152349e3849aa168711b41df9a3d4f65c041ab05616aa126e19b6f6d88ea --mini-root /home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini --hits "$O/scan/hits.jsonl" --out "$O/map" --tool-sha256 a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v1.py > map.stdout.json 2> map.stderr.txt'
```

**退出码：**
- 0：成功；
- 1：未预料的错误；
- 2：工具 fail-closed（哈希、配置、根目录、DB 数量、符号链接、授权器、截止时间或读盘预算）；
- 9：拒绝覆盖；
- 10：运行目录不存在；
- 11：R2 是符号链接，没有读取任何内容；
- 124 或 137：超时。

批准只覆盖这两次运行。

## 5. 本地验收

- **H1b 的门槛条件**（全部满足才执行 H2b）：
  1. 退出码 0，stderr 为空；
  2. `scan_summary.json` 中：
     - `tool_sha256` 等于工具哈希；
     - `provenance.config_sha256` 等于 R2 配置 v5 的哈希；
     - `root` 等于 `/home/thsxw/real-Skillformer`；
  3. 读盘不超过 1,024 MiB，耗时小于 595 s；
  4. `numbers_from_file_content_written` 和 `content_snippets_written` 都为 false。
- **H1b 中只报告、不作为门槛的项目：**
  - git 状态，以及不可读、超限、解析失败或未检查、结构上限的文件数量；
  - git 状态不是 `ok` 或 `no_git_directory`，或者有不可读的文件时，继续执行 H2b，但合并后的审计结论为“不完整”（方案 15.4）。
- **H2b：**
  1. 退出码 0，stderr 为空；
  2. 工具哈希、配置哈希（R2 配置 v5）和 `hits_sha256` 都一致；
  3. 64 个 DB，只读两列，读盘不超过 2,048 MiB；
  4. 每个 DB 的 logfile 都与文件名一致。H2 已核对过 64/64 全部一致，如果这次有任何不一致，就说明 mini 发生了变化：H2b 不被接受，结果不用于合并，我停下来报告。

## 6. 之后的本地步骤（方案第 9 节第 4 步和第 15 节，不需要再审批；命令事先写定）

**H3b（R2 分级）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/r2; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in grade grade.stdout.json grade.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - grade --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v5_r2.json --config-sha256 5abb152349e3849aa168711b41df9a3d4f65c041ab05616aa126e19b6f6d88ea --scan-dir "$O/scan" --map-dir "$O/map" --e2-file /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/e2_labels_step_a.json --out "$O/grade" --tool-sha256 a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v1.py > grade.stdout.json 2> grade.stderr.txt'
```

**H3b 的验收**（全部满足，R2 分级才可用于合并）：
1. 退出码 0，stderr 为空；
2. `run01\r2\grade\grade_summary.json` 的 `provenance` 中：
   - `config_sha256` 等于 `5abb1523…`；
   - `tool_sha256` 等于 `a2be37ba…`；
   - `scan_summary_sha256` 和 `mini_map_summary_sha256` 分别等于 `run01\r2\scan\scan_summary.json` 和 `run01\r2\map\mini_map_summary.json` 的哈希；
   - `e2_file_sha256` 等于 `601176876c81de6af1b46e74ffe5a02cae9a7ebc0c195d2f985dfa4f022afac5`。

**第 A、E 步（R2）：**
- 审阅 `run01\r2\scan\exports\`，并与主项目树的版本对照；
- 第 E 步**只用** `run01\r2\scan\containers.csv` 的 `sha256` 列，与主项目树的 `containers.csv` 和 P0 资产账本比对，写入 `asset_provenance.json`，不再读取 R2 本身；
- 如有新的 E2 判定，写入 `run01\r2\e2_labels_step_a_r2.json`，并附依据文件 `run01\r2\STEP_A_E2_BASIS_R2.json`：写明代码行号和文件哈希，并在键 `e2_file_sha256` 中记录 E2 文件的 SHA-256。

**合并前的关卡**（全部满足才运行合并）：
1. 合并脚本的哈希等于 `c5902379…`；
2. 主项目树 `grade_summary.json` 的哈希等于 `ad27a816…`；
3. 主项目树和 R2 两份分级的 `provenance.e2_file_sha256`，都必须是本次传入合并的某个 E2 文件的哈希。在没有 R2 新判定时，两者都等于 `60117687…`。

**合并**（在 **PowerShell** 中运行，按文件路径运行；Git Bash 会去掉反斜杠，命令会失败）。如果 R2 有新的 E2 判定，就再加一组 `--e2-file …\r2\e2_labels_step_a_r2.json --e2-basis …\r2\STEP_A_E2_BASIS_R2.json`：

```text
python -I -B D:\Codex\Skillformer\aris-handoff\tools\merge_history_grades_v2.py --main-grade D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\grade --r2-grade D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\r2\grade --main-scan D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\scan --r2-scan D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\r2\scan --main-config-sha256 60c7113be5820ca341e784fd444cdb067df94d7419f1319ba0b2c259efd7f2a4 --r2-config-sha256 5abb152349e3849aa168711b41df9a3d4f65c041ab05616aa126e19b6f6d88ea --tool-sha256 a2be37ba1f692322742658833539112a40c0e9f1f8b19ef9d6a70155f055396d --e2-file D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\e2_labels_step_a.json --e2-basis D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\STEP_A_E2_BASIS_20261028.json --out D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\merged
```

**合并的退出码与验收：**
- 退出码：0 为成功；1 为未预料的错误（例如输入文件格式异常）；2 为 fail-closed，没有写出任何文件。
- **全部满足才接受合并结果：**
  1. 退出码 0，stderr 为空；
  2. `merged_summary.json` 中 `parents` 为 606，`merge_script_sha256` 为 `c5902379…`；
  3. `e2_labels_outside_scope` **正好等于**下面 15 个名字（主项目树 E2 文件减去 606 个父日志，全部是 H2 `mini_identity.csv` 中的 mini 父日志）：
     `2021.05.12.22.00.38_veh-35`、`2021.05.25.14.16.10_veh-35`、`2021.06.03.12.02.06_veh-35`、`2021.06.03.13.55.17_veh-35`、`2021.06.07.12.54.00_veh-35`、`2021.06.08.12.54.54_veh-26`、`2021.06.08.16.31.33_veh-38`、`2021.06.09.17.37.09_veh-12`、`2021.06.14.17.26.26_veh-38`、`2021.06.28.16.57.59_veh-26`、`2021.07.24.23.50.16_veh-17`、`2021.08.09.17.55.59_veh-28`、`2021.08.17.17.17.01_veh-45`、`2021.08.24.13.12.55_veh-45`、`2021.10.05.07.10.04_veh-52`。
     如果加入了 R2 的 E2 文件，多出的范围外名字必须都在 `mini_identity.csv` 的 mini 父日志中。否则停止，不使用合并结果；
  4. 交叉核对：主项目树 `grade_summary.json` 的 `audit_complete` 为 False 时，`completeness.main_failed` 不得为空；
  5. 两次运行写到同一目录会被拒绝。如果合并中途失败，只留下 CSV 而没有汇总文件，这个目录作废并保留，改用新目录（例如 `run01\merged2`）重跑，并在报告中写明。
- 输入格式异常（例如 JSON 列表）会以退出码 1 停止。E2 文件中键名重复时，以最后一个为准。E2 文件是我写的，写入后会核对这一点。

**记录：** H3b 和合并都像 `H3_grade_main` 一样写入 `execution_policy.json`：运行前写授权依据，运行后记录结果。

**报告：**
- `AUDIT_REPORT.md` 中的证据数按根目录分别给出，不把两个根目录的数字相加；
- 每份分级的 `e2` 列，只来自传给它的那一个 E2 文件。没有 R2 新判定时，`e2_sources` 中的 `main`、`r2` 和 `labels` 三者都来自同一个文件，不能当作三份独立的证据；
- 两个根目录的 cache 顺序标记如有一个为真，就在报告中披露（复审 041 第 3 条）；
- 逐条核对 `H3_REPORT_NOTES_20261028_165800.md`；
- 然后起草 `AMENDMENT_REQUEST.md`，交你决定。
