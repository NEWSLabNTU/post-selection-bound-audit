# 给负责人的建议：MTR nuPlan 留出输入用哪批场景、在哪台机器、什么时候建

Tier 3 - 若这里判错，MTR nuPlan 留出读数的总体或盲性受损，这一格读过真值后补不回；恢复途径：本件只给建议，构建要等 MTR 自己的留出放行 [N01]。
Action: none
写于 2026-12-25 14:10，主线总表（二）（Claude 对话）。收件：负责人；负责人答复后可转统筹与 MTR nuPlan 会话 [N01]。负责人对这一问的要求见原话件 [C19]。

## 一　结论

- 建议同意统筹提的来源 [C23]，并附五个条件；这句同意是点名来源，不是开工许可 [N02]。
- 最要紧的是时间次序。留出登记写明：留出放行（7b）之前不打开、不列、不构建任何留出输入 [C01]；各策略在开发集上终拟合并冻结之后才可读留出输入 [C02]。MTR 复现登记原样承接了这两条 [C03][C04]。
- MTR nuPlan 的开发集评分截至 12 月 22 日该会话自己的范围稿还没有执行，08 也还没有正式末轮 [C05][C24]；今天的状态我没有比台账更新的原件（未核）[N03]。所以现在能做的是写程序并在开发集上演练，不是建留出输入 [N03]。

## 二　判断依据（已核原文）

1. **总体要相同。** 三个 nuPlan 系统的留出读数要落在同一批录制、同一批窗上才能并排。留出登记规定的是按封存切分清单整份重建哈希选中的 243 段录制，失败的录制不拿别的替补 [C21]。MTR 从 AutoBot 留出线已转好的那批场景建，再与 AutoBot 留出文件逐键比对，是保证同一总体的直接办法 [N04]。Wayformer 在 12 月 19 日是同一做法，负责人当时同意 [C06][C25]。
2. **输入定义要与开发集相同。** 槽里放哪些对象，取决于输入在哪台机器构建 [C07]，因为并列的排序随处理器而变 [C08]。MTR 是 31 个周边槽的模型，开发集 2915 窗、40 车日、可替换 1915 窗 [C17]。它的校准表、N6、S 都在开发集输入上拟合；留出输入若换了程序或机器，冻结的策略面对的就不是同一种输入，读数里会混进构建差异，这部分差异与“换到新的车日”分不开 [N04]。登记的要求是优先用开发集的构建机 [C13]，同一份数据在一台机器上构建 [C14]。
3. **那批场景里带着未来帧。** 构建进程必然要打开含留出真值的文件。MTR 开发集的做法是未来帧在内存里截到历史、不写盘 [C09]；登记要求动作进程不能读写入器物化的未来轨迹 [C10]。这一条靠构建程序的写法保证，要在走查里逐行给出 [N04]。
4. **次序有先例。** Wayformer 那次是封存早于构建 [C11]；12 月 19 日那句同意在批准件里写明不是开工许可 [C12]。

## 三　五个条件

1. **来源。** 点名这一批场景，以清单摘要为准，与 Wayformer 12 月 22 日构建所绑的是同一份；不重新转换，不替补失败的录制 [C21][N05]。
2. **程序与主机。** 与 MTR 开发集全量输入同一份生成程序（按摘要）、同一台机器 [C13][C14]。正式构建前，先用这份程序在这台机器重建一小份事先定好的开发集子集，与已存的开发集输入逐字节相同才继续，不同就停 [N05]。记录主机、处理器、操作系统和库版本 [C26]。
3. **时间。** 等 MTR 自己的留出放行；放行排在三颗开发集正式评分齐、Δ_MTR 锁定、三个策略在全部 40 个开发集车日上终拟合并冻结之后 [C02][C03]。放行之前不进入、不列、不数那批场景的目录，也不打开 AutoBot、Wayformer 的留出文件 [C01]。
4. **标签卫生。** 构建进程把未来帧在内存里截掉，落盘的是决策时输入、键和资格标志 [C09][C10]；在留出访问日志记一条“构建，不是读取” [N05]；比对程序向外只出个数 [N05]。
5. **身份比对。** 建后与 AutoBot 留出文件按键做两个方向的比对，Wayformer 的留出输入若已建成也一并比；多一个键、少一个键或资格掩码不同，都在前向之前停下报负责人，不自行取交集 [C16][N05]。

## 四　现在可以做的（不碰留出输入）

- 写留出构建程序、键比对程序和回执，在开发集上跑通；统筹 12 月 12 日的补充件已放行这一范围，并写明对留出录制的正式运行等 7b [C15][C22]。
- 把登记要求在放行前绑定的四项（录制到锚点的枚举器、时间网格与场景配置、键的序列化、独立覆盖比较器）的版本和摘要备齐 [C20]。

