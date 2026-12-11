# REPORT_CL436_SUPPLEMENT_04 — CL308 回执绑定：按真实回执、按分波（未冻结）

2026-11-21（UTC+08:00）。派发 `cl469_cl436_supplement_04\PROMPT_CL436_SUPPLEMENT_04.md`（`9808af6f…`），起点 `dev22.tar`（`c08bc01b…`）。新候选 `exec/stage/dev26.tar`（`2e43ebe8…`）。**仍未冻结。**

## 约束执行

- 没有用 workflow skill、子代理或多代理编排。
- 没有读或列任何 WOMD 评估真值、标注内容、确认集或封存集。真实模式只跑到访问之前，没有构造真实提供者。用到的真实输入全部不含标签：
  - 缓存 `WINDOWS.jsonl` 和只含历史的 meta；
  - CL250 核验回执；
  - CL308 第一波的回执、钉住记录、GUARD 记录、身份图、种子清单与分区文件（模型输出）；
  - 评估、训练两侧的人口摘要。
  - CL429 用登记计数，没有打开任何表。
- 冻结核心与规格未改。40 个冻结成员和 `cl308ref/cl308_kernel.py` 与 `dev22` 逐字节相同。
- 241：每次部署先 `nvidia-smi`；`nice -n 19 ionice -c2 -n7`；没碰别人的进程，没用 sudo。全部测试都在 241 上跑。本任务的 ssh 记录在 #1184–#1241 之间，其中有其他会话的编号。
- 没有停下：真实 GUARD 记录里四份沿用日志的 `is_blocked`、`unitraj`、`h5py` 都是 0，`only_install_guards_and_BLOCKED_changed` 为真，六份回执都能按 RESUME3 第三节沿用。

## 改动范围

- 生产代码只改了三处：
  - `womdr/receipts.py` 的 CL308 部分；
  - `womdr/noise.py` 的 `Seal.__init__`；
  - `womdr/release.py:113-115` 一处：`configured_digests` 把每一波配置的文件并入 `cl308_gates_all_seeds`。

  第三处在派发点名的两块之外。派发要求 GUARD 记录和两版公共文件"按摘要绑定进放行清单"，放行核对就在这个函数里，所以必须改；改动只有这一个列表表达式。
- 替身与测试：
  - `standin/cohort.py`（两波生成器）
  - `standin/ref_core.py`（按波找数据目录）
  - `standin/harness.py`（三个篡改队列）
  - `standin/harness_supp.py`（真实回执核对）
  - 新增 `standin/harness_s04.py`（33 项分波核对）
  - 新增 `standin/real_preaccess.py`（真实访问前全链）

## 一、第一波：接受获准沿用的旧回执

**代码核对规则。** `receipts.py:197-212` 的 `code_matches_pin` 对钉住记录 `producer_files` 里的每个文件逐一判断。满足下面两条之一即可：
- 回执 `bindings.code_sha256` 记录的摘要等于钉住摘要；
- 同时满足三点：该回执以自己的名字列在 GUARD 记录的 `reused_receipts` 里（名字映射见 `receipts.py:24`，伪真值对应 `PSEUDOTRUTH`）；回执记录的摘要等于 GUARD 记录 `files[文件].deploy_s03`；`files[文件].w1r4_now` 等于钉住摘要。

**GUARD 记录本身的核对。** `load_waves`（`receipts.py:139-186`）绑定第一波的 `GUARD_CHANGE_RECORD.json`，核对以下几点，任何一点不成立都按 `receipt_binding` 停下（`receipts.py:158-164`）：
- `dispatches` 里两份派发的摘要等于 RESUME3 `13ae51e7…` 和 RESUME4 `babba771…`（`receipts.py:21-22`，已与两份派发文件本身核对）；
- `only_install_guards_and_BLOCKED_changed` 为真；
- 每份沿用日志的 `is_blocked`、`unitraj`、`h5py` 都等于 0；
- `files` 与 `reused_receipts` 都是映射。

