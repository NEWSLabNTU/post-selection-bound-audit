# CL308 第二波（种子 20261008）运行计划 — CL475

开始写于 2026-11-22 00:50（+08:00）。依据 `cl475_cl308_wave2_run_plan\PROMPT_CL475_cl308_wave2_run_plan.md`，SHA-256 `7ac94e6a33476802adb7020df75c9d1f50fa705b1b6c4cae4236aa470e9d7344`，本机重算相符。

本任务只读代码、只列目录。在 241 上只做了三次只读调用：#1290 列目录，#1291 读第一波 CODE_PIN.json 的字段，以及读 CL250 的 CONFIG_BIND_20261008.json。没有移动、复制、删除或改动服务器上的任何文件，没有改代码，没有读任何真值。第一波 20261007 的正幅照常在跑。

文中引用的代码均为本机 `wave1\code\` 下的现行版本，与 241 部署的 manifest_w1r7 相同；代码钉住记录绑定的是其中的生产文件。读取器是 `cl436_womd_reader_implementation\code\womdr\receipts.py`，SHA `d4d6a83d…`，本机重算相符。

---

## 0 结论

**按现在的读取器 dev28，找不到一条同时满足 CL308 代码与读取器的序列。** 障碍在读取器一侧，有两处，与噪声流和数值都无关：

1. **钉住记录的 `config` 字段。** 读取器 `receipts.py:29-30` 的 `WAVE_PIN_FIELDS` 含 `'config'`，`load_waves` 要求两波钉住记录的这些字段逐一相等。可 `cl308_gpu.py:424` 把整份 `cl308_config.json` 写进钉住记录的 `config`；第二波的 config 必须加 20261008 的 binds 块（`cl308_gpu.py:103-106` 用 `cfg['binds'][seed]`），所以第二波钉住记录的 `config` 一定不等。方案 A 准许 config 变，而这一条又要它不变，两者相互矛盾。
2. **钉住记录的 `all_code_sha256`。** 读取器要求两波钉住记录的 `all_code_sha256` 除三个种子文件外逐一相等。第一波钉住记录（22:13）里 `stage.sh` 是 `d7a06ea0…`。之后第 7 次补充把优先级一行改了（23:39），241 上现在是 `0e88a38b…`（#1291 实读：`differs_now {'stage.sh': ('d7a06ea08079', '0e88a38bc94a')}`）。第二波钉住时若照现状，就不等。

在这两处解决的前提下，可行的序列有**两条**：

| 方案 | 做法 | 读取器 | 计算量 |
|---|---|---|---|
| 一：ROSTER 绑定第一波的 | 第二波仍须重跑 ROSTER（三颗），只为得到含 20261008 的 IDENTITY_MAP；之后把第一波的 GATE_ROSTER.json 原样放回 gates，封存时绑定它 | 第 422-423 行照旧 | 两条相同 |
| 二：ROSTER 绑定第二波的 | 重跑 ROSTER（三颗），封存与读取器都绑定第二波的 ROSTER 回执 | 第 422-423 行要改，只改 ROSTER 一项：接受"本颗种子所在波的钉住记录列出的 ROSTER" | 两条相同 |

两条都要重做 ROSTER、K（三颗共 30 个分区）和伪真值（三颗），沿用第一波 P、T、U，新做 20261008 的 R、V、钉住、10 个正幅、封存与验收。按第一波实测：
- CPU 约 12.3 小时；
- GPU 约 14.5–22 小时；
- 串行总计约 27–34 小时。

若第 2 处障碍用"把 stage.sh 改回 s03（nice 19、ionice idle）"解决，按第一波首个分区在 idle 类下的实测，受磁盘限制的阶段可能慢 2–3 倍（见第 6 节）。

两条方案并列，由审查方选；第 5 节列出最少还要允许的差异。

---

## 1 241 现状（只读，#1290，2026-11-22 00:45）

原文见 `REMOTE_LISTING_ssh1290.txt`（SHA `ec376abf…`）与 `REMOTE_PIN_FIELDS_ssh1291.txt`。

### `$T/work/gates`

| 文件 | 字节 | passed | SHA-256（前 8 位） |
|---|---:|---|---|
| ACCEPT_20261006.json | 1,712 | True | 3723f7f2 |
| CODE_PIN.json | 12,640 | —（记录） | 4da65dcd |
| DENIAL_TEST.json | 5,701 | True | 44d9ee2d |
| GATE_K.json | 13,993 | True | e72a4b20 |
| GATE_P.json | 6,147 | True | 1756636c |
| GATE_PSEUDOTRUTH.json | 7,468 | True | b8aec954 |
| GATE_R_20261006.json | 10,769 | True | ef62b506 |
| GATE_R_20261007.json | 10,815 | True | 9128af79 |
| GATE_ROSTER.json | 5,636 | True | 284c31d2 |
| GATE_T.json | 6,147 | True | 166b758b |
| GATE_U.json | 6,147 | True | 0d236145 |
| GATE_V_20261006.json | 5,469 | True | e7e710f0 |
| GATE_V_20261007.json | 5,469 | True | 118c61a3 |
| GUARD_CHANGE_RECORD.json | 31,076 | —（记录） | 6dc2126f |
| IDENTITY_MAP.jsonl | 6,907,600 | — | 844bae60 |
| INSPECT_ROSTER.json | 5,657 | — | e42277d4 |
| SEED_MANIFEST_20261006.jsonl | 21,149,302 | — | 48dff740 |
| SEED_SEAL_20261006.json | 3,468 | True | 7d791fd8 |
| V_20261006.jsonl | 2,164,657 | — | f087e25d |
| V_20261007.jsonl | 2,164,657 | — | df414dd3 |

20261007 的封存与验收尚未产生，还要等第一波跑完。

### `$T/work/status`

- **STOP\* / YIELD：** 没有（`stage.sh:9` 见到就拒绝，`require()` 在 `cl308_cpu.py:41-44`、`cl308_gpu.py:49-52` 见到 STOP 也会停）。
- **第一波各阶段的状态文件：** `roster.*`、`ptu.*`、`k.*`、`pseudo.*`、`r_*`、`v_*`、`pin.*`、`pincheck.*`、`pos_*`、`seal_20261006.*`、`accept_20261006.*` 等，以及 `H5GUARD.jsonl`、`admission.jsonl`、`stages.log`。
- `stage.sh` 对同名阶段会覆盖 `<名>.start/.end/.rc` 与 `logs/<名>.log`，所以第二波应换用新的阶段名（第 3 节）。

### 其他目录

- `work/ktest`：41,238,418 B（第一波闸 K 的测试产物）。
- `work/data`：46,487,603,913 B（第一波正幅，20261007 还在写）。
- `/home` 剩余约 4.67 TB。

---

## 2 逐步流程（第 2 节第 2 问）

**两个前提：**
- 第二波部署后 `C.SEEDS = ('20261006','20261007','20261008')`：读取器的 `compare_common` 只许在末尾追加，见 `receipts.py:127-143`。
- 第二波开始之前，20261007 的封存与验收必须完成：验收读 `gates/IDENTITY_MAP.jsonl`，并与封存记录比对，见 `cl308_consumer.py:34-36`。

| 步 | 处置 | 理由 | 读哪些闸门 | 写哪个文件 | 第一波已有，会撞 `write_new` 吗 |
|---|---|---|---|---|---|
| roster（`cl308_cpu.py:100-201`） | **重做**（三颗） | 读取器要第二波 IDENTITY_MAP 的 `formal_shards` 含新种子，且 06/07 两项不变（`receipts.py:338-344`）。IDENTITY_MAP 只有 roster 写（`:182-193`），按 `C.SEEDS` 写每颗的分片（`:190`） | 无 | `gates/IDENTITY_MAP.jsonl`、`gates/GATE_ROSTER.json`（`:28-29, 91-96, 193, 201`） | **会**：两份都已存在，要先移走 |
| ptu（`:338-367`） | **沿用第一波** | 回执自述与种子无关（`:362`）；读取器要求 P、T、U 正是第一波钉住记录列出的（`receipts.py:422-423`） | ROSTER（`:339`，只看存在与 passed） | — | — |
| k（`:547-581`） | **重做**（三颗共 30 个分区） | 读取器要求 K 含本颗种子的十个分区（`receipts.py:425-434`）；K 按 `C.SEEDS` 循环（`:558`），无法只做 08 | ROSTER、P、T、U（`:548`） | `gates/GATE_K.json`（`:581`）；测试目录 `work/ktest` 须为空（`:552-554`） | **会**：GATE_K.json 已存在；ktest 非空 |
| pseudo（`:585-625`） | **重做**（三颗） | 读取器要求含本颗种子（`receipts.py:435-442`）；按 `C.SEEDS` 循环（`:593`） | ROSTER（`:586`） | `gates/GATE_PSEUDOTRUTH.json`（`:625`） | **会**：已存在 |
| r（`cl308_gpu.py:170-273`） | **新做** 20261008 | 每颗种子一份 | ROSTER、P、T、U、K、PSEUDOTRUTH（`:173`） | `GATE_R_20261008.json`（`:269`） | 不会（新名） |
| v（`:315-409`） | **新做** 20261008 | 同上 | 同 r（`:318`） | `GATE_V_20261008.json`（`:407`）、`V_20261008.jsonl`（`:328-330`）、临时目录 `work/vtmp/20261008`（`:324`） | 不会 |
| pin（`:417-439`） | **重做**（第二波钉住记录） | 第二波的生产代码不同（三个种子文件）；`pos` 的 `check_pin()` 对比当下代码与 `CODE_PIN.json`（`:441-452, 466`） | ROSTER、P、T、U、K、PSEUDOTRUTH、R/V 的 06 与 07（`:418`，写死；第一波的四份在 gates 里，满足） | `gates/CODE_PIN.json`（`:435-436`） | **会**：已存在 |
| pincheck（`:455-459`） | 做 | — | CODE_PIN.json | 无 | — |
| pos ×10（`:462-486`） | **新做** 20261008 | 每颗种子一份 | R_20261008、V_20261008（`:465`）、CODE_PIN.json（`:466`） | `data/20261008/<法>/a<i>/`（`:471`；`cl308_common.py:426-427`） | 不会 |
| seal（`:572-608`） | **新做** 20261008 | — | R/V 08（`:577`）、CODE_PIN（`:578-579`）；记录 gates 下 ROSTER、P、T、U、K、PSEUDOTRUTH、R/V 08 的摘要（`:593-595`）与 `IDENTITY_MAP.jsonl` 的摘要（`:603-604`） | `SEED_MANIFEST_20261008.jsonl`（`:591`）、`SEED_SEAL_20261008.json`（`:606`） | 不会 |
| accept（`:611-618`） | **新做** 20261008 | — | SEED_SEAL_08、IDENTITY_MAP（`cl308_consumer.py:34-36`）、08 账本三个文件的摘要（`:41-43`） | `ACCEPT_20261008.json`（`:616`） | 不会 |

---

## 3 可行的序列（第 2 节第 3 问）

第 0 节两处读取器障碍先解决；做法见第 5 节 D1、D2。下面"复制"指字节相同、复制后核对摘要；"移走"指 `mv` 到本任务目录内的归档位置。都不删除。

### 3.1 两条方案共用的步骤

1. **等第一波结束。** 20261007 的封存与验收 PASS，再做下面的任何一步。
2. **归档第一波。**
   - 把 `$T/work/gates/` 整个复制到 `$T/work/gates_wave1/`，逐文件核摘要。读取器第一波配置的 `gates_dir`、`code_pin`、`identity_map`、`guard_change` 改指这里，摘要都不变。
   - 把第一波钉住的三个文件复制到 `$T/work/gates_wave1/code_wave1/`。读取器第一波配置的 `common_py`、`config_json`、`sandbox_sh` 改指这里。
3. **从 `gates/` 移走会撞 `write_new` 的五份**，移到 `$T/work/gates_wave1_moved/`：
   - `GATE_ROSTER.json`
   - `IDENTITY_MAP.jsonl`
   - `GATE_K.json`
   - `GATE_PSEUDOTRUTH.json`
   - `CODE_PIN.json`

   **留在 gates 里的：**
   - GATE_P/T/U：沿用。
   - GATE_R/V_20261006/07：第二波 pin 写死要它们（`cl308_gpu.py:418`）。
   - 06/07 的 SEED_SEAL、MANIFEST、ACCEPT。
   - GUARD_CHANGE_RECORD、DENIAL_TEST、INSPECT_ROSTER、`V_2026100{6,7}.jsonl`。
4. **移走 K 的测试目录。** `$T/work/ktest` 改名为 `$T/work/ktest_wave1`（K 要求测试目录为空，`cl308_cpu.py:552-554`）。
5. **部署第二波的三个文件**（`wave2_plan\proposed\`），写新的部署清单。同时写一份偏离记录，写明第一波 common 的摘要 `7704c4ad…` 与第二波的 `6918ead2…`（读取器 `receipts.py:336-337` 要求）。
6. **用新的阶段名跑：**
   - `roster_w2`、`k_w2`、`pseudo_w2`（CPU）；
   - `r_20261008`、`v_20261008`（GPU）；
   - `pin_w2`、`pincheck_w2`；
   - `pos_20261008_<法>_<i>` ×10（GPU）；
   - `seal_20261008`、`accept_20261008`（CPU）。

### 3.2 方案一（ROSTER 绑定第一波）的额外一步

在 `roster_w2` 之后、`k_w2` 之前：
- 把第二波 roster 写出的 `gates/GATE_ROSTER.json` 移到 `$T/work/gates_wave2_extra/GATE_ROSTER_wave2.json`；
- 从 `gates_wave1/` 把第一波的 `GATE_ROSTER.json`（`284c31d2…`）原样复制回 `gates/`。

`IDENTITY_MAP.jsonl` 留第二波的。

之后 K、伪真值、R、V、pin 的 `require('ROSTER')` 只看存在与 passed（`cl308_cpu.py:32-44`、`cl308_gpu.py:42-52`）。封存记下的 ROSTER 摘要是第一波的，满足读取器第 422-423 行与第 466-470 行；IDENTITY_MAP 是第二波的，满足第 338-344 行与第 478 行。

### 3.3 方案二（ROSTER 绑定第二波）

不做 3.2。读取器第 422-423 行只对 ROSTER 放宽：接受"本颗种子所在波的钉住记录 `gate_receipts['ROSTER']` 列出的回执"；P、T、U 仍须是第一波钉住记录列出的。第二波钉住时 gates 里是第二波的 ROSTER，所以第二波钉住记录列的就是它。

### 3.4 第二波 `gates_dir` 里文件的来历

| 来历 | 文件 |
|---|---|
| **原样留下**（第一波，摘要不变） | GATE_P、GATE_T、GATE_U、GATE_R/V_20261006/07、06/07 的 SEED_SEAL、MANIFEST、ACCEPT、GUARD_CHANGE_RECORD、DENIAL_TEST、INSPECT_ROSTER、V_2026100{6,7}.jsonl |
| **方案一另有** | 复制回来的第一波 GATE_ROSTER.json |
| **第二波新写** | IDENTITY_MAP.jsonl、GATE_K.json、GATE_PSEUDOTRUTH.json、CODE_PIN.json、GATE_R/V_20261008、V_20261008.jsonl、SEED_MANIFEST/SEED_SEAL/ACCEPT_20261008；方案二另有第二波的 GATE_ROSTER.json |

### 3.5 读取器两波配置要改的路径（只改路径，摘要不变）

- **第一波：** `gates_dir`、`code_pin`、`identity_map`、`guard_change` 指向 `$T/work/gates_wave1/…`；三个种子文件指向 `$T/work/gates_wave1/code_wave1/…`；`data_dir` 仍是 `$T/work/data`（06/07 的分区不动）。
- **第二波：** `gates_dir` 为 `$T/work/gates`，`data_dir` 为 `$T/work/data`，`code_pin` 与 `identity_map` 为 `gates` 下的新文件；三个种子文件指向 `$T/code/`（第二波版本）；`deviation` 指向第 3.1 节第 5 步的偏离记录。
- **20261008 的 noise_gates 条目：** ROSTER 在方案一指第一波的（`gates_wave1/GATE_ROSTER.json` 或复制回来的同一份），在方案二指第二波的；P、T、U 指第一波的；K、伪真值、R、V、封存、钉住记录指第二波的；`guard_change` 指第一波的（`receipts.py:397`）。
- **账本：** `ledgers['20261008']` 的 header、index、identities 三个摘要为 `f9878fb4…`、`377c0ffb…`、`018e82f1…`，目录为 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008`。

