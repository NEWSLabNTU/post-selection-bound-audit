# 历史审计 run02（工具 v2 重跑）执行合同（待批准）

> 修订 1（2026-10-28 20:10:52）：依据 `AMENDMENT_DECISION_20261028_201052_census_gate.json`，仅修订第 5 节的 H2c-0 门槛，并保留原合同历史版本。规则修订已批准，执行授权尚未批准。已有 H1′、H1b′ 通过；H2c-0 沿用既有证据。第 3 节首次五条读取、空目录及批准后 150 分钟的安排保留作原始流程记录，本次续跑的两条读取、后续本地步骤、目录检查及新截止时间须按 `RUN02_CONTINUATION_AUTHORIZATION_REQUEST_20261028_201052.md` 另行批准；本修订不自动开放执行。

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`PLAN_V9 / RUN02_READ_NOT_AUTHORIZED`。日期：2026-10-28。

**依据：**
- 方案第 9 版第 16 节：16.3 规定步骤，16.4 规定验收，16.6 规定 cache 的有条件认定；
- 复审 044：PASS，这是止损规则的第 2 轮，也是最后一轮。复审要求把 N-1 到 N-5 在读取之前写进合同，见第 7、8 节。

**为什么要你批准：** 读取的三处都在 WSL 的 `/home/thsxw` 下，不在项目文件夹 `D:\Codex\Skillformer` 里，须你单独、明确批准。
- 主项目树：`/home/thsxw/real-Skillformer-master/real-Skillformer-master`
- R2，即早期的项目副本：`/home/thsxw/real-Skillformer`
- 本机的 nuPlan mini 数据：`/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`

不涉及服务器、B 的数据、未来值或标签。

## 0. 绑定的版本

| 文件 | SHA-256 |
|---|---|
| 工具 v2 `aris-handoff\tools\history_audit_v2.py`（复审 044 PASS） | `f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09` |
| 工具测试 `aris-handoff\tools\test_history_audit_v2.py`（83 项） | `4e4ef0a67234865790506ebb0b1cf51a7baf9ece70d4648d17ac22b094d28ad9` |
| 方案第 9 版 `history_audit\HISTORY_AUDIT_PLAN_20261028_193000_v9.md` | `9f14f474bec3ed133ed9392fa6d6440e06c5d81a73077a41007e64bee00e624d` |
| 主项目树配置 `history_audit\audit_config_v7.json` | `a8f60e1253c691719d85780a68f219ed7fdf738c35991ee266878c7584182c42` |
| R2 配置 `history_audit\audit_config_v7_r2.json` | `8d535d170dabe6cd0ff1c28bfda64d9724eed5b03253e020c05eab796f344553` |
| R2 空 P0 清单 `history_audit\p0_manifest_r2_empty.json` | `a2da1482a5d7c8d3bc8c7aba34f2cfb4b66b0683006783f51200806e2ee62955` |
| 用户决定 `history_audit\AMENDMENT_DECISION_20261028_190147_cache_rule.json` | `eefb9e94d0e7c5433c4cce9fa8e869edc6fc49d884fd039d6d6949879328b6c1` |
| 合并脚本 v2 `aris-handoff\tools\merge_history_grades_v2.py`（与 run01 相同） | `c5902379105a673e05dd3da8a19cecaf101ff0c03173e2978208cf04c8cf1cf4` |
| 合并脚本测试 `aris-handoff\tools\test_merge_history_grades_v2.py` | `ba1d6a28ff9e556874f976c730806f4c8442efd101d258f9ab8f18584e743e9b` |
| E2 文件 `history_audit\run01\e2_labels_step_a.json`（与 run01 相同，方案 16.3 第 5 步） | `601176876c81de6af1b46e74ffe5a02cae9a7ebc0c195d2f985dfa4f022afac5` |
| E2 依据文件 `history_audit\run01\STEP_A_E2_BASIS_20261028.json` | `885e57791ba507dbfad388ee939fa38c9dfc9f6a7d83f48438402589d5336c5f` |
| 批准前的 policy `aris-handoff\config\execution_policy.json`（run02 未授权） | 执行前重新记录 |

## 1. 读取与写入范围

