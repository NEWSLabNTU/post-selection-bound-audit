# REPORT_CL436_SUPPLEMENT_06 — 读取器与 CL308 第二波计划对齐（未冻结）

2026-11-22（UTC+08:00）。派发 `cl477_cl308_wave2\PROMPT_CL436_SUPPLEMENT_06.md`（`22efdd7a…`），起点 `dev28.tar`（`5249ea0e…`）。依据：裁定 `RULINGS_2026-11-22_0100_cl308_wave2.md` 第 1–3 条，以及 CL308 计划 `wave2_plan\WAVE2_RUN_PLAN.md`（`0dfcb4ea…`，本机重算相符）。新候选 `exec/stage/dev29.tar`（`c38b1237…`）。**仍未冻结。**

## 约束执行

- 没有用 workflow skill、子代理或多代理编排。
- 生产代码只改了 `womdr/receipts.py`；替身与测试改在 `standin/`。冻结成员与 `dev22` 逐字节相同。
- 包内新增三个绑定成员 `receipts_real/cl308_wave2_proposed/`，是 CL308 拟议的三个文件，构建时核对摘要。正例核对要用它们。
- 没有读或列任何 WOMD 评估真值或标注。这次新读的真实文件只有两类：
  - 20261008 正式账本的 `INDEX.json`：分片文件名与摘要，不含标签；其摘要等于登记的 `377c0ffb…`；
  - 第一波的回执与代码：复制到本任务自己的目录，作正例布局。
- 241：每次部署先 `nvidia-smi`；`nice -n 19 ionice -c2 -n7`；没碰别人的进程，没用 sudo。全部测试都在 241 上跑。ssh 记录从 #1299 起，其中有其他会话的编号。

## 改动位置（`womdr/receipts.py`）

1. **`config` 字段。**
   - `WAVE_PIN_FIELDS`（`receipts.py:29-32`）去掉了 `config`。
   - 每一波加载时核：钉住记录的 `config` 解析后，必须等于本波绑定的 `cl308_config.json` 解析后（`receipts.py:310-320`）。
   - 钉住记录里 `config` 存的是解析后的对象（`cl308_gpu.py:424`），若是 JSON 文本也先解析再比。
   - 不等时停在 "wave N pin config differs from its cl308_config.json"。
2. **`stage.sh`。**
   - 允许的两个摘要定义在 `STAGE_SH_VERSIONS`（`receipts.py:33-36`）：`d7a06ea0…`（第一波钉住时）、`0e88a38b…`（RESUME7 版）。
   - 比较两波 `all_code_sha256` 时，两侧的 `stage.sh` 都必须在这两个之一，缺失也不行；比完再从比较中剔除（`receipts.py:337-341`）。
   - 其余非种子文件仍须逐字节相同（`:342-343`）。
   - 不符时停在 "stage.sh is not one of the two known versions"。
3. **ROSTER。** `receipts.py:441-447`，即原第 422–423 行：
   - 绑定的 ROSTER 回执必须是本颗种子所在波的钉住记录 `gate_receipts['ROSTER']` 列出的那份。
   - P、T、U 仍须是第一波钉住记录列出的。
   - 不符时停在 "the bound ROSTER receipt is not the one listed by its wave's pin"。
   - ROSTER 的代码核对（`:440`）照旧。第二波的 ROSTER 是在第二波代码下产出的，所以按第二波钉住记录成立。

## 替身

**生成器（`standin/cohort.py`）。**
- 两波钉住记录都带 `config`，即解析后的本波 `cl308_config.json`（`:396-407`）。
- `all_code_sha256` 带 `stage.sh`：第一波 `d7a06ea0…`，第二波 `0e88a38b…`（`:288-292`）。
- 第二波在第二波代码下重做覆盖三颗种子的 ROSTER，第二波钉住记录列出它（`:401-404`）。20261008 绑定这份，20261006、20261007 仍绑定第一波的（`:503, 513-514`）。

