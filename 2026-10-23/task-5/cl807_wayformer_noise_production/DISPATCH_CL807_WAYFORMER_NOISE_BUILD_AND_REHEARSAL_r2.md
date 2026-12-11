# CL807（r2，取代未发出的 r1）：Wayformer 噪声对照与 B10 同步置换门的生产代码、无标签门与演练（按已登记的修订 04；止于长跑启动前）

Tier 2 - 写错的代价是三颗 Wayformer 的噪声对照前向（三颗两版合计约 1.5 亿次，按 20261006 正式账本 510–700 动作/秒估计 60–80 GPU 小时）建在错的输入或错的门上，或在读标签前封存了错的预测；恢复途径是本派发只到演练与启动前材料为止，长跑另行放行。不读任何标签。
Action: run [cl286_noise_controls_execution/stageB/code/cl286_forward.py]
写于 2026-11-30 19:49，审查会话“Wayformer装批修订审查”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md` 的 CL788 执行会话 [C02]。

## 0 背景与范围

计划 v1.0 要求为 Wayformer 绑定 CL286 噪声生产、门与分析的模型专用版本，只换列出的常数，计算不变，并作为模型替换披露 [C03]。CL784 只读走查确认这个版本还不存在 [C04]。修订 04 r5 已签字并推送 [C05][C06]：B10 固定置换改为同步置换门（第 2 节），噪声对照 N1、N1b、N2 以重排版 S 为主读数、登记版 R 为配对次要读数（第 3 节）。

本派发只做四件事，做完停下交材料：
1. 建 Wayformer 绑定版 CL286 生产代码（前向、门、GPU 阶段、构造轨迹、R 调查），加上修订 04 的 S 版本；
2. 建 B10 同步置换门与全账本名次检查；
3. 跑全部无标签 CPU 门，并在 20261006 末轮 checkpoint 上做小规模真实演练；
4. 交启动前材料（步骤走查、证据、验收计划、实测吞吐与代价）。

不做：三颗全量正幅前向、封存、任何标签或真值读取、分析脚本（`cl286_analysis.py` 属真值阶段，另行派发），以及第七闸的构造轨迹部分（见第 1 节第 6 项）。

## 1 必须保持的科学约束

1. **只换常数。** 以冻结的 CL286 第二阶段代码为底本 [C07]–[C12]，规格按 [C13][C14]。允许改的只有计划第 136 行列的模型专用项，加上第 6 项列的四处：31 个非目标槽（共 32 槽含目标）、每窗 N1 抽 31L 次、N1b 每窗 31L 次且每次 31 个方向、N2 每对象每窗一个向量、Wayformer 缓存与正式账本的身份与计数、Wayformer 适配器与模型身份、正式账本的装批（窗内 128 一组、实际尾批、不跨窗、不加陪同行）[C03][C15][C16]。随机流 PCG64/SeedSequence[20261117, 实验号, 幅度序号, 窗序号]、实验号 1/3/2、幅度、窗序号规则（全部评估 window_id 的 UTF-8 字节序）、平移规则（只改有效历史 xy、`obj_trajs_pos` xy、`obj_trajs_last_pos` xy，float64 计算后转回源 dtype）、零幅不加任何值、动作身份、并列与弃权规则、存储形式、各门的容差与失败分支，全部不变 [C17][C18]。交付时附一份与底本的逐文件差异，每一处标明对应计划第 136 行的哪一项。
2. **两版输入（修订 04 第 3 节）。** R 是上一条生成的登记输入。S 是 R 按修订 04 第 3 节第 1 项重排的结果：非目标槽按原生距离升序（用原生写入器同一距离函数、存储精度；锚帧无效的对象排在有效对象之后；等距与无效对象保持在 R 中的次序；空槽最后）；每槽字段一起移动；目标、地图、地图掩码、目标索引不变；不增删对象 [C05][C19]。N2 的每个动作先按登记规则构造 R 输入（删除压紧、替换写入末槽），再对该动作输入做 S；动作键保持原槽号 o 的对象与候选 i [C05]。两版共用每个随机向量、抽次顺序与向量分配。
3. **门（全部在任何正幅 GPU 前向之前通过）。** 照规格的 P、T、U、K、伪真值、R、V 门，计数换成 Wayformer 的无标签计数，并加修订 04 的三项 [C05]：
   - 零幅时 S 与 R 逐位相等；
   - T 对每个正幅 S 输入核对：等于用与生产代码独立的实现对 R 做稳定原生排序的结果，且 R 与登记的对象和动作身份一致；
   - K 的往返覆盖两版，含不满批与 32/992 前缀（计划第 264 行）[C20]。
4. **B10 同步置换门与名次检查（修订 04 第 2 节）。** 对象：锁定的测速名单 [C21] 上全部原生输入、未满槽原生输入和删除输入中至少两个占用非目标槽的；顺序用登记构造（反转加 PCG64 种子 20261111 的三次抽样）[C22]；位置参数在隔离副本上按同一顺序重排，0 号与 1 号索引及空槽索引不动 [C23]。判据、执行见证 (a)(b)(c)、恒等顺序记为无信息、无信息检查点即 hold，全部照修订 04 第 2 节第 1–3 项 [C05]。全账本名次检查覆盖正式账本的每个输入，输入由缓存重建后其 `input_sha256` 必须等于账本记录的值 [C24]。
5. **不读标签。** 不打开任何 truth、label、sealed、held-out、confirmation、access-log 路径；不读未来字段。为取输入打开开发集 H5 时按“构建，不是读取”记日志。不改任何冻结文件、已交付文件和正式账本。
6. **只换常数不够的四处（审查方读冻结代码与规格后列出）。** 重排版 S 会挪动对象所在的槽位，底本里凡是“按槽位比较”的地方都要改成“按对象身份比较”，不能照搬：
   - **T 闸的“其余位置不变”。** 规格要求未平移对象、填充、无效帧等与同一未扰动动作的“相应位置”逐字节相同 [C27]。这一比较只对 R 成立。S 的核对分两步：先按底本核 R；再核 S 是 R 的一个置换，置换本身由独立实现从 R 的锚帧距离算出，S 每个位置上的对象按身份与 R 中同一对象逐字节相同。
   - **独立参照。** 底本参照按“槽位顺序的对象 ID 列表”从对象表取行，槽数写死为 15 [C28]。Wayformer 版把槽数换成 32，并为 S 另算一份排序后的 ID 列表（自己算距离、自己排序，不调用生产代码），再用同一取行函数建 S 的参照行。
   - **N2 的 S 账本。** 动作键保持登记的（类型、原槽号 o、候选 i），窗口级的 slot_ids 与候选列表不变；每个动作另记 S 输入的对象顺序与输入摘要，使 S 输入可由缓存独立重建。V 闸只在零幅做，零幅时 S 与 R 相同，按底本逐键逐位比较 [C29]。
   - **第七闸。** 伪真值部分（以正式账本 S0 的 Top-1 作伪真值，J0 为 0、全部动作收益 ≤0）在本派发内做，用 Wayformer 账本包的打分代码。构造轨迹部分绑定 CL152 描述与 CL168 迁移程序 [C30]，它们的 Wayformer 版按计划第 136 行 (ii) 另建、目前不存在 [C04]。这部分留给真值阶段派发，在噪声代码冻结记录签署前、任何真值读取前必须通过；本派发不建、不跑。
7. **不扰动正在运行的作业。** 142 上的训练与证书账本继续：中位步时升幅不得超过 10%；演练只占用不与证书同卡同时的 GPU 时段，由你按当前状态安排并记录。

## 2 演练

在 20261006 末轮 checkpoint 上，用补充 05 的四个演练窗 [C25]，按真实顺序（与将来全量同一入口、同一父子进程结构）跑：R 门与 V 门（零幅）；N1、N1b 每种各取一个正幅、N2 取 0.1 m，两版都前向并写盘；对写出的文件做封存步骤的一次演练（只演练，不作正式封存）；B10 同步置换门在这四窗上的完整流程。报告两版各自的实测吞吐（动作/秒）和磁盘用量，据此估计三颗全量的 GPU 小时与磁盘需求（标为估计）。

## 3 交付（验收计划由你写）

- `REPORT_CL807_<日期>.md`：每条性质的结果；与底本的差异表；演练结果；全量代价估计；与证书账本、第三颗训练的排期建议。
- 验收计划：每条性质一行（检查脚本路径与 SHA-256、期望值及来源、一个必须通过的例子、一个只改一个字段就必须失败的反例），首次运行前记下摘要。
- 启动前材料：步骤走查（每一步的输入、来源、代码、是否冻结，按真实父子进程顺序）、证据清单、正式启动入口的命令与绑定。
- 全部过提交检查。

## 4 自修与停下

- 环境、路径、传输、提交检查拒收自己的文件等工程问题，按 GATE_AND_RELEASE_02 的常设授权自修并事后记录 [C26]。
- 停下来问：任何门在真实输入上不通过；需要改动第 1 节第 1 项与第 6 项以外的计算；修订 04 的某条在代码里无法照字面实现；冻结底本与规格互相矛盾；吞吐或磁盘估计显示全量无法在不触碰 10% 护栏的前提下排进。不得修改检查让它通过。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "record this binding as a disclosed model substitution that changes no computation other than the listed constants"
C04 | line | T5\cl471_wayformer_training\REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 79 | contains "没有找到 31 槽生产、门和分析三者同时带 Wayformer 绑定的版本"
C05 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C06 | sha | T5\cl806_push_amendment04\REPORT_CL806_PUSH.md | 87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8
C07 | exec | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C08 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535
C09 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e
C10 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6
C11 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_rinv.py | bf75c99affa9febe2b9f10022b2f86daa3295523cd20532fecc9bc48b26b78a7
C12 | sha | T5\cl286_noise_controls_execution\stageB\code\tests\cl286_reference.py | cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69
C13 | sha | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C14 | sha | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b
C15 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C16 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 11 | contains "PACKINGS = {'formal': 128, 'certificate': 1}"
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "PCG64/SeedSequence [20261117,实验号,幅度序号,窗序号]"
C18 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C19 | line | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 627 | contains "np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)"
C20 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 264 | contains "N1b 取头 992 次"
C21 | sha | T5\cl788_wayformer_ledger_stage_b\records\s05_full_01\INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C22 | line | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 94 | contains "return [occ[::-1], *[list(map(int, rng.permutation(occ))) for _ in range(3)]]"
C23 | line | T5\cl788_wayformer_ledger_stage_b\code\diagnostic_i2_r5.py | 20 | contains "Keep both representations of ego fixed"
C24 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 59 | contains "input_digests.extend(input_sha(window, arrays, ids, map_digest)"
C25 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPPLEMENT_05_20261130.md | ea4136c58a459ed9105b26bcd645ffdb9f8e4c57e2420cfb102106f3ef4482f5
C27 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 68 | contains "其余列、无效帧、ego、未平移对象、填充、地图、有效位与索引须与同一未扰动动作的相应位置逐字节相同"
C28 | line | T5\cl286_noise_controls_execution\stageB\code\tests\cl286_reference.py | 18 | contains "N_SLOTS = 15"
C29 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 78 | contains "按 (window_id,a_type,o_slot,i_index) 对照正式分块"
C30 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 4 | contains "cl168_cross.py (ed64ad2a...),"
C26 | sha | T5\cl788_wayformer_ledger_stage_b\GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
```