- **H1′ 读主项目树，H1b′ 读 R2。** 读取方式与 run01 的 H1、H1b 相同：
  - 读文件内容和文件名，不跟随符号链接；
  - `.git` 只读配置并列出路径，不读任何对象的内容；
  - `.db` 和 `.sqlite` 文件只按原始字节扫描，不用 SQLite 打开。
- **v2 的新增读取：** pickle 中经 zlib 压缩的行，会在内存中解压，然后逐个 opcode 读取，不反序列化，不构造对象。上限是每个 payload 256 MiB、每个文件 2 GiB，最多嵌套两层。
- **H2c-0：** 只对 mini 根目录第一层的 `*.db` 计数并统计字节数，不打开任何文件。
- **H2c 读主项目树的命中，H2c-b 读 R2 的命中。** 两者都读 mini 的 64 个 DB，只读以下各表的 `token` 主键列：`lidar_pc`、`log`、`track`、`scene`、`lidar_box`、`ego_pose`、`lidar`、`camera`、`image`、`scenario_tag`、`traffic_light_status`，外加 `log.logfile`。
  - 由列级授权器把关，不读坐标、尺寸、标注或未来值；
  - 另外只读 H1′ 或 H1b′ 产出的 `hits.jsonl`。
- **写入：**
  - 只写 `history_audit\run02\`（主项目树）和 `history_audit\run02\r2\`（R2）。两个目录已建好，目前为空。
  - 之后在本地写 `run02\merged\` 和报告。
  - 主项目树、R2 和 mini 都不写。
- **输出内容：** 文件内容中的数值和内容片段都不写出；路径和文件名按原样写出。

## 2. 限界

外部 `timeout` 到时后再给 5 s，仍未结束就强制结束；工具内部的截止时间比外部早 5 s（方案 16.6(6)）。

| 步骤 | 外部超时 | 读盘预算 |
|---|---|---|
| H1′ 扫描主项目树 | 1,800 s | 4,096 MiB |
| H1b′ 扫描 R2 | 600 s | 1,024 MiB |
| H2c-0 统计 mini 规模 | 300 s ×2 | 只读元数据 |
| H2c 映射主项目树的编号 | 1,800 s | 8,192 MiB |
| H2c-b 映射 R2 的编号 | 1,800 s | 8,192 MiB |

- 全部以 `nice -n 19`、`ionice -c3` 运行，一次只跑一个进程，不自动重试。
- 最坏情况下合计约 110 分钟。

## 3. 批准方式与前提

- **一次批准覆盖第 4 节的 5 条读取命令**，按顺序执行。每一步都满足第 5 节的门槛，才执行下一步。任何一步不满足就停止并向你报告，不重试，不放宽限界。
- **需要你确认两件事：**
  1. 运行期间（最多约 110 分钟），没有进程写入主项目树、R2 和 mini；
  2. 现在可以跑低优先级的本地读盘。
- **还需要你知悉并同意：有两处做法超出了你 19:01 决定的原文**（复审 044 N-5）：
  - **(a) 范围扩大：** R2 中的两个 cache（`config/ex_list_nuplan_val.pkl`、`config/ex_list_nuplan_train.pkl`）也按同一规则登记。理由是它们和主 cache 一样，都是 `ex_list_nuplan_*.pkl` cache。不登记的话，它们中映射不到的编号会让 606 个父日志全部带 U。
  - **(b) 条件更严：** 认定时还要求该文件被完整读完。
- **执行前：**
  - 把授权写入新版 `execution_policy.json`，有效期为批准后 150 分钟；
  - 再次核对 `run02`、`run02\r2` 都为空，以及第 0 节的全部哈希。
- **执行后：** 立即重新上锁。

## 4. 待批准的命令（在 Git Bash 中运行）

**H1′（主项目树）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'R=/home/thsxw/real-Skillformer-master/real-Skillformer-master; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02; [ -L "$R" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in scan scan.stdout.json scan.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 1800s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - scan --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7.json --config-sha256 a8f60e1253c691719d85780a68f219ed7fdf738c35991ee266878c7584182c42 --root "$R" --out "$O/scan" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > scan.stdout.json 2> scan.stderr.txt'
```

