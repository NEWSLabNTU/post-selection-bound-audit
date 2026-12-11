# 裁定记录：CL770 把关之后——正对照判读、B3 的位置与合成比对、B4、共卡确认

级别 1 - 写错的代价是放行稿按错误的 B4 读法删掉一项登记核对，或正对照判据不能起放行前提的作用；恢复途径是本记录不放行任何解锁，B4 由负责人另行裁定，判据进 GPT 一侧终审。
Action: none
写于 2026-11-30 11:53，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。输入：负责人 2026-11-30 11:47 的意见；CL770 把关记录 [C01]；冻结设计 [C02]；`cl169_store.py` [C03]；CL173 `convert.py` [C04] 与 `common.py` [C05]；B 部分合成核对脚本 [C06]。下游：补充 02（本目录）；正对照的设计修订；放行走查。可能的花费：无。

## 1 裁定的内容（逐句对应负责人原话）

1. CL770 把关接受。
2. 正对照只有 J 有已知方向；H、Hdel 在训练窗口上没有先验方向。修订里写明判读只看 J，H、Hdel 只作描述。正对照只用训练标签，在 dev 解锁前读出，J 方向正确作为放行前提。
3. B3 放进放行的条件：放行走查证明它在任何访问记账和 F3 之前，且失败不耗访问；做不到就现在在封存子进程里做，只出相等计数与最大差。
4. 现在补一项无标签检查：`metrics.py` 与 CL173 `convert.py` 在同一批合成动作表上逐值比对，覆盖 N_w ≤ 14、并列最大值与负收益。由补充 02 派发。
5. B4 删去的是第 253 行明列的项，负责人单独裁定；对账改为正面核实两臂没有任何策略输出与特征文件 [C07]。
6. A 阶段报告第 7 行的共卡许可属实（负责人确认）[C08]；把关记录第 4 节那条未核项关闭。

## 2 审查方补充（待确认）：B4 我反对删条，并更正我自己把关记录里的判断

在负责人对 B4 作单独裁定之前，下面的事实他需要知道。

- **CL169 store 跟模型有关。** 它只读两个真值字段，但按某个模型的台账逐动作存指标（Top-1 模式、Top-1 ADE、minADE、各模态 ADE、概率加权 ADE）[C03][C09]。所以每臂都会有自己的一份 store。负责人"与用哪个模型无关"的读法不成立（已核）。
- **"特征"只用来定行序。** convert 从 v1.0 特征表只取行序 [C04]，读的是 eval_windows、windows_index、index_oi 三个索引文件 [C10]。设计第 253 行第一句写的也是"特征行序" [C11]。两臂不需要、也不产生新特征表（已核）。
- **第 253 行要的是两臂自己的交叉核对 [C07]。** 它要求核实每臂的 CL169 store、特征与新标签切片的头和来源 SHA [C07]，并在 CL173 切片上按 1e−9 分别核 H、替换最大值和删除最大值。这三样合起来是这项核对的输入链：本臂打分输出加本臂 store，经 convert 按共享行序生成本臂标签切片，再与 `metrics.py` 的 H、Hdel 比对。删掉它们，就删掉了这项在两臂真实数据上的核对。B3 和补充 02 核的都是 `metrics.py` 在别的输入上的行为，替代不了它（推断，依据上面的代码事实）。
- **设计第 56 行不禁止标签切片 [C12]。** 该行禁止的是策略的应用与重拟合、新的 U/θ 类量和策略增量 [C12]。标签切片 D、Gdel、JS0、switch 是 oracle 收益表，和 H、Hdel 同类，不是策略输出。第 253 行还明列了"新标签切片"（推断，依据 [C07][C12]）。
- **我的错。** 把关记录第 3 节第 2 条决定"两臂不产生这些"，理由写的是这些东西为正式系统的策略线而设 [C01]。下判断前我没有打开 `cl169_store.py` 和 `convert.py`，还把"CL173 对新身份的映射"一并删掉了。那一条作废，由本节替代。
- **我的决定（先补救，不删条）：保留第 253 行 [C07]。**
  - 每臂在自己那一次全量打分解锁内，在同一进程里建本臂 store。store 的用途与打分同为 scoring，读的是同两个真值字段 [C09]。
  - convert 加一个新身份入口。`common.py` 第 10 行目前只收三个正式种子编号 [C05]；第 253 行第一句本就要求"可接收新身份的单臂切片入口" [C11]。
  - 用新入口生成本臂切片，按 1e−9 核对。另外正面核实没有任何策略输出、没有新特征表。
  - 只要放行走查证明 store 与切片都在该臂打分那一次解锁内完成，就不多耗访问。顺序上先把登记的打分结果写盘，store 或切片失败不影响已写结果。