**全入口篡改（`standin/harness.py:511-514`）。** 都在访问前被拒，拒绝原因在进程内再核一次（`:575-647`）：
- `wave2_pin_config_mismatch`：第二波钉住记录的 `config` 是第一波的文件。停在 `preflight`，原因 "wave 2 pin config differs from its cl308_config.json"。
- `wave2_stage_sh_third`：`stage.sh` 是第三个摘要。停在 `preflight`，原因 "stage.sh is not one of the two known versions"。
- `wave2_roster_not_listed`：20261008 绑定第一波的 ROSTER。
  - 两波本身都没问题，所以 20261006、20261007 都正常完成，20261008 在自己的回执阶段停下，原因 "the bound ROSTER receipt is not the one listed by its wave's pin"。
  - 20261008 没有写 ACCESS 记录。
  - 原因用绑定函数在入口加载的配置上再核一次。

**CL308 waves 类（`standin/harness_s04.py`），共 67 项。** 补充 06 新增或改写的有：
- `config`：
  - 第一波、第二波钉住记录的 `config` 各自不等于本波文件时，拒绝；
  - `config` 以 JSON 文本存放时，接受；
  - 改写第二波 `cl308_config.json` 的各项篡改同步改钉住记录的 `config`，所以测到的仍是 `compare_config` 的拒绝。
- `stage.sh`：第三个摘要、缺失，拒绝；第二波用第一波版本，接受。
- 非种子代码文件（`other.py`）不同：仍拒绝。
- ROSTER：
  - 08 用第一波的 ROSTER，拒绝；
  - 06 用第二波的 ROSTER，以代码不符拒绝；
  - 08 绑定的是第二波钉住记录列出的那份，而且与第一波的不同；
  - 08 改绑第一波钉住记录时，现在先停在 ROSTER 的代码核对。

**正例：拟议的三个真实文件，按计划第 3.5 节布局。** 函数是 `standin/harness_supp.py:319-452` 的 `real_wave2_proposed_check`。在 241 上于本任务目录内构造：
- 第一波：
  - `gates_wave1/` 是第一波真实回执的逐字节拷贝：钉住 `4da65dcd…`、GUARD 记录、身份图 `844bae60…`、名册、P、T、U、K、伪真值、06 的 R、V、封存和清单；
  - `gates_wave1/code_wave1/` 是第一波钉住的三个文件。
- 第二波：
  - `code/` 是拟议的 `6918ead2…`、`d6fb7357…`、`c43347ad…`；
  - `gates/CODE_PIN.json` 按 `cl308_gpu.py:417-432` 的字段，由第一波钉住记录派生：三个拟议摘要；`stage.sh` 为 `0e88a38b…`；`config` 为拟议的 `cl308_config.json`。ROSTER、K、伪真值三个回执摘要是占位，那三份回执还不存在。
  - 第二波身份图 = 第一波各行，加上取自 20261008 真实账本 `INDEX.json` 的正式分片；
  - 偏离记录写出两侧 common 摘要；
  - 20261008 账本配置在它的真实目录 `phase_b_s3/ledger_20261008`。

结果全部通过：
- 拷贝逐文件摘要相同；拟议文件就是审过的那三份；08 账本索引摘要等于登记值。
- 两波加载通过：新种子是 20261008，`sandbox.sh` 新增 5 行，正是计划第 7 节那五行。
- 20261006 经由 `gates_wave1` 的第一波，十一项回执全部绑定通过。
- `Seal` 为 20261006 选中 `gates_wave1` 的第一波。这里跳过了分区重算；全量重算由 `real_preaccess` 做。
- 第二波钉住记录的 `config` 换成第一波的，拒绝；`stage.sh` 换成第三个摘要，拒绝。

## 全入口替身干跑（新候选包）

241 `/home/thsxw/cl436_womd_reader/harness_29`，部署目录 `dev_29`，用的就是 `dev29.tar`。
- rc 0，墙钟 1:26:36（241 负载 41–53）。
- 十三类比较全部通过，1188 项检查，失败 0，步骤错误记录为空。
- 证据 `exec/STANDIN_EVIDENCE_29.json`，SHA `be1ddd42d90ff7f644670906efc2e91d937f68446bab30e1295d6d246fe6c3e0`。
- 分波／GUARD 篡改队列里，只有 `wave2_roster_not_listed` 有 06、07 两份访问记录。按设计应当如此，08 没有。