---

## 4 20261008 的账本核对（第 2 节第 4 问）

`cl308_cpu.py:116-179` 对每颗种子做的项：

| # | 核对项（行） | 方案一：绑定的回执里有没有 | 方案二 | 别的阶段间接覆盖 |
|---|---|---|---|---|
| a | 三个账本文件的 SHA 等于 `LEDGER_SHA`（119-121） | 无（只在第二波 roster 回执里，未绑定） | 有 | **有**：accept 对三个文件逐一复算（`cl308_consumer.py:41-43`） |
| b | HEADER 的 seed、batch_size、store、matmul、deterministic、cache 索引、tools 摘要（122-127） | 无 | 有 | 部分：`load_adapter` 核 checkpoint sha、matmul、deterministic、batch（`cl308_gpu.py:124-127`），不核 store、cache 索引、tools |
| c | HEADER 的 checkpoint 块：path、sha、lineage、epoch 100、checkpoint_complete 100、state、console_counts（128-133） | 无 | 有 | 部分：只核 sha（`cl308_gpu.py:125`） |
| d | INDEX 的 id 与缓存双向相等、无重复（134-137） | 无 | 有 | 部分：R、V 对名册里每个窗口取 `fidx[sid]`，缺则报错；多出的 id 不会被发现 |
| e | ACTION_IDENTITIES 的顺序等于 INDEX（138-140） | 无 | 有 | 无 |
| f | INDEX 每行的 superset_index、file、actions 与缓存一致（148-151） | 无 | 有 | 部分：R、V 用 `fidx[sid]['file']` 读分片 |
| g | ACTION_IDENTITIES 每行的 slot、candidate、action_ids、order_slots 与参照一致（152-156） | 无 | 有 | 部分：V 核分片里的动作键等于参照（`cl308_gpu.py:376-379`），但不读 ACTION_IDENTITIES 文件 |
| h | 分片 SHA 等于 INDEX（157-159） | 无 | 有 | **有**：R、V 用 `read_shard(path, sha)` 逐片核（`cl308_gpu.py:190, 375`；`cl308_forward.py:211-215`） |
| i | 分片内容：键、形状、dtype、有限、top1 = argmax、范围、traj[0] 与 full_s0 逐位相等（160-171） | 无 | 有 | 部分：V 把每个零幅 N2 分片与正式分片的六个字段逐位比对（`cl308_gpu.py:378`），不核 order_* 与 full_s0 |
| j | 动作总数（176-179） | 无 | 有 | 部分：V 记动作数 |

