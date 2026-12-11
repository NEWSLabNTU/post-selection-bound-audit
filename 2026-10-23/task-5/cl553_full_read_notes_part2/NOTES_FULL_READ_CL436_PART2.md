# CL553 审查方记录：CL436 dev33 全读，第二部分（接 `D:\Codex\2026-10-23\task-5\cl550_full_read_notes\NOTES_FULL_READ_CL436_CL471.md`，`ac24950fdd4a5f9d55e32ad68ca07c28b6f49db0f531668d1a5f3d8eb43bfcde`）

本文件只是审查方自己的阅读记录，不是派发，不批准任何启动、冻结或改动。行号指 `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\s12\stage\dev33\` 下的文件。

## A 我自己逐行读的（2026-11-23 02:26 起）

`womdr\common.py`（121 行）、`womdr\draws.py`（152）、`womdr\item11.py`（96）、`womdr\projection_bindings.py`（44）、`womdr\items18.py`（263）、`womdr\step1a.py`（212）、`womdr\projection_sign.py`（251）、`womdr\projection_sign_joint.py`（183）、`womdr\hooks.py`（39，重读）、`womdr\readings.py` 第 96–683 行、`womdr\scoring.py` 第 18–92 行、`womdr\seed_main.py` 第 205–262 行（重读）、`womdr\item12.py` 第 44–112 行（重读）、`womdr\wrappers.py` 第 60–135、168–200、244–275 行（重读）。

## B 新读到的事实

### B1 投影符号（S1）这一项：访问前就能发现的失败不会挡住读真值，而且一颗种子失败会让整个站点读法作废

- `womdr\hooks.py:28–32`：导入 `projection_sign` 失败时换成 `ProjectionSignUnavailable`，种子照常往下走。
- `womdr\seed_main.py:136`：各钩子的 `prepare` 在访问前调用。`womdr\projection_sign.py:219–223`：`prepare` 里 `load_core()`（核对三个核心模块的路径与摘要，第 37–46 行）抛错时被接住，只记下类别，不向上抛。
- `womdr\projection_sign.py:225–251`：`run` 在访问之后执行，`ex['core'] is None` 时只写一份 failed 记录。
- `womdr\projection_sign_joint.py:121, 125, 160`：通过可用性闸的种子里只要有一颗的 S1 记录是失败，`failed` 为真，站点的 mean、tier、reading 全是 None，理由是 `'this analysis failed for an interpretable seed; pending a ruling, no second read'`（第 19 行）。
- 含义（推断）：S1 是论文里投影符号的确认性读数。一个不读真值就能发现的问题（核心文件摘要不符、导入失败）不会阻止该种子把唯一一次读取花掉，花掉之后整个 S1 站点读法没有了。登记 7.4 条要求“失败隔离、不向宿主抛出”，代码照做了；所以这只能由启动前的检查来挡：启动脚本在读真值之前，用正式环境实际导入并运行一次 `load_core()`，不过就不启动。
- 同一钩子在访问后还有四个与标签无关的停下条件：`donor_sequence_absent`（第 165–167 行，第 12 项没有留下抽样记录；`womdr\item12.py:78–109` 里任何异常都会把它置空）、`donor_sequence`（第 190–191 行，每窗抽样数须为 0 或 20）、`donor_sequence_mismatch`（第 199–201 行）、`projection_identity`（第 203–205 行）。只有整链演练能在读真值前走到它们。

### B2 访问之后才执行、但条件与标签无关的停下点（补 cl550 的清单）

| 位置 | 条件 | 访问前是否有同样的检查 |
|---|---|---|
| `womdr\seed_main.py:224–225` `ledger_identity` | 每窗动作数 | `womdr\preflight.py:108–126` 访问前整遍核过账本分片（已核） |
| `womdr\seed_main.py:227–229` `object_identity` | stage-0 对象表与槽位、候选表不一致 | 没有：我查了 `preflight.py`、`inputs.py`、`census.py`、`provider.py` 的全部 `raise Stop` 行，访问前只有 `census.py:22–31` 核 stage-0 的表长与字段，不比对 ID |
| `womdr\items18.py:68–70` `boundary_identity` | 边界交换动作不唯一 | 间接有：`womdr\preflight.py:113–122` 核动作表等于完整枚举，再加上一行的 `object_identity` 成立即唯一（推断） |
| `womdr\scoring.py:55–56` `ledger_values` | 存下的概率和不为 1（容差 1e-6） | 有：`womdr\preflight.py:133–135` |
| `womdr\scoring.py:38–40` `ledger_identity` | S0 须是唯一的第一个动作 | 有：`womdr\preflight.py:36–44, 120–122`（动作表须等于枚举，S0 在首位） |
| `scorer\reference_predictors.py` `cv_state` | 历史形状不是 (21,2)、第 20 帧无效 | 没有（cl550 已记） |

### B3 三次读取都花掉之后、数值容差为 1e-9 的三处停下（都在 joint）

- `womdr\wrappers.py:62–63`（`TOL_D_MM = 1e-9`）：存下的 D 与 J0−J。
- `womdr\step1a.py:114–115`（`TOL_PREFIX = 1e-9`）：两条路径在前 2,000 行抽样上的比值与分子均值。
- `womdr\readings.py:198–205`：W1 = W2 + W4，按场景、点值、逐次抽样三处都要 ≤ 1e-9 mm，否则 `arms_identity`。
- 我的估算（推断，不是实测）：数值在 mm 量级 1e2–1e4 时，浮点误差在 1e-12–1e-11，远小于 1e-9；量级到 1e6 mm 才接近。结论：演练用的合成真值必须让增益的量级与真实接近，否则这三处容差在演练里等于没测。

### B4 读过后没有发现问题的

- `womdr\readings.py:345` 把参数 `R`（抽样行数）重新赋值成一个读数；其后函数里不再把 `R` 当行数用（`R` 的用处只在第 195、234 行），无害。
- `womdr\readings.py:519, 529, 559, 565–573, 626`：对带为空的情况都有先行判断。
- `womdr\readings.py:659`：`T4|same` 恒为整数（`womdr\wrappers.py:250–251`），除数为 0 时有判断。
- `womdr\item11.py`：H、J0 恒为浮点数（`womdr\wrappers.py:76, 84, 102–104`）；小格（≤4）只给计数。
- `womdr\draws.py`：共享矩阵 20000×n 的 int64，n 最多 5858，约 0.94 GB；带为空时返回 None，不抛错。

## C 并列（补 cl550）

- `womdr\items18.py:81`：`np.argmax(D)` 取行优先的第一个最大值；`:146` 删除同理。
- `womdr\step1a.py:29–38`：CL168 的并列规则是“最小的出槽位，再按入方 ID 的字节序”，并把并列个数记入 `positive_ties`，不停下。
- 只有 CL176 遇到正的并列会停（`womdr\wrappers.py:421–422`，cl550 已记）。

### B5 真实提供者里只在访问之后执行、而且只有真值文件才能触发的停下

`womdr\provider.py:279–323`（`second_scan`、`source_authentication`、`source_identity`、`source_shape`、`native_path` 四种、`mask_identity`）与 `:331–363`（标注的顺序、摘要、记录、连接）。这些行读的就是受保护的文件，任何不读真值的演练都走不到；它们在冻结前只能靠桩来执行。`womdr\provider.py:229–273` 的 `provider_setup` 在写下 preflight 状态之后、access 状态之前（`seed_main.py:168`），失败会让该种子按现有代码永久作废。