**接入绑定流程。** 在 `bind_noise_gates`（`receipts.py:215-322`）里：
- GUARD 记录作为第十一个必需项（`NOISE_GATES`，`receipts.py:13-14`）按摘要绑定，而且必须就是第一波那一份（`receipts.py:237`）。
- 它和钉住记录一样是记录、不是闸门，不要求 `passed` 标志（`receipts.py:228`）。
- 代码核对用在 P、T、U（`receipts.py:260`）、名册（`:261`）、K（`:274`）、伪真值（`:283-284`）、R（`:288`）、V（`:298`）。R、V 原来不核代码，现在也核；它们不在沿用名单里，只能等于钉住摘要。

**放行与其余核对。** GUARD 记录经 `noise_gates.<seed>.guard_change` 和第一波配置进入 `configured_digests`（`release.py:107-116`）。`verify_release` 要求放行清单列出它（`release.py:240-243`）。覆盖、计数、通过标志、与封存的链，这些核对都没有变。

## 二、第二波：方案 A

**第二波钉住记录。** `load_waves` 对第二波及以后各波核对：
- 每波的钉住记录必须绑定它自己那份 `cl308_common.py`（`receipts.py:152-154`）；
- 与第一波相比，钉住记录的 `producer_files`、`all_code_sha256` 除 `cl308_common.py` 外完全相等，`WAVE_PIN_FIELDS`（`receipts.py:27-28`：版本、工具、模式、流映射、配置、批大小、运行时）也相等（`receipts.py:166-174`）。

**公共文件的逐行比较。** 读取器自己比较两版 `cl308_common.py`：
- `common_tables`（`receipts.py:101-117`）用 ast 找出四张表 `SEEDS`、`LEDGER_SHA`、`CHECKPOINT`、`TRAIN_CONFIG` 的顶层赋值。某张表重复赋值或缺失都会停下。
- `compare_common`（`receipts.py:120-136`）要求：
  - 四张表之外的每一行完全相同；
  - `SEEDS` 是前一版的元组在末尾追加一颗；
  - 三张字典表是旧键按原顺序、末尾只多这一颗，旧值不变。
- 偏离记录必须写出两侧摘要（`receipts.py:176-177`）。

**身份图。** 两张图的键序必须相同；除 `formal_shards` 外，每行逐项相等（缓存摘要、折、计数等都在其中）；旧种子的 `formal_shards` 逐项相等；新种子必须在场（`receipts.py:178-184`）。

**按种子选波。** 绑定时：
- `check_seed_pins`（`receipts.py:188-194`）要求每颗种子绑定某一波的钉住记录。
- `bind_noise_gates` 按种子绑定的钉住记录确定它属于哪一波（`receipts.py:235-236`；GUARD 记录必须是第一波那份：`:237`）。
- 代码核对先比本波钉住，再比第一波钉住（`receipts.py:242-244`）。所以第二波共用的名册、P、T、U 按第一节规则成立。
- 名册、P、T、U 必须列在第一波钉住记录的 `gate_receipts` 里（`receipts.py:262-263`）。
- K、伪真值、R、V 必须覆盖请求的种子（原有核对，`receipts.py:264-298`）。
- 封存里的身份图必须是本波的（`receipts.py:318`）。

**`Seal` 的选波。** `noise.py:75-107` 的 `Seal`：
- 封存路径取自 `noise_gates.<seed>.positive_seal`，摘要必须等于 `noise.seal_sha256.<seed>`。
- 由封存里的 `code_pin_sha256`、`identity_map_sha256` 和封存所在目录唯一确定一波（`noise.py:90-97`）。
- 分区目录、钉住记录和身份图都取自这一波（`noise.py:98-107`）。
- 原来的 `noise.gates_dir`、`data_dir`、`identity_map_sha256` 三个键已经删除。

## 替身：两波的全部文件与篡改

`standin/cohort.py:149-445` 按真实形态生成两波。

第一波（20261006、20261007）：
- 六份共享回执记录 `deploy_s03` 的两份旧摘要；
- GUARD 记录（`files` 三个版本键、`reused_receipts`、`reuse_checks`、`dispatches`）；
- R、V 记录钉住摘要；
- 钉住记录、身份图、分区和封存。

