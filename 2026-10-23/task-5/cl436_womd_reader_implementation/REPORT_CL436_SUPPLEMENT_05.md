# REPORT_CL436_SUPPLEMENT_05 — 第二波允许的差异扩大到三个文件（未冻结）

2026-11-22（UTC+08:00）。派发 `cl472_dispatches_2205\PROMPT_CL436_SUPPLEMENT_05.md`（`8a42ba68…`），起点 `dev26.tar`（`2e43ebe8…`）。负责人以本派发确认方案 A 范围的扩大。新候选 `exec/stage/dev28.tar`（`5249ea0e…`）。**仍未冻结。**

## 约束执行

- 没有用 workflow skill、子代理或多代理编排。
- 没有读或列任何 WOMD 评估真值、标注内容、确认集或封存集。真实模式只跑到访问之前，没有构造真实提供者。
  - 这次新读的真实文件只有两份：第一波钉住的 `cl308_config.json`（`e713eff6…`）和 `sandbox.sh`（`83e468ad…`），都是代码。
  - 另外列了两个账本父目录下的目录名，只为确认 20261008 账本的位置。
- 冻结核心与规格未改。40 个冻结成员与 `cl308ref/cl308_kernel.py` 与 `dev22` 逐字节相同。
- 241：每次部署先 `nvidia-smi`；`nice -n 19 ionice -c2 -n7`；没碰别人的进程，没用 sudo。全部测试都在 241 上跑。本任务的 ssh 记录在 #1252–#1281 之间，其中有其他会话的编号。

## 改动位置

**生产代码。** 只改了 `womdr/receipts.py`；`noise.py`、`release.py` 与 `dev26` 相同。
- `SEED_FILES`（`receipts.py:31-33`）：三个携带种子绑定的钉住文件，以及它们在各波配置里的键。键分别是 `common_py`、`config_json`、`sandbox_sh`。
- `load_waves`（`receipts.py:284-345`）：
  - 每一波都按摘要绑定这三个文件。钉住记录的 `producer_files` 与 `all_code_sha256` 必须分别等于这三个文件的摘要（`:299-303`）。
  - 两波钉住记录除这三个文件外，`producer_files`、`all_code_sha256` 和其他字段必须完全相同（`:316-324`）。
  - 对三个文件逐一比较：
    - `cl308_common.py`：`compare_common`（`:325`），规则同补充 04；
    - `cl308_config.json`：`compare_config`（`:326-330`）；
    - 新种子的正式账本须已配置（`:331-332`）；
    - `sandbox.sh`：`compare_sandbox`（`:333-335`）。
  - 偏离记录与身份图的核对没有变（`:336-344`）。
- `compare_config`（`receipts.py:146-167`）。
- `compare_sandbox`（`receipts.py:211-281`），辅助函数：
  - `_sh_expand`（`:170-183`）
  - `_sh_assignment`（`:186-188`）
  - `_sh_array`（`:191-197`）
  - `_sh_binds`（`:200-208`）
- 放行：两版的三个文件都在各波配置里以 `[路径, 摘要]` 出现，由 `release.py:113-115`（补充 04 已有）并入 `cl308_gates_all_seeds`，`verify_release` 要求放行清单列出。替身检查 `s05_release_binds_both_configs_and_sandboxes` 核对了这一点。

**替身与测试。**
- `standin/cohort.py`：
  - `config_source`（`:174-188`）和 `sandbox_source`（`:191-221`）按真实布局生成两波的这两个文件；
  - 两波文件与钉住记录在 `:271-286`；
  - 偏离记录覆盖三个文件（`:395-404`）；
  - 各波配置在 `:405-408`。
- `standin/harness.py`：三个新的全入口篡改队列（`:507-510`）和期望的停止（`:571-619`）。
- `standin/harness_s04.py`：
  - 通用的第二波文件改写函数 `mut_file2`（`:168-`）；
  - 第四个文件不同等钉住记录篡改（`:156-164`）；
  - `cl308_config.json` 七项（`:261-`）、`sandbox.sh` 十五项（`:287-`）。
- `standin/harness_supp.py`：
  - `real_format_checks`（`:244-`）在 241 上对真实第一波文件做核对；
  - 真实第一波配置增加 `config_json`、`sandbox_sh` 两项。
- `standin/real_preaccess.py:69-70`：同样增加这两项。

## 三个文件的规则

1. **`cl308_common.py`**：照补充 04。
   - 四张表末尾追加，表外逐行相同，`ALL_SEED_SLOTS` 那一行不变。
   - 另外，`LEDGER_ROOT`（`cl308_common.py:104`）也在表外，所以同样不许改。