## 五　另一种做法，和我不选它的理由

- **现在就建。** 好处是省下放行后的构建时间。这一步要多久我没有查到；这条链上长的是 08 的开发集账本和留出前向（推断），构建不像是瓶颈 [N06]。
- **代价。** 三个系统里会有一个的留出输入先于策略冻结被打开，公开仓库的时间戳会显示出来；“留出集不用于拟合、调参或选策略”这句 [C18] 对 MTR 就要加限定 [N06]。
- **会让我改主意的事。** 走查的实测显示构建要按天计，并且终拟合入口在构建前已按摘要绑定、构建进程与拟合进程隔离；到那时请负责人明确取舍 [N06]。

## 六　请 MTR nuPlan 会话在走查里多答三问（接候选稿第五节的六问）

7. 开发集全量输入是哪份程序（摘要）、在哪台机器建的，建成的输入现在放在哪里 [N07]。
8. 那批留出场景的清单摘要取自哪份回执，Wayformer 12 月 22 日的构建绑的是不是同一份 [N07]。
9. 留出窗的资格掩码（开发集资格函数加 30 帧全有效 [C16]）由哪个进程算、在哪一步算；接标签时真值从哪份文件来 [N07]。

## 七　未查到

- MTR 开发集全量输入实际的构建主机和程序摘要。台账没有记；我在 MTR 执行目录的 md 文件里搜过“全量输入”“run_raw_window”“dev_inputs”三个词，没有命中 [N08]。
- 那批场景现在是否仍在 241、清单摘要是多少；Wayformer 那次构建的逐键比对结果 [N08]。
- 留出构建的用时 [N08]。

## 八　负责人若同意，可以回统筹的一句（审查方拟的措辞）

- 同意 MTR nuPlan 留出输入用 241 上 AutoBot 留出线那批转换后场景来建，条件照主线总表（二）建议件第三节五条；这是点名来源，构建等 MTR 自己的留出放行 [N09]。

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 批准前不打开、不列、不构建任何留出输入"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 66 | contains "之后才可读留出输入"
C03 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 122 | contains "fit each on MTR's development data, freeze before held-out inputs"
C04 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Separate 7b release, bound input construction"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\SCOPE_MTR06_PC.md | 6 | contains "当前不能执行"
C06 | line | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt | 6 | contains "同意，请给我最终的批准件吧"
C07 | line | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | 47 | contains "所以输入在哪台机器构建，直接决定哪些对象在槽里、哪些是候选"
C08 | line | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | 46 | contains "并列怎样排随处理器而变"
C09 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | 17 | contains "只在内存里截到历史，不写盘"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "不能读取写入器物化的未来轨迹"
C11 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_INPUT_20261225.txt | 4 | contains "封存早于构建"
C12 | line | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | 59 | contains "这不是开工许可"
C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "优先 dev 构建机"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "同一份数据只在一台机器上构建，不跨机器拼接"
C15 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | 30 | contains "对留出录制的正式运行仍等 7b"
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "前向前逐键、逐掩码对账"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\holdout_supp_pc01\FIRST_READ_MTR_NUPLAN_TWO_ITEMS_PC.md | 9 | contains "开发匹配设计 2915 窗、40 车日，其中可替换 1915 窗"
C18 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "留出集不用于拟合、调参或选策略"
C19 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 15 | contains "务必要仔细思考"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "7b 前须绑定录制到锚点的枚举器"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "不拿来替补失败录制"
C22 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | 11 | contains "源取 241 上的场景库"
C23 | line | T5\cl_mainline_owner_20261225\OWNER_MTR_NUPLAN_HELDOUT_DECISIONS_20261225.txt | 13 | contains "也用 241 上 AutoBot 留出线那批转换后场景来建"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\SCOPE_MTR06_PC.md | 25 | contains "08 尚不能提供正式末轮"
C25 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\LEDGER_SNAPSHOT_MTR_NUPLAN_HELDOUT_INPUT_20261225.txt | 2 | contains "用 AutoBot 留出线已在 241 的那批转换后场景"
C26 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "记录主机、CPU、操作系统及库版本"
N01 | nocode | 本件的定级、收件与用途
N02 | nocode | 主线总表（二）的建议，负责人答复前不是裁定
N03 | nocode | 对 MTR nuPlan 当前进度的说明与由此得出的可做范围；今天的状态未核
N04 | nocode | 主线总表（二）依据所引原文作的科学判断
N05 | nocode | 主线总表（二）提出的条件，待负责人定
N06 | nocode | 备选做法的利弊与改变判断的条件，含一处推断
N07 | nocode | 请 MTR nuPlan 会话在走查里回答的问题
N08 | nocode | 未查到的事项与找过的位置
N09 | nocode | 审查方拟的措辞，供负责人采用或改写
```
