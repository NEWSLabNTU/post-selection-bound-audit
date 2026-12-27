# CL1211｜CL1207B 离线门禁及 CL1207 签字单 r4 [C01][C02][C14]
Tier 3 - A failed real handoff may invalidate the restart. Hold deployment and the pause until signed evidence and engineering controls are complete.
Action: none

科研（9） · 2026-12-14 21:33 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**退修。只接收离线合成证据。CL1207 仍未生效。** 本页为 C14 的拟签修订，C13 的原 11 项逐项记录及保全条款作为附件。保留旧版和有条件答复，不把此前的答复转作 r4 签名。未动服务器、正式订单、登记、训练或数据 [C01][C02][C13][C14][N01]。

## 一、把关结论

已核。交付 r3 与负责人指定摘要一致，相邻文档回执 PASS。独立重算其全部 33 项文件摘要相符。三份实际复跑源码与修订控制器、窗口脚本和核验程序相符。首次失败保留，第二次的离线输出 exit=0。本文只审原件、源码和已有结果，不重跑。文档通过不授予工程放行 [C01][C02][C03][C04][C05][C06][C07][C28][C29][C30][N01]。

已核。两条路径的合成记录显示先前向再初启，以及第 2 轮停、第 3 轮续。核验用断言模拟交权，未调用真实双锁。checkpoint 函数只核模拟两份回执非空且相同，真实副本和原件的逐张量读回、父链绑定尚未接上。两处订单批准摘要仍为空。不能直接上线 [C02][C04][C06][C07][C08][C16][C25][N01]。

### 状态逐项核对

| 状态 | 已核到的覆盖 | 仍缺的真实证据 |
|---|---|---|
| 模型权重和缓冲 | 原入口含 state_dict，CPU 停续比过，离线只比 weights 摘要 | 07 真卡恢复后逐项比名称、形状、类型与内容，含缓冲 [C05][C06][C13][C16][C25][C31] |
| 优化器 | 原件含 optimizer_states，CPU 比 AdamW，离线比 optimizer | 逐参数状态、步计数、参数组映射及内容同父件 [C05][C13][C16][C25][C31] |
| 学习率进度 | lr_schedulers、每组 lr_hex、scheduler_last_epoch 和步号，原入口另校进度 | 查真实调度器全状态、轮步和首段日志。合成 last_epoch 是标量，真实元数据是列表，须按实物对齐 [C05][C06][C15][C17][C24][C26] |
| AMP 缩放器 | 07 为 32-true，要求两侧均无活动 scaler。合成另测启用分支，241 补测 128 到 256 | 现场证实无活动缩放器，不为检查改精度。若意外启用即停 [C05][C06][C13][C19][C32] |
| Python、NumPy、Torch CPU | 三项分别保存恢复，CPU 各有漏恢复反例，241 抽样补测 | 恢复后首次使用前按项比较，不能拿模拟摘要充数 [C05][C13][C15][C24][C31][C32] |
| CUDA | get_rng_state_all 与 set_rng_state_all，离线查设备数和各项摘要，缺项反例拒绝 | 绑定实卡、可见顺序、数量和各设备字节。不得传空可见集合使空数组相等 [C05][C06][C07][C15][C19][C24][C32][N01] |
| 加载器、采样轮次与顺序 | 建迭代器前恢复生成器。07 不打乱。合成顺序 128 项，逆序被拒 | 按冻结样本顺序独立导出期望，核下一实际训练轮、首批、尾批及全轮实际序列。区分从零计的内部轮号及从一计的训练轮号 [C05][C06][C13][C17][C18][C19][C24][C26][C27] |

**已核结论。** 要求的类别在离线比较接口均有对应项。真实自动核验链未齐。verify.py 用同一份模拟字典复制出恢复侧，采样期望与正例使用同一序列。boundary.py 的 report 不调用 compare_state，控制器到 resume_once 为止。加载器要在建迭代器前核，其他随机源在恢复后首次使用前核，不能事后把自然消耗当成错位 [C04][C05][C06][C15][C24][N01]。

### 退补与判据

已核。当前窗口取末五与首五条微批，累积为 4，不能称作各五次优化器更新。check 校轮、批、步、有限值和续段学习率，输出十个损失和单一边界差，固定 HOLD_OWNER_REVIEW，独立调用返回 2。没有自动跳变判断或同步阻止训练前进的实现 [C05][C06][C07][C09][C17][C19][C26]。

拟处置。已发 CL1211 给 CL829，仅补自动脚本、拟议判据及摘要，先存 SHA-256，不运行。两侧不同样本及尾批会自然波动。判据必须说明边界突变、窗口整体偏移、零尺度和异常处理。负责人另定数值规则和适用脚本，不能看续跑损失后调门槛。未签规则不得把任何窗口记为通过 [C01][C22][C23][N01]。

### CL829 已回的自动比对补件，静态核验，提请负责人定判据