**H1b′（R2）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'R=/home/thsxw/real-Skillformer; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/r2; [ -L "$R" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in scan scan.stdout.json scan.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - scan --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7_r2.json --config-sha256 8d535d170dabe6cd0ff1c28bfda64d9724eed5b03253e020c05eab796f344553 --root "$R" --out "$O/scan" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > scan.stdout.json 2> scan.stderr.txt'
```

**H2c-0（mini 规模，只读元数据）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'M=/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02; [ -L "$M" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in mini_census.txt mini_census.stderr.txt; do [ -e "$f" ] && exit 9; done; { printf "db_files "; timeout 300s nice -n 19 ionice -c3 find "$M" -maxdepth 1 -type f -name "*.db" | wc -l; printf "db_bytes "; timeout 300s nice -n 19 ionice -c3 find "$M" -maxdepth 1 -type f -name "*.db" -exec du -cb {} + | tail -n 1 | cut -f1; } > mini_census.txt 2> mini_census.stderr.txt'
```

**H2c（主项目树的编号）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'M=/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02; [ -L "$M" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in map map.stdout.json map.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 1800s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - mini-map --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7.json --config-sha256 a8f60e1253c691719d85780a68f219ed7fdf738c35991ee266878c7584182c42 --mini-root "$M" --hits "$O/scan/hits.jsonl" --out "$O/map" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > map.stdout.json 2> map.stderr.txt'
```

**H2c-b（R2 的编号）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'M=/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini; O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/r2; [ -L "$M" ] && exit 11; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in map map.stdout.json map.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 1800s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - mini-map --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7_r2.json --config-sha256 8d535d170dabe6cd0ff1c28bfda64d9724eed5b03253e020c05eab796f344553 --mini-root "$M" --hits "$O/scan/hits.jsonl" --out "$O/map" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > map.stdout.json 2> map.stderr.txt'
```

**退出码：**
- 0：成功；
- 1：未预料的错误；
- 2：工具 fail-closed，原因可能是哈希、配置、根目录、DB 数量、符号链接、授权器、截止时间或读盘预算；
- 9：拒绝覆盖；
- 10：运行目录不存在；
- 11：根目录是符号链接，没有读取任何内容；
- 124 或 137：超时。超时一律算失败，那个输出目录不再使用。

批准只覆盖这 5 条命令。

## 5. 每一步的门槛

- **H1′ 和 H1b′：**
  1. 退出码 0，stderr 为空；
  2. `scan_summary.json` 中：
     - `tool_sha256` 等于工具 v2 的哈希；
     - `provenance.config_sha256` 等于对应配置的哈希；
     - `root` 等于对应的根目录；
  3. 读盘量和耗时都在第 2 节的限界之内；
  4. `numbers_from_file_content_written` 和 `content_snippets_written` 都为 false。
  - git 状态、不可读的文件、解析失败的文件、触及结构上限的文件：只报告，不作为门槛。出现这些情况时继续执行，但审计结论记为“不完整”（方案 15.4）。
- **H2c-0（用户批准的修订 1）：** 退出码 0，stderr 为空；`db_files` 必须等于 64。`db_bytes` 只记录，不再与 8,192 MiB 比较。本次沿用已完成的输出：64 个 DB、14,351,183,872 B；H2c-0 不重跑。前述退出码、stderr 或文件数量条件不满足就停止，不执行 H2c。
  - 文件总大小与 H2c/H2c-b 的进程 `rchar` 读量不是同一门槛；每次映射仍保持 1,800 s 和 8,192 MiB，工具 v2 及配置 v7/v7_r2 不改。
  - 现有 Budget 在每个 DB 读取后核对 `rchar` 增量（含 hits 读取开销）；因此超限时可能已多读当前 DB。预算超限由工具报错并 exit 2，外部 timeout 通常 exit 124。任一步因预算或超时失败，立即停止并报告，不重试、不放宽。
- **H2c 和 H2c-b：**
  1. 退出码 0，stderr 为空；
  2. 工具哈希、配置哈希和 `hits_sha256` 都一致；
  3. 64 个 DB 的 `logfile` 都与文件名一致。H2 已核对过 64 个全部一致，这次只要有一个不一致，就说明 mini 变了：结果不使用，停下来报告。