2. **`cl308_config.json`**：解析成 JSON 后比较。
   - 新版等于旧版加一个 `binds."20261008"` 块，其余键与值完全相等。
   - 新块的字段集合必须等于 `binds."20261007"` 的字段集合。
   - 早先的块都带 `path`、`sha256`，与 `TRAIN_CONFIG` 一致（`cl308_config.json:43-44, 85-86`）。所以新块的 `path`、`sha256` 必须等于新版 `cl308_common.py` 的 `TRAIN_CONFIG["20261008"]`。这一条是派发之外加的交叉核对。
   - JSON 只改空白时接受。
3. **`sandbox.sh`**：
   - 旧版每一行必须原样、按原顺序出现在新版里（最早匹配子序列）；没对上的新行都算新增行。
   - 新增行只有两种可以接受：
     - 在 bwrap 参数数组（`A=(` 到它的收尾行）之前：一行定义一个新变量，不许重定义旧变量。展开后的值必须是下面之一：20261008 的 checkpoint、训练配置、正式账本目录，或这个账本目录的父目录。
     - 在数组之内、收尾行之前：只能由若干组 `--ro-bind SRC DST` 组成。源和目标按文件自己的变量展开后，必须是 checkpoint→checkpoint、训练配置→训练配置，或正式账本目录→它本身。账本还允许绑到早先种子在沙箱内用的那个位置，即早先种子账本的父目录加 `/ledger_20261008`。
   - 下面这些新增行都拒绝：注释行、空行、`--bind`（可写）、`--setenv`、其他任何参数、数组之后的行。
   - 20261008 的目标路径来源：checkpoint 和训练配置取自新版 `cl308_common.py` 的 `CHECKPOINT`、`TRAIN_CONFIG`（已核过是追加的）；账本目录取自读取器自己配置的、按摘要核过的 20261008 正式账本。
   - 文件完全不变（零新增行）时接受。
4. **其余钉住文件**：两波逐字节相同。比较范围是 `producer_files` 和 `all_code_sha256`（含 `chain.sh`、`stage.sh` 等非生产文件），以及版本、工具、模式、流映射、配置、批大小、运行时等字段。