**方案一：** 08 的这些核对仍会做，因为第二波 roster 要跑，但它的回执不进入读取器绑定的链。读取器为 08 绑定的 ROSTER 是第一波的，里面没有 08。

**方案二：** 读取器第 422-423 行要改成第 3.3 节的写法。连锁影响：
- `require('ROSTER', …)` 只看文件存在与 `passed`（`cl308_cpu.py:32-44`；`cl308_gpu.py:42-52`）。
- P、T、U、K、伪真值的回执都不记 ROSTER 的摘要：`bindings()` 只含代码、tools、缓存、账本摘要与运行环境（`cl308_cpu.py:47-49`）。

所以重做 ROSTER **不会**迫使 P、T、U 重做。K 与伪真值本来就要为 08 重做，与 ROSTER 无关。

两个方案并列，不替审查方选。

---

## 5 最少还要允许的差异（第 2 节第 5 问）

| # | 差异 | 文件:行 | 触及数值、规则或噪声流吗 |
|---|---|---|---|
| D1 | 读取器两波钉住记录比较时去掉 `config`（或改为用 `compare_config` 比较）。否则任何第二波钉住记录都通不过 | `receipts.py:29-30`（`WAVE_PIN_FIELDS`）；比较在 `load_waves` 内（`receipts.py:322-324`，`all(p0.get(k) == p1.get(k) for k in WAVE_PIN_FIELDS)`）；成因 `cl308_gpu.py:424` | 不触及：config 本身已由 `compare_config` 核为"只加一块"，并由钉住记录的 `producer_files` 绑定 |
| D2a | 第二波钉住之前把 `$T/code/stage.sh` 改回第一波钉住时的 `d7a06ea0…`（s03：`nice -n 19 ionice -c3`）。第二波全程以低优先级跑 | `stage.sh:14`（现为 `ionice -c2 -n4`）；第 7 次补充第 2 条 | 不触及数值与噪声流；只影响优先级与速度 |
| D2b | 或者读取器比较 `all_code_sha256` 时除三个种子文件外也免比 `stage.sh`（它不是生产文件，`cl308_gpu.py:413-414`） | 读取器 `load_waves`（`receipts.py:316-324`） | 不触及 |
| D3 | 方案一：第 3.2 节的 GATE_ROSTER 换回（不改任何代码）。方案二：读取器第 422-423 行对 ROSTER 放宽 | 第 3.2、3.3 节 | 都不触及 |