## 6. 读取之后的本地步骤（命令事先写定，不需要再审批；每一步前后都在 policy 中记录）

**H3′（主项目树分级）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in grade grade.stdout.json grade.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - grade --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7.json --config-sha256 a8f60e1253c691719d85780a68f219ed7fdf738c35991ee266878c7584182c42 --scan-dir "$O/scan" --map-dir "$O/map" --e2-file /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/e2_labels_step_a.json --out "$O/grade" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > grade.stdout.json 2> grade.stderr.txt'
```

**H3b′（R2 分级）：**

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/r2; [ -d "$O" ] || exit 10; cd "$O" || exit 10; for f in grade grade.stdout.json grade.stderr.txt; do [ -e "$f" ] && exit 9; done; timeout --signal=TERM --kill-after=5s 600s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - grade --config /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/audit_config_v7_r2.json --config-sha256 8d535d170dabe6cd0ff1c28bfda64d9724eed5b03253e020c05eab796f344553 --scan-dir "$O/scan" --map-dir "$O/map" --e2-file /mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/e2_labels_step_a.json --out "$O/grade" --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 < /mnt/d/Codex/Skillformer/aris-handoff/tools/history_audit_v2.py > grade.stdout.json 2> grade.stderr.txt'
```

**H3′ 和 H3b′ 的验收：**
- 退出码 0，stderr 为空；
- `grade_summary.json` 的 `provenance` 中：
  - 配置哈希和工具哈希一致；
  - `scan_summary_sha256`、`mini_map_summary_sha256` 等于本次 `scan`、`map` 的哈希；
  - `e2_file_sha256` 等于 `60117687…`。

**合并**（在 PowerShell 中运行）：

```text
python -I -B D:\Codex\Skillformer\aris-handoff\tools\merge_history_grades_v2.py --main-grade D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run02\grade --r2-grade D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run02\r2\grade --main-scan D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run02\scan --r2-scan D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run02\r2\scan --main-config-sha256 a8f60e1253c691719d85780a68f219ed7fdf738c35991ee266878c7584182c42 --r2-config-sha256 8d535d170dabe6cd0ff1c28bfda64d9724eed5b03253e020c05eab796f344553 --tool-sha256 f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09 --e2-file D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\e2_labels_step_a.json --e2-basis D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run01\STEP_A_E2_BASIS_20261028.json --out D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\history_audit\run02\merged
```

**合并的验收：** 与 R2 合同修订 3 第 6 节相同：
- 退出码 0，stderr 为空；
- `parents` 为 606，`merge_script_sha256` 为 `c5902379…`；
- `e2_labels_outside_scope` 正好是 R2 合同中列出的那 15 个 mini 父日志；
- `audit_complete` 为 False 时，`completeness.main_failed` 不得为空；
- 中途失败的目录作废并保留，换新目录重跑，并在报告中写明。

## 7. 复审 044 要求在读取前写定的规则

**C1（N-1）：核对每个被认定的 cache 是否真的完整。**
- 复审指出，代码的“完整读完”检查不到没有行编号的行。所以对 `mini_proven_containers_effective` 中每个 `proven` 为 true 的容器，还要核对：
  - 它的 `rows` 等于同一根目录 `containers.csv` 中该文件 `scan_status` 里 `nested_compressed_pickles:N` 的 N；
  - 主 cache 还要求 `rows` 等于 265，并且 `controls.json` 中 `cache_channel.pass` 为 true。
- 不满足时，该容器在报告中按“未认定”处理：由 C4 把它的候选集换成全部 606 个父日志，重新计算 U；审计结论记为“不完整”；如实披露。
- 报告要写明“完整读完”实际检查了什么：没有解析失败，没有触及结构上限，状态中没有 `ItemBound`，再加上 C1 的行数核对。

**C2（N-2）：合并后每个父日志的 U 原因。**
- 合并后的原因 = 主项目树的 `u_causes` ∪ R2 的 `u_causes` ∪ {`joint_index`，当合并的联合序号检验给全部父日志标了 U 时}。
- 一致性检查：合并后 `u_flag` 为真，当且仅当合并后的原因非空。有任何不一致就停止，不出报告。
- 汇报 `u_by_cause` 时写成“带原因 X 的父日志数”。各原因之间有重叠，不能相加。