第二波（20261008）：
- `cl308_common.py` 只在四张表末尾追加 08（生成函数 `cohort.py:149-171`，表的排布照真实文件 `:118-140`）；
- 新钉住记录，只有公共文件摘要不同；
- 偏离记录：两侧摘要加完整 unified diff，并引用裁定 `fef85b26…`；
- 新身份图，前两颗的条目与第一波相同；
- 08 自己的 K、伪真值、R、V、十个分区和封存。

名册、P、T、U 两波共用。30 组根清单由三颗种子的分区组成。

**篡改队列。** 三个队列都走全入口，必须以 `receipt_binding` 停下，而且在访问之前，不写 ACCESS 记录（`harness.py:503-506, 572-606`）。停的阶段是 `preflight`：噪声挂钩的 `Seal` 在预检里先核各波（`seed_main.py:136`），早于回执阶段。
- `wave2_common_extra_line`：种子表之外改了一行；
- `wave2_imap_changes_earlier`：改了 20261006 的一个身份图条目；
- `guard_is_blocked`：一份沿用日志出现 is blocked。

`STOP.json` 只记有界标签，所以拒绝原因在进程内用入口实际加载的配置再核一次，必须分别是：
- "cl308_common.py changed outside the four seed tables"
- "wave 2 identity map changes an earlier entry"
- "GUARD_CHANGE_RECORD does not establish the approved reuse"

**`harness_s04.py` 的 33 项。** 每项改动一份绑定文件，另存新路径并按摘要重新绑定，然后断言确切的拒绝原因：
- 第一节：
  - 旧摘要但未列入沿用名单；
  - 以别的名字列入；
  - GUARD 新摘要不是钉住摘要；
  - GUARD 旧摘要与回执不符；
  - 派发摘要不符；
  - 沿用核对为假；
  - R 记录旧摘要；
  - 绑定了另一份 GUARD 记录。
- 第二节：
  - 第二波钉住记录多改一个生产文件，或改一个字段；
  - 钉住记录不绑定自己的公共文件；
  - 表内旧值被改；
  - `SEEDS` 顺序被改；
  - 表外一行被改；
  - 偏离记录只写一侧摘要；
  - 身份图缺新种子、改折、改键序；
  - 08 用第一波的 K 或伪真值或钉住记录；
  - 种子绑定无归属的钉住记录；
  - 封存所在目录与所选波不符。
- 正向：
  - 三颗种子在未改动的包上完整绑定，`Seal` 全部通过且各自选到本波目录；
  - 共享回执在第二波必须借第一波钉住记录才成立；
  - 表内只加空行时接受；
  - 放行配置摘要含两版公共文件、两份钉住记录、两张身份图、GUARD 记录和偏离记录。

## 真实回执：20261006 与 20261007

**20261006：从回执绑定一步完整通过，停在访问之前。**

`standin/real_preaccess.py` 在 241 上按入口顺序跑，配置用第一波的真实值（见文末），不构造提供者。顺序是：
1. 账本索引（`seed_main.py:124`）；
2. 预检里噪声挂钩的 `Seal`（`seed_main.py:126-136`）；
3. 回执阶段（`seed_main.py:138-161`）。

候选包 `dev26` 上的结果（运行根 241 `/home/thsxw/cl436_womd_reader/preaccess_26`，证据 `exec/REAL_PREACCESS_EVIDENCE_26.json` `5a98f2416e6bd43cfb8ec7359a97e9ed42ea47acaca919831fe01d96e1e41abc`），逐步如下：
- **输入：**
  - 缓存 `WINDOWS.jsonl` 摘要 `cde6c99c…` 相符；全部 meta 核过摘要。
  - CL308 期望的名册合计（`cl308_common.py:136-141`）与本缓存算出的一致。
  - 账本索引摘要等于 CL308 `LEDGER_SHA`。
- **预检：**
  - `Seal` 唯一选中第一波：封存里的钉住 `4da65dcd…`、身份图 `844bae60…` 和所在目录都对得上。
  - 身份图逐行对照缓存、账本和折；种子清单里的每个文件都重算了大小和摘要。
  - 十个分区的头、索引、启动记录、运行记录和逐窗行数全部通过（这一步在 241 负载 25–35 下用了 5,141 秒；dev25 上同一步 3,889 秒，结果相同）。