**噪声流：** `cl308_forward.py:39-40` 用 `SeedSequence([ROOT_SEED, exp, a_idx, w])`，不含模型种子。20261008 的扰动与 06、07 完全相同，第二波不改动它。

**备忘（不是阻碍）：** 读取器 `compare_sandbox` 在 Windows 上会误判。`os.path.normpath` 把 `/` 改成 `\`，而 checkpoint 与训练配置的路径没有归一。本机用 posixpath 跑通了，见第 7 节。若读取器只在 Linux 上跑，这一条无影响。

---

## 6 代价（第 2 节第 6 问；按第一波实测）

| 步 | 资源 | 第一波实测 | 第二波估计 |
|---|---|---|---|
| roster_w2（三颗） | CPU | 两颗 110 s（GATE_ROSTER） | 约 3 分钟 |
| k_w2（30 个分区） | CPU，受磁盘限制 | 20 个分区 5.84 小时（w1r2，与训练共机） | 约 8.8 小时（每分区约 17.5 分钟） |
| pseudo_w2（三颗） | CPU | 两颗 1,020.8 s | 约 0.43 小时 |
| r_20261008 | GPU | 0.68 小时（07，GPU 0）至 1.24 小时（06，共用卡） | 0.7–1.3 小时 |
| v_20261008 | GPU | 1.73–2.54 小时 | 1.7–2.6 小时 |
| pin、pincheck | CPU | 约 2 分钟 | 约 2 分钟 |
| pos 20261008 ×10 | GPU | 06：首个分区在 idle 类下 3.58 小时，之后 0.92–2.63；07：1.34–2.14（STATUS 记录） | 12–18 小时 |
| seal 20261008 | CPU，读约 35 GB | 2.33 小时 | 约 2.3 小时 |
| accept 20261008 | CPU | 0.72 小时 | 约 0.7 小时 |

**合计：**
- CPU 约 12.3 小时，GPU 约 14.5–22 小时，串行约 27–34 小时。
- 方案一、方案二的计算量相同；方案一只多一次文件换回，几秒钟。

**若取 D2a**（stage.sh 改回 nice 19 与 idle 类）：第一波的 20261006 首个分区在 idle 类、sdb 繁忙时用了 3.58 小时，改为 best-effort 后同类分区约 1.2–1.4 小时。受磁盘限制的 K、正幅写盘与封存可能慢 2–3 倍，总时长可能到 40–60 小时（估计）。

---

## 7 20261008 的 checkpoint、训练配置与账本，以及 sandbox.sh 拟议新增的行（第 2 节第 7 问）

241 实测（#1290、#1291 与 CONFIG_BIND 读取）：

| 项 | 路径 | SHA-256 |
|---|---|---|
| 最终 checkpoint | `/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-b84282ba2af3d479d.ckpt`（18,228,455 B，2026-11-20 10:43:52） | `240f55a9…b7b5a5`，等于读取器 `release.py:44` 登记的值 |
| lineage（RUN_LINEAGE.jsonl） | 同目录上一级 | `15351907…3d2e7a`，等于账本 HEADER 记的 |
| 训练配置 | `/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/configs/womd-s20261008-v2.json`（72,578 B） | `2b8fcfe8…6f683c61` |
| 正式账本目录 | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008`（不在 `phase_b_r3` 下；`phase_b_r3/ledger_20261008` 不存在） | HEADER `f9878fb4…`、INDEX `377c0ffb…`、ACTION_IDENTITIES `018e82f1…` |
| config 的 binds 来源 | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/CONFIG_BIND_20261008.json` | `eef799d5…`（CL250 回报所记） |

**账本 HEADER 的核对项**（ROSTER 第 122-133 行要核的）：全部符合。
- seed 20261008、batch 128、store xy30、matmul highest、deterministic true；
- cache 索引 `cde6c99c…`、tools `914a27ae…`；
- checkpoint 块：path 与 sha 同上，lineage `15351907…`，epoch 100，checkpoint_complete 100，state completed_finished，console_counts 全 0。

**账本不在 `LEDGER_ROOT` 下。** `cl308_common.py:104` 的 `LEDGER_ROOT` 不能改：读取器只许改四张表，见 `receipts.py:127-133`。`ledger_dir()` 读 `LEDGER_ROOT/ledger_<seed>`（`:422-423`），所以在沙箱内把 `phase_b_s3/ledger_20261008` 绑定到 `$LEDGER/ledger_20261008`。读取器 `compare_sandbox` 明文允许这种目标（`receipts.py:218-220` 的说明与 `:256` 的实现）。所有 CL308 工作进程都在沙箱里跑（`stage.sh:14`），宿主上该路径不存在也无妨。

**sandbox.sh 拟议新增的五行原文**（旧行一行不改，第 5-6 行注释里的 "two" 照旧）：

在 `A=(` 之前，第 21 行 `CF7=…` 之后：
```
LEDGER8=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
CK8=$TRAIN/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-b84282ba2af3d479d.ckpt
CF8=$TRAIN/womd-s20261008-v2/configs/womd-s20261008-v2.json
```

在数组内、第 32 行（06/07 的 checkpoint 与配置绑定）之后、收尾行之前：
```
   --ro-bind "$LEDGER8" "$LEDGER/ledger_20261008"
   --ro-bind "$CK8" "$CK8" --ro-bind "$CF8" "$CF8"
```

**拟议的三个文件**（`wave2_plan\proposed\`，附与第一波钉住版本的 diff）：

| 文件 | 第一波钉住 | 拟议第二波 | 改动 |
|---|---|---|---|
| cl308_common.py | `7704c4ad…` | `6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7` | 四张表末尾追加 20261008。SEEDS 那一行只把值改为三元组，行尾注释照旧（仍写着 "20261008 is a declared, pending slot"：注释在被比较的表跨度之内，读取器不比；要不要改注释，留给审查方） |
| cl308_config.json | `e713eff6…` | `d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0` | `binds` 末尾加 `20261008` 块，原样取自 CONFIG_BIND_20261008.json；其 bound_source 与 bound_import 与 20261007 块逐项相同，只有 path、sha256 是 08 自己的 |
| sandbox.sh | `83e468ad…` | `c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f` | 上面五行 |

**本机用读取器自己的函数核过**（以 posixpath 代替 Windows 路径；只读导入 `womdr.receipts`）：
- `compare_common` 返回 20261008；
- `compare_config` 通过；
- `compare_sandbox` 通过，插入 5 行。

另外，`cl308_common.py` 能编译，`sandbox.sh` 通过 `bash -n`。

---

## 8 待定（读不准或需要裁定的）

1. **D1 / D2 的选择**（第 0、5 节）由审查方定。
2. **stage.sh 的现状。** 第 7 次补充改过 `stage.sh`，那是在第一波钉住之后，按当时的规则它不是生产文件。读取器却比较 `all_code_sha256`。这一点第一波的回报里要写明。
3. **SEEDS 那一行的行尾注释** 改不改。
4. **第二波 K 会把 06、07 的 20 个分区再做一遍。** 这是 `cl308_cpu.py:558` 按 `C.SEEDS` 循环的结果；不改代码就省不掉。K 的重启测试只针对第一颗种子（`:561`），第二波照旧做在 20261006 上。
5. **阶段名：** 第二波用新名，避免覆盖第一波的 status 与 log。这只是运行层面的约定，不涉及代码。
6. **读取器 `compare_sandbox` 在 Windows 上的路径归一**（第 5 节备忘），是否要修，由读取器一侧定。
7. **20261007 的封存与验收**（第一波）还在跑。本计划第 1 节的清单反映 00:45 的状态；正式开始第二波前，要按第 3.1 节第 1 步重新列一次。

---

交付时的时钟：2026-11-22 00:52:31（+08:00）。