- **主要风险与改变我主意的证据：** 如果放行走查发现 store 必须在打分解锁之外再开一次真值，就等于多一次访问。到那时再比较"删条"与"多一次访问"哪个代价小。
- **被否的做法：** 按原 B4 决定删条，只做无产物核对。这会丢掉一项登记的、在两臂真实数据上的核对，而补救是存在的。

## 3 审查方补充（待确认）：B3 的条件有一处要说清

第 253 行的 1e−9 核对针对的是两臂自己（见第 2 节）[C07]。B3 核的是三颗正式种子的 `metrics.py` 与已存 CL173 表，不在第 253 行里 [C07]，是我在 CL770 派发里加的项。负责人给的条件照写进放行走查。

另外，B3 读的是正式种子已存的打分输出和标签切片，作为历史源本身要记一条日志。所以"在任何访问记账之前"我照这样落实：B3 的日志条目排在最前，早于两臂任何一次 F3 或打分访问的记账；B3 失败就停在那里，两臂一次访问都没花。如果负责人的本意是 B3 不该有日志条目，这一点需要他裁定。

## 4 审查方补充（待确认）："J 方向正确"需要一个判据

- **提议：** 训练窗口上 J 的 D5 带（构造与 dev 相同），按"见过该块的那一臂误差更低"定方向，带的下端严格大于 0 才算正确，等于 0 不算。
- **理由：** 只看点估计的符号，在完全没有效应时也有约一半机会通过，起不到放行前提的作用。
- 这是阈值类的选择，随修订进 GPT 一侧终审，我不单独定。
- **适用范围：** 正对照通过只说明管线在训练分布上测得出见过与没见过的差别，不检验 dev 的读取路径（H5 和分区都不同）。dev 路径由走查补充 01b 的 A1 → A2 和 B7 覆盖。

## 5 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 负责人"store 与模型无关" | [C03][C09] | 不成立：store 按台账逐动作存，每臂一份 |
| "特征只服务于策略" | [C04][C10][C11] | convert 只用行序，两臂不产生新特征 |
| 第 253 行的核对对象 | [C07] | 每臂自己的 store、特征行序、新标签切片与 1e−9 核对 |
| 第 56 行禁止范围 | [C12] | 策略应用与重拟合、新 U/θ 类量、策略增量；不含标签切片 |
| D5 对 J、H、Hdel 都做 | [C13] | 成立，所以判读只看 J 需要写进修订 |
| J 的定义 | [C14] | 原生 ego Top-1 ADE |
| 现有合成核对只有一个窗口、参照手写 | [C06] | 成立：一个 N_w = 15 的窗加一个 N_w = 14 的结构零，参照是手写值 |
| `metrics.py` 的参照比对接口 | [C15] | 存在，按 CL173 顺序取参照 |
| convert 收合成 store | [C16] | 合成标记的切片只能由合成 store 生成，合成比对可行 |

```claims
C01 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | line | T5\cl169_seed3_posthoc_replication\cl169_store.py | 4 | contains "only center_gt_trajs / center_gt_trajs_mask; the per-action metrics are stored"
C04 | line | T5\cl173_label_converter\code\cl173\convert.py | 8 | contains "the v1.0 feature table (row order of D / Gdel, evaluation-window order of JS0 / switch)"
C05 | line | T5\cl173_label_converter\code\cl173\common.py | 10 | contains "SYSTEMS = (20261006, 20261007, 20261008)"
C06 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\check_local_b_contracts.py | 25 | contains "actions = [dict(a_type=0, J_top1_mm=12.0, D_mm=0.0)]"
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "核实该臂 checkpoint、lineage、cache、账本、打分、CL169 store、特征与新标签切片的头和来源 SHA"
C08 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_A_RESUME.md | c401665db14486cf5640468a901e9affc9d8282b21d10f2a904855393edee489
C09 | line | T5\cl169_seed3_posthoc_replication\cl169_store.py | 51 | contains "def collect(ES, ledger_dir, truth, L, SCORE_FRAMES, log=print):"
C10 | line | T5\cl173_label_converter\code\cl173\convert.py | 50 | contains "idx = np.load(os.path.join(feat_dir, 'index_oi.npy'), allow_pickle=False)"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "特征行序及可接收新身份的单臂切片入口"
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 56 | contains "禁止产生新 U、θ 类量或策略增量"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 126 | contains "对每个 Q ∈ {J,H,Hdel}"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 45 | contains "J = J(S0)，原生 ego Top-1 ADE（mm）"
C15 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 100 | contains "Reference J/H/Hdel per window from the previously registered CL173 ordering."
C16 | line | T5\cl173_label_converter\code\cl173\convert.py | 248 | contains "if kind == 'synthetic' and split != 'synthetic':"
```