**为什么账本要允许绑到另一个位置。** 241 上 20261008 的账本在 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008`。前两颗的账本在 `phase_b_r3` 下。CL308 生产代码固定从 `LEDGER_ROOT/ledger_<seed>` 读账本（`cl308_common.py:104, 423`，`LEDGER_ROOT = …/phase_b_r3`），而且这一行在四张表之外，不能改。所以第二波的 `sandbox.sh` 最可能写成：

```
--ro-bind /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008 "$LEDGER/ledger_20261008"
```

规则接受这种写法（源与目标不同），也接受先定义 `LEDGER3=…/phase_b_s3` 再引用。

**与派发描述的出入。**
- 派发写 `sandbox.sh` 第 17–21、34–35 行。钉住的 `83e468ad…` 里，`LEDGER`、`TRAIN`、`CK6`、`CK7`、`CF6`、`CF7` 在第 16–21 行，只读绑定在第 31–32 行。规则不依赖行号。
- 第 5–6 行的注释写着 "the two formal ledger directories … two final checkpoints … two training configs"。如果第二波把它改成 "three"，按"旧行原样保留"会被拒绝。CL308 第二波需要只追加、不改注释。

## 篡改与核对

**全入口篡改队列。** 每个都必须以 `receipt_binding` 停下，停在 `preflight`（`Seal` 先核各波，`seed_main.py:136`），不写 ACCESS 记录。拒绝原因在进程内用入口加载的配置再核一次：
- `wave2_config_changes_earlier`：20261007 块里的一个值被改。原因："cl308_config.json is not the earlier file with one seed block added"。
- `wave2_sandbox_unrelated_bind`：新增 `--ro-bind /etc/hostname /etc/hostname`。原因："sandbox.sh adds a line other than a binding of the new seed ledger, checkpoint or training configuration"。
- `wave2_pin_fourth_file`：第二波钉住记录里 `cl308_forward.py` 的摘要不同。原因："wave 2 pin differs from wave 1 beyond the three seed-binding files"。

补充 04 的三个篡改照旧被拒（公共文件表外改一行、身份图改早先条目、GUARD 日志 is blocked）。

**`harness_s04.py` 的 CL308 waves 类，共 58 项。** 补充 05 新增或改写的有：
- 钉住记录：第四个生产文件不同；非生产代码文件（`stage.sh`）不同；钉住记录不绑定自己的 `cl308_config.json` 或 `sandbox.sh`。
- `cl308_config.json`：
  - 20261007 块的值被改、顶层键被改、多出两个新块、没有新块，四种都拒绝；
  - 新块字段不全、新块不指向 `TRAIN_CONFIG`，拒绝；
  - 只改空白，接受。
- `sandbox.sh`：
  - 拒绝：无关绑定、改了旧注释、重定义 `LEDGER`、指向别处的新变量、注释行、可写绑定、新增 `--setenv`、checkpoint 绑到别处、用 20261007 的账本冒充、数组之后加行、账本源不是配置的那份；
  - 接受：账本从另一目录经新变量绑入、账本以字面路径绑入、文件不变；
  - 新种子账本未配置时拒绝。
- 未改动的两波包：三颗种子完整绑定，`Seal` 各选本波；两波钉住记录恰好在三个文件上不同。

**真实格式核对，在 241 上对钉住的第一波文件做。** 做法：在 `sandbox.sh` 里于 `CK7`、`CF7` 后加 `CK8`、`CF8`；把 `phase_b_s3/ledger_20261008` 绑到 `$LEDGER/ledger_20261008`；加 `CK8`、`CF8` 的只读绑定。20261008 的 checkpoint 路径是假设的，真实路径随第二波公共文件到来；账本目录用真实的。结果：
- 共 4 行新增，接受；
- 再加一条无关绑定，拒绝；
- 把注释里的 "two" 改成 "three"，拒绝；
- 用 20261007 的账本冒充，拒绝；
- `cl308_config.json` 加 20261008 块，接受；改 20261007 的值，拒绝。

## 全入口替身干跑（新候选包）

241 `/home/thsxw/cl436_womd_reader/harness_28`，部署目录 `dev_28`，用的就是 `dev28.tar`。
- rc 0，墙钟 1:35:40（241 负载 19–40）。
- 十三类比较全部通过，1161 项检查，失败 0，步骤错误记录为空。
- 证据 `exec/STANDIN_EVIDENCE_28.json`，SHA `b4a1a6e333d3abd229f3dfa02d5f837934d8429d9a50f805a04773eaf9096e3a`。
- 访问记录只出现在应当完成访问的队列里，六个分波／GUARD 篡改队列一个都没有。

## 真实访问前结果

**20261006：仍然一直通过到访问之前。** 用新候选包在 241 上运行（`/home/thsxw/cl436_womd_reader/preaccess_28`），按入口顺序：
- 账本索引；
- 预检 `Seal`：唯一选中第一波；钉住 `4da65dcd…`、身份图 `844bae60…`，以及第一波配置里的三个文件 `7704c4ad…`、`e713eff6…`、`83e468ad…`；种子清单全部文件重算摘要，十个分区全部通过，用时 5,698 秒；
- 回执阶段：第 001–004 行、波钉住、CL308 十一项、封存摘要、人口。

全部通过，没有构造提供者，没有打开真值一侧。rc 0，墙钟 1:35:02。证据 `exec/REAL_PREACCESS_EVIDENCE_28.json`，SHA `6bf63b2aa3bdff6c348a8fbf2976a43a108bb28eec9710bf2f38db8c30b730da`。

**20261007：〔07〕**

## 候选与证据

| 项 | 值 |
|---|---|
| 新候选部署包 | `exec/stage/dev28.tar`，SHA-256 `5249ea0ec971a80ff0963c1bcfeb7bb2c32cc0f023cbc7d44cf4c0f88b8bde38` |
| 逐文件摘要 | `exec/stage/dev28.tar.sha256`，并入 `CODE_SHA256SUMS.txt`；本机 `code/womdr/*.py`、`code/standin/*.py` 与包内成员逐字节相同 |
| 替身证据 | `exec/STANDIN_EVIDENCE_28.json` `b4a1a6e3…`（1161/1161） |
| 真实访问前证据 | `exec/REAL_PREACCESS_EVIDENCE_28.json` `6bf63b2a…`（20261006 通过）〔07E〕 |
| 与 `dev26` 的差异 | 生产：`womdr/receipts.py`。替身：`standin/cohort.py`、`harness.py`、`harness_s04.py`、`harness_supp.py`、`real_preaccess.py`。冻结成员未变 |

**作废的中间包。** `dev27`（`8dcd4487…`）的快速门里有一项自设的"至少 60 项"计数没过，实际是 58 项，其余全部通过。这条计数检查没有意义，已删去；`dev28` 只差这一行。

## 正式配置的变化

`noise.waves` 每一波新增两项，各为 `[路径, SHA-256]`：
- `config_json`：第一波是 `/home/thsxw/cl131/cl308_womd_noise_w1/code/cl308_config.json`，`e713eff6…`；
- `sandbox_sh`：第一波是 `/home/thsxw/cl131/cl308_womd_noise_w1/code/sandbox.sh`，`83e468ad…`。

第二波填它自己代码目录里的两份。`ledgers.20261008.dir` 必须是 20261008 正式账本的真实目录（241 上是 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008`），第二波 `sandbox.sh` 的账本绑定按它核对。
