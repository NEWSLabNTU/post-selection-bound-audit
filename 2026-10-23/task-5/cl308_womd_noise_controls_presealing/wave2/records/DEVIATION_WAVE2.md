# CL308 第二波（种子 20261008）偏离记录

依据：
- 派发 `cl477_cl308_wave2\PROMPT_CL477_cl308_wave2_run.md`（SHA-256 `95765d1a20341191c795f511174f0e4db53fb00d0b39bd4c379531f4df5fd771`）；
- 裁定 `RULINGS_2026-11-22_0100_cl308_wave2.md`（`903fb437b70fc68b2dcd2e73aa8e3349a8000076f7a36b2562707b9fdaab3756`）；
- 计划 `wave2_plan\WAVE2_RUN_PLAN.md`（`0dfcb4ea4d405c006bd8b3aa6d3dd67fe7309920171dc73e0842fa7c6313229b`）。

## 1 方案 A：三个文件只追加 20261008

第二波相对第一波的代码钉住记录，只有下面三个文件变，且只追加种子 20261008；其余钉住文件逐字节相同。

| 文件 | 第一波钉住 | 第二波 | 改动 |
|---|---|---|---|
| `cl308_common.py` | `7704c4ad89f2a63edbba22792ef21d18c709abfce561bd731e9f6d8583947faa` | `6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7` | `SEEDS`、`LEDGER_SHA`、`CHECKPOINT`、`TRAIN_CONFIG` 四张表末尾各追加 20261008；`SEEDS` 一行的行尾注释不改 |
| `cl308_config.json` | `e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7` | `d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0` | `binds` 末尾加 `20261008` 块，取自 `phase_b_s3/CONFIG_BIND_20261008.json`（`eef799d5…`） |
| `sandbox.sh` | `83e468adb4dc21057428fcb3cee2f118747cd763aecee78c40bdf2f7fba708d0` | `c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f` | `A=(` 之前加 `LEDGER8`、`CK8`、`CF8` 三个变量；数组内加两行只读绑定：`phase_b_s3/ledger_20261008` 绑到沙箱内的 `$LEDGER/ledger_20261008`，08 的 checkpoint 与训练配置各绑到原路径。旧行一行不改 |

**20261008 的绑定值：**
- checkpoint `240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5`，lineage `15351907d85b6e4d44b6524a58ee2ce928fec58af863b3f6cd398d638a3d2e7a`；
- 训练配置 `2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61`；
- 账本 HEADER `f9878fb4…`、INDEX `377c0ffb…`、ACTION_IDENTITIES `018e82f1…`。

## 2 `stage.sh` 的两个摘要

- `d7a06ea080792629ec9149d32c85926c175ba4680f3dba12bc5d275e9567bb2e`：部署时（deploy_s03）的版本，第一波代码钉住记录（2026-11-20 22:13）的 `all_code_sha256` 记的是它。
- `0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4`：第 7 次补充（裁定 2，2026-11-20 23:39）之后的版本，只改了优先级一行（`nice -n 19 ionice -c3` → `ionice -c2 -n4`）与两行说明注释。第二波照裁定 2 保持这一版，不改回。

`stage.sh` 不是生产文件（`cl308_gpu.py:413-414`）。读取器照裁定 2，只接受这两个摘要之一。

## 3 各阶段：重做或沿用

| 阶段 | 第二波 | 理由 |
|---|---|---|
| ROSTER | **三颗重做**，20261008 绑定第二波的 ROSTER（裁定 3，方案二） | 只有 ROSTER 写含 20261008 的 IDENTITY_MAP；并把 08 账本的逐片核对放进读取器绑定的链 |
| P、T、U | **沿用第一波**（`1756636c…`、`166b758b…`、`0d236145…`） | 与种子无关；读取器要求第一波钉住记录列出的那几份 |
| K | **三颗重做**（30 个分区） | 按 `C.SEEDS` 循环；读取器要求覆盖 08 的十个分区。06/07 在读取器里仍绑定第一波的 K |
| 伪真值 | **三颗重做** | 按 `C.SEEDS` 循环；读取器要求含 08 |
| R、V、钉住、正幅、封存、验收 | 20261008 新做 | — |

阶段名用新名（`roster_w2`、`k_w2`、`pseudo_w2`、`r_20261008`、`v_20261008`、`pin_w2`、`pincheck_w2`、`pos_20261008_*`、`seal_20261008`、`accept_20261008`），不覆盖第一波的状态与日志。

## 4 第一波文件的归档位置（241，`/home/thsxw/cl131/cl308_womd_noise_w1/work/`）

| 位置 | 内容 |
|---|---|
| `gates_wave1/` | 第一波 `gates/` 的全部文件，字节复制，逐文件核过摘要，之后只读 |
| `gates_wave1/code_wave1/` | 第一波钉住的三个文件 |
| `gates_wave1_moved/` | 从 `gates/` 移走的五份：`GATE_ROSTER.json`、`IDENTITY_MAP.jsonl`、`GATE_K.json`、`GATE_PSEUDOTRUTH.json`、`CODE_PIN.json`。第二波各阶段会写同名文件，`write_new` 拒绝覆盖 |
| `ktest_wave1/` | 第一波闸 K 的测试目录，改名而来；K 要求测试目录为空 |
| `ARCHIVE_WAVE1.json` | 归档的逐文件摘要核对 |

没有删除任何文件。