**C3（N-2）：哪些容器导致了 `unmapped_id_token`。**
- 从各根目录的 `hits.jsonl` 和 `token_map.csv` 中找出来，规则与工具的 `grade()` 完全一致：
  - 编号类型为 tok16 或 tok12，`id_field` 为 true，上下文不是 `self`；
  - 不能由 `parent_of` 解出，在映射表中也不是 `mapped`。
- 每个容器的候选集，按 `mini_proven_containers_effective` 的有效列表确定（经 C1 改为“未认定”的除外）。
- 报告逐个列出：容器名称、映射不到的 ID 编号数、候选集是“mini”还是“全部 606”。

**C4：实现 C1–C3 的脚本。**
- 只读 run02 的输出，以及第 0 节列出的文件。
- 在读取结果之前写好，并用合成数据测试。脚本哈希和测试结果写进报告。
- 核对：脚本用工具的规则重新算出的 U，必须与 `parent_exposure.csv` 逐个父日志一致；不一致就停止。

**C5（N-6/N9）：** mini 映射的数字一律用 `status_by_kind` 和 `mapped_by_table`，按编号类型分开；不用顶层的 `mapped`，因为它把 tok16 和 tok12 混在一起。

**报告措辞（N-3）：**
- 主 cache 被认定后，B 不再带“序号通道”的 U。但这是在第 12.6 节的假设下，把序号通道的 U 限定在 cache 的候选集上；12.6 节的假设是：`demo_index*` 和 `scene_index5` 引用的是这份 cache 的行顺序。
- 生成这些文件的脚本不在当前代码中，前三次训练又在另一台机器上进行。所以报告**不能**写成“B 没有经序号通道的暴露”。

## 8. 更正与补充的预测（方案文件已被配置绑定哈希，不改动；以本节为准）

**更正 1（N-4）：** 方案 16.6(3) 中的“52 个 mini 父日志”，应为审计范围内的 37 个 mini 父日志，全部属于 EXCLUDED。另外 15 个 mini 父日志不在这 606 个之内。

**更正 2（N-5）：** 方案 16.6(2) 说 R2 的两个文件与主 cache“同名同类”。train 那个文件并不同名，应为“同类”。

**R2 两个 cache 的预测（读取前写定）：**
- **涉及的文件：** `config/ex_list_nuplan_val.pkl`（11,401,162 B）和 `config/ex_list_nuplan_train.pkl`（51,567,291 B）。run01 中，它们的角色都是 result，命中都是 0，原因是 v1 读不了压缩行。
- **预期：** 两者都由 `wf_dataset.py` 的同一写法，从 mini 的 val 和 train 两个划分生成。因此：
  - 每一行的编号都能经 `lidar_pc` 连到 mini 父日志，两者都被认定；
  - 行数等于各自的 N；
  - 映射到的编号只会提高 mini 父日志的等级，这些父日志都已排除。按 16.6(5) N8，它们中的编号按 `struct_metric` 分级，这是从严分类的效果。
- **如果有一个不满足：** 这个文件中映射不到的 ID 编号，会让全部 606 个父日志带 U，原因记为 `unmapped_id_token`。报告会单独列出这个文件。

**总体预测（主项目树见方案 16.6(3)）：**
- B 是否还带 U，只取决于以下几点：
  - 主 cache 是否被认定；
  - 序号文件能否对应到 cache；
  - 未认定的容器中有没有映射不到的 ID 编号。
- 哪种情况都写进报告，负面结果照实保留。

## 9. 之后

- 更新 `AUDIT_REPORT.md`：U 按原因列出，各表的映射数，仍映射不到的编号数，以及第 7、8 节的内容。
- 更正修订请求中关于 A2 的说法：U 的来源不只是映射不到的编号。
- B 如果仍带 U：
  - 能由服务器 token 索引解决的，起草服务器合同，另行审批；
  - 只能靠 cache 认定解决的，按 A2 第 4 步披露。