已核。回传的 loss_guard.py 和 PROPOSAL_CL1211.txt 摘要逐件匹配，只读源码及对照既有配置和成员交付，未运行、导入、编译或测试。07 的次序清单 705832 项，每批 64，不丢尾批，累积 4。由此每轮 11029 个微批、2758 次更新、末批 40 项。若父末步为 G，旧末五条应为 G−2、G−2、G−2、G−1、G，续首五条为 G、G、G、G+1、G+1。与补件公式一致。核了回调字段、目录结构和调度器记录形式，未核真实值 [C15][C17][C19][C24][C26][C33][C34][C35][C36][N01]。

**候选规则，未批准。** 令 A 为停前最后五个微批的损失，B 为续跑最初五个微批的损失，S 为 A 的绝对值中位数。S ≤ 1e−8 停报。其余情况要求下列两项同时通过，等号通过，正负同判 [C33][C34][N01]。

- 边界突变　|B 首项 − A 末项| ≤ 1.0 × S [C33][C34]。
- 整体偏移　|median(B) − median(A)| ≤ 0.5 × S [C33][C34]。

推断。可作粗筛，不能保证每条都无异常。举例，停前五条及续后第一条均为 1，续后第二条为 10，其余仍为 1，两项差均为零。此为手算反例，没有执行脚本。末批与首批样本数不同，未校准误报率。建议负责人在上述两项外，明确是否要求后五条每一条与停前中位数的绝对差均不超过 1.0 × S。该附加项可拦此例，也会增加不同批次自然波动的误报。若选择增加，现有脚本须改版并重交摘要。两种方案均未批准 [C01][C33][C34][C35][N01]。

已核。两处信任摘要均为空，脚本现状拒绝执行判定。动态子运行身份须在首批前由受信入口绑定。脚本自身没有联入回调或掌控训练。必须核对签名与父件、副本和归卡原始凭据，紧接第五条刷新后在回调返回前阻塞。只接收本次独占新建且身份与摘要匹配的 PASS、退出码 0。缺项、超时、异常、旧件、失配、跳变或不能判断均停报。禁止看守重试。门禁和论文不得把通过损失粗筛解作逐位等价 [C01][C17][C26][C33][C34][N01]。

## 二、CL1207 r4 一次性排程暂停签字正文，待补件，不得执行

限 142 GPU1、MTR nuPlan 20261007，a0001 至 a0002。仅为主线 Wayformer nuPlan 留出前向让卡。决定先于 07 任何验证或测试结果，与表现无关，须保留可核时序。论文、台账均按登记外偏离披露「一次事先安排的排程暂停」。不得填写基础设施中断，原登记不动。若前向先就绪，互斥放行后先做前向再初启 07，例外记未用作废。若已自然结束，不派生恢复 [C01][C02][C13][C14][C19][N01]。

**真实互锁、实际续跑、GPU 等价性三项均未实测。续跑未经真卡逐位验证。** 登记要求严格确定性设置，两个原生注意力算子不在严格报错覆盖内，未承诺整训逐位一致。以下各项在实际交接时取证，最晚续跑首个 epoch 内完成。任何失败、缺证、未能判断或超期均阻断后续进程，保留现场并报告负责人。不等待下一轮才处置已知失败 [C01][C02][C13][C14][N01]。

1. **真实互锁。** 先取得签署、工程放行、7b、受保护构建、独立键及掩码通过和前向放行。服务器端独占旧链和看守两锁，核旧所有者交权、卡和进程身份、单次请求、受控退出、下一完整轮末发布、父链与原件和副本摘要、回读回执，前向成功交还后才准恢复。续跑首轮复核整段互斥时序，无重复初启、重叠占卡或重复恢复。任一前置不符当场停，不带故障交卡 [C01][C02][C04][C11][C13][C14][N01]。
2. **真实续跑。** 从同一检查点下一轮第 0 批开始，按上表在各自首次使用前核恢复状态。首五条后同步等自动判据，不放第六条直至通过。首轮结束前逐批核顺序和暴露，轮末核全序列及更新步数，下一轮开始前锁定证据。保留停前末五与续后首五原行、轮批步号、学习率、样本数、摘要、脚本与判定回执。不得按损失选点 [C01][C05][C13][C17][C22][C26][N01]。
3. **真卡等价性。** 先核 GPU 上恢复的权重、优化器、调度、精度及逐设备随机状态确与已核父件匹配。要判断与连续训练相同，还需同机同配置、同起始状态和相同样本序列的独立连续参照，首轮内比较对应步与轮末状态。现无此参照。禁止以同一恢复副本自比、CPU 合成结果或损失平稳替代。参照及比法须在实施前落实，未落实不放行，有差异或无法核验即停。此单不授权增跑、复制训练或额外数据访问 [C01][C02][C13][C14][C31][C32][N01]。