## 真实访问前结果

**20261006：仍然一直通过到访问之前。** 新候选包，241 `/home/thsxw/cl436_womd_reader/preaccess_29`。
- 账本索引通过。
- 预检 `Seal` 通过：唯一选中第一波；种子清单全部文件重算摘要，十个分区全部通过，用时 5,565 秒。
- 回执阶段通过：第 001–004 行；波钉住（第一波钉住记录的 `config` 等于 `e713eff6…` 解析后）；CL308 十一项（ROSTER 是第一波钉住记录列出的 `284c31d2…`）；封存摘要；人口。
- 没有构造提供者，没有打开真值一侧。rc 0，墙钟 1:32:45。
- 证据 `exec/REAL_PREACCESS_EVIDENCE_29.json`，SHA `7bd332a659270891c4ca4265ab033a442ec48b9078fad4fe050581cc5be1c35d`。

同一次干跑里的真实回执核对（`harness_supp.real_receipts_check`）与真实格式核对，也都在新规则下通过。

**20261007：〔07〕**

补充 05 报告里 20261007 那一节的占位，由本节取代；补充 05 报告本身未改，保持 `710d5664…`。补充 05 时在 241 上布置的 `dev28` 守候脚本已经作废：在它的输出路径上放了一个普通文件，封存出现时它会立即失败，不会读数据。现在由 `dev29` 的守候脚本 `watch07_29` 在封存稳定 15 分钟后运行。

## 候选与证据

| 项 | 值 |
|---|---|
| 新候选部署包 | `exec/stage/dev29.tar`，SHA-256 `c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc` |
| 逐文件摘要 | `exec/stage/dev29.tar.sha256`，并入 `CODE_SHA256SUMS.txt`；本机 `code/womdr/*.py`、`code/standin/*.py` 与包内成员逐字节相同 |
| 替身证据 | `exec/STANDIN_EVIDENCE_29.json` `be1ddd42…`（1188/1188） |
| 真实访问前证据 | `exec/REAL_PREACCESS_EVIDENCE_29.json` `7bd332a6…`（20261006 通过）〔07E〕 |
| 与 `dev28` 的差异 | 生产：`womdr/receipts.py`。替身：`standin/cohort.py`、`harness.py`、`harness_s04.py`、`harness_supp.py`。新增绑定成员 `receipts_real/cl308_wave2_proposed/`（三个拟议文件）。冻结成员未变 |

## 正式配置（按计划第 3.5 节、ROSTER 方案二）

- **第一波：**
  - `gates_dir`、`code_pin`、`identity_map`、`guard_change` 指向 `$T/work/gates_wave1/…`；
  - `common_py`、`config_json`、`sandbox_sh` 指向 `$T/work/gates_wave1/code_wave1/…`；
  - 摘要都不变；`data_dir` 仍是 `$T/work/data`。
  - 20261006、20261007 的 `noise_gates` 全部指向 `gates_wave1` 下的拷贝，其中 `positive_seal` 也必须指向那里，`Seal` 按封存所在目录选波。
- **第二波：**
  - `gates_dir` 为 `$T/work/gates`，`data_dir` 为 `$T/work/data`；
  - `code_pin`、`identity_map` 为 `gates` 下第二波的新文件；
  - 三个种子文件指向 `$T/code/`；
  - `deviation` 指向 `DEVIATION_WAVE2.md`。
- **20261008 的 `noise_gates`：**
  - ROSTER、K、伪真值、R、V、封存、钉住记录取第二波的；
  - P、T、U 取第一波的；
  - `guard_change` 取第一波的。
- **账本：** `ledgers['20261008']` 的三个摘要为 `f9878fb4…`、`377c0ffb…`、`018e82f1…`，目录为 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008`。