- **回执：**
  - 第 001–004 行对照全部通过；种子绑定的钉住记录属于第一波。
  - CL308 十一项全部 pass：名册、P、T、U、K、伪真值、R、V、封存、钉住记录、GUARD 记录。
    - 六份共享回执按第一节规则通过：两个生产文件都是 `deploy_s03` → `w1r4_now`，并且各自以本名列在 `reused_receipts` 里。
    - R、V 等于钉住摘要。
  - 封存摘要等于配置的 `noise.seal_sha256`。
  - 人口回执核对通过。
- 封存在 `gate_receipts_sha256` 里记录的六份共享回执，正是 GUARD 记录 `reused_receipts` 里的那六份。

30 组根清单要到放行时才有，所以 `Seal` 的根核对（`noise.py:216`）没有执行；放行时由 `verify_release` 和带根的 `Seal` 执行。同一候选包的替身干跑里也跑了真实回执核对（`harness_supp.py:242`，不读分区，只核绑定），结果相同：06 全部 pass，第一波可以加载，三颗种子共享第一波钉住记录。

**20261007：停在预检。**

它的封存 `SEED_SEAL_20261007.json` 在 241 上还不存在。
- 按入口顺序，它在 `preflight` 阶段以 `noise_seal` 停下，原因是 "no sealed CL308 package bound for this seed"（`noise.py:82-83`）。
- 只跑回执绑定时，它停在 "noise gate positive_seal absent"。它的其余十项（名册、P、T、U、K、伪真值、R、V、钉住记录、GUARD 记录）已经在 241 上，通过标志都为真；账本索引摘要也已相符。

封存出来后，在 241 上用同一候选包重跑下面这条命令。脚本会按文件自动绑定 `SEED_SEAL_20261007.json`：

```
python -B -m standin.real_preaccess <新输出目录> 20261007
```

**20261008：** 第二波还没产出。回执绑定停在第一个缺失的回执 "noise gate R absent"。

## 真实文件与派发描述的差异（逐项）

1. **GUARD 记录按文件保存多个版本，不是一对"旧／新"。**
   - 真实格式：`files.cl308_common.py = {deploy_s03, w1r3, w1r4_now}`，`files.sandbox.sh = {deploy_s03, w1r4_now}`。
   - 六份回执记录的正是 `deploy_s03` 两份摘要，`w1r4_now` 等于钉住摘要（`4da65dcd…` 里 `7704c4ad…`、`83e468ad…`）。
   - 读取器取 `deploy_s03` 为"旧摘要"、`w1r4_now` 为"新摘要"。中间版 `w1r3` 不被接受。
2. **差异涉及两个文件，不只公共文件。** `cl308_common.py` 和 `sandbox.sh` 两个生产文件的摘要都与钉住记录不同。规则逐文件判断，两个文件都要按上面的条件成立。
3. **GUARD 记录带 `reused_receipts`。** 它按名字列出六份回执的摘要（ROSTER、P、T、U、K、PSEUDOTRUTH）。读取器另外要求：凭旧摘要过关的回执必须以自己的名字列在这里。这比派发描述的条件更严；R、V 不能凭旧摘要过关。
4. **GUARD 记录没有 `passed` 字段。** 它按记录处理，不按闸门处理（`receipts.py:228`）。"is blocked" 在真实记录里不是日志原文，而是每份日志的计数字段 `is_blocked`（还有 `unitraj`、`h5py`）。读取器要求这些计数都为 0。
5. **公共文件里四张表之间夹着第五个顶层名字。** 真实 `cl308_common.py:119` 是 `ALL_SEED_SLOTS`，位于 `SEEDS`（`:118`）与 `LEDGER_SHA`（`:120`）之间。它不是四张表之一，第一波文件里已经声明了 20261008 这个槽位。读取器要求它在第二波逐行不变。这与裁定第 27 行"差异只限四张种子表与 `SEEDS` 元组"一致。
6. **第一波钉住记录的 `gate_receipts`。** 它列出六份共享回执和 06、07 的 R、V。读取器按第一波这份核对名册、P、T、U 的列名。
7. **第二波的真实文件名尚不存在。** 替身的偏离记录名为 `DEVIATION_cl308_common.json`。读取器不认文件名，只认配置里按摘要绑定的 `noise.waves[i].deviation`，要求其中写出两侧摘要。等真实第二波产出后，以真实文件为准再核一次。