本单同页附记只追加。逐件留存决定与时间、请求与接纳、停续时刻、轮步、原件与副本核验、前向起止与交还、三项实测和处置、原始损失窗口与判定。未发生写未发生，不预填合格。例外未使用，工程权限未发 [C01][C13][C14][N01]。

**08 独立条款。** 按负责人裁定 infoROM 长期警告不单独阻塞。仍须同时具备统筹放行件及相邻 PASS、负责人亲口确认卡已归还、现场 MIG 完整编号与原绑定逐字一致。GPU0 归还未确认。不能凭空闲或本单启动 08 [C01][C02][C10][C20][C21][N01]。

损失规则选择及签署 ______　最终脚本与批准件摘要 ______　独立参照及比法 ______　工程复核凭据 ______ [N01]

负责人拟签句　我同意依本单及所附确切摘要，仅在全部条件达成时允许上述一次登记外排程暂停 [C01][C13][C14][N01]。任何一项未通过立即停报，不以此授权新的读取或改变登记 [N01]。

负责人 ______　台北时间 ______　签署摘要 ______　现状 待补件、未生效 [N01]

```claims
C01 | sha | T5\cl1211_mtr07_offline_gate\OWNER_CL1211_SCOPE.txt | d7d6039285bb5094bc493ead2516ac9e750d3cf344effc8aa2a2d503c4c3c7ad
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\DELIVERY_CL1207B_OFFLINE_R3.md | 5d50a55d7e5214ca1c934cde10af78927e2744a7f521dcb05b0c20e988c04785
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\CLAIMS_DELIVERY_CL1207B_OFFLINE_R3.txt | c27c7fc58b8ef8eacddfb4ee6510a378221ec3ab3f49eb7b6579f2ceda5cd3e3
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\handoff_r2.py | 01bb234c9c8d634253606a3e148b6d73b976634e119497bf51461692d52f96fb
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\boundary.py | 1e6f47e581a77460d8ea134ff4e8bf92e01029de0e25472cc2d50790abca6456
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verify.py | f2cd30ec88e6772c8a8b68655fac7726a64aac8b140f1bb68344fe1cc58d1620
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verification_02.txt | 8839c637ba774b402595ff1969a1af4572a0f0bdbe71a226671c3f793aca13ad
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\exception.diff | eec839ae34421898d501fc469a6d12f67419c06f11c792d917ceb82e17d52654
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\synthetic\window.json | f6667edaaf9ce1de5ad57b6069111ec9bb1d8edd4b97a60ea2716e7fd797f39c
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\history.txt | 5eb0e7cc038ad0c6b6358aacec0b44694e785d95396f6e3ce77965f59105177a
C11 | sha | T5\cl1207_mtr07_resume_equivalence_142\DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.md | dcb9725c01c6a30d5217020d7127791922b7368189b5de99a9f51e7fa462c77e
C12 | sha | T5\cl1207_mtr07_resume_equivalence_142\CLAIMS_DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.txt | 0acb57219a97f593fffbd1fc39bc61b98ca9b3f53f7f421d517d5f698cc21ad2
C13 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C14 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C20 | sha | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace\GATE_CL1129_MTR08_DELIVERY_04_AND_WF_WOMD_PACE.md | d517902963c47ef04169151e16e908fbbd09749eecf3b2466ce4298f358c5b96
C21 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2878_10.2.15.142\stdout.txt | 2c1e47b215864674f2e34ea0c91f8f98ba2c805b0972dcce3e4fe1a056fe5405
C22 | sha | T5\cl1211_mtr07_offline_gate\DISPATCH_CL1211_CL829_AUTOMATIC_LOSS_GUARD_r2.md | 3e028085598c42b4f1eea063fd8ca16320389cd9f56789caf979b5b6c10cd94c
C23 | sha | T5\cl1211_mtr07_offline_gate\CLAIMS_DISPATCH_CL1211_CL829_AUTOMATIC_LOSS_GUARD_r2.txt | d410eb56c835550d9a09f4e73c6bc683a55ee79e65d7c57162469325db43197a
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\handoff.py | 01bb234c9c8d634253606a3e148b6d73b976634e119497bf51461692d52f96fb
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\boundary.py | 1e6f47e581a77460d8ea134ff4e8bf92e01029de0e25472cc2d50790abca6456
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\verify.py | f2cd30ec88e6772c8a8b68655fac7726a64aac8b140f1bb68344fe1cc58d1620
C31 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2869_10.2.15.142\stdout.txt | 9b4e0509a06dcde863325f599aeb2a387333e799bcb1d0c89bacfe0b3e134561
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8967_10.4.42.241\stdout.txt | 3c064c4b413db731743a0a09801897fa3cb8c73f2510d95643c73b23b4d2d36f
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\loss_guard.py | b149be42b0e2c6ff78fddc9fc11e77637f420ec7941136208a8718c87d4a73bc
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\PROPOSAL_CL1211.txt | dd244b8d1d002b8d201b21b16b1d4cf8fde9ddc722add866cd8f5e610f63b98b
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