## 候选与证据

| 项 | 值 |
|---|---|
| 新候选部署包 | `exec/stage/dev26.tar`，SHA-256 `2e43ebe8df67e489835cd8214c01e484956f69e138bac906d0f8751a6ed63773` |
| 逐文件摘要 | `exec/stage/dev26.tar.sha256`，并入 `CODE_SHA256SUMS.txt`；本机 `code/womdr/*.py`、`code/standin/*.py` 与包内成员逐字节相同 |
| 替身全入口干跑 | 241 `/home/thsxw/cl436_womd_reader/harness_26`（部署目录 `dev_26`），用的就是这个部署包。rc 0，墙钟 1:33:46（241 负载 25–35）。十三类比较（新增 "CL308 waves"）全部通过，1121 项检查，失败 0，步骤错误记录为空 |
| 替身证据 | `exec/STANDIN_EVIDENCE_26.json`，SHA `28827eb8c054f5856ef237fcb3639a0190c4266bc1492cd021003b4fc0f8abe0` |
| 真实访问前全链 | 241 `/home/thsxw/cl436_womd_reader/preaccess_26`，同一部署包，rc 0，墙钟 1:25:42 |
| 真实证据 | `exec/REAL_PREACCESS_EVIDENCE_26.json`，SHA `5a98f2416e6bd43cfb8ec7359a97e9ed42ea47acaca919831fe01d96e1e41abc` |
| 与 `dev22` 的差异 | 生产：`womdr/receipts.py`、`womdr/noise.py`、`womdr/release.py`。替身：`standin/cohort.py`、`ref_core.py`、`harness.py`、`harness_supp.py`，新增 `harness_s04.py`、`real_preaccess.py`。40 个冻结成员与 `cl308ref/cl308_kernel.py` 未变 |

**作废的中间包。**
- `dev23`（`30db3916…`）：只做了 241 冒烟（#1188–1189）。
- `dev24`（`c0cf413c…`）：发现 `RECEIPT_GUARD_NAME` 定义了却没用，于是把沿用规则收紧为"以本名列入"，这个包作废；它在 241 上已启动的运行没有取回。
- `dev25`（`c0a97510…`）：替身 1121 项里有 6 项失败，都在测试一侧。三个篡改队列在 `preflight` 停（`Seal` 先核各波，`seed_main.py:136`），测试却写成期望 `receipts`。拒绝原因和"访问之前"本身都对。`dev26` 只改了 `standin/harness.py` 里的这条期望。`dev25` 的真实访问前运行结果与 `dev26` 相同（证据 `exec/REAL_PREACCESS_EVIDENCE_25.json` `51c0685d…`、`exec/STANDIN_EVIDENCE_25.json` `d3f35e21…`）。

## 正式配置的变化（替身配置已有，正式配置在最终冻结时补齐）

- 删去 `noise.gates_dir`、`noise.data_dir`、`noise.identity_map_sha256`。
- 新增 `noise.waves`，是一个列表，每波一项：
  - `gates_dir`、`data_dir`；
  - `code_pin`、`identity_map`、`common_py`，各为 `[路径, SHA-256]`；
  - 第一波另有 `guard_change`，以后各波另有 `deviation`。
- `noise_gates.<seed>` 增 `guard_change`（第一波 GUARD 记录）；`code_pin` 为该种子所属那一波的钉住记录。
- 第一波真实值：
  - `gates_dir = /home/thsxw/cl131/cl308_womd_noise_w1/work/gates`，`data_dir = …/work/data`
  - `code_pin` `4da65dcd…`
  - `identity_map` `844bae60…`
  - `common_py = /home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_common.py` `7704c4ad…`
  - `guard_change` `6dc2126f…`
