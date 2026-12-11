# Wayformer nuPlan｜12/29 前服务器待办清单（2026-12-11）
Tier 1 - 这是只读排程盘点，日期估计偏差只影响排程，不代替任何运行授权。
Action: none

**范围：Wayformer × nuPlan。** 142 上另外排队的 Wayformer WOMD 和 MTR nuPlan 不算本线训练；MTR WOMD 08、AutoBot WOMD 多对象前向只列为 241 GPU1 的外部前序。本次只查已有计划、验收与元数据回执，未登录服务器跑任务、占卡或读真值。时间均为台北，日期均为 2026 年。 [C01][C03][C04]

## 三颗训练状态
同一份 142 的守护进程终态快照中，三个登记 run 均 finished、exit 0、150/150 轮；表列守护进程实际结束时刻，不混用 checkpoint mtime，也不再报预计结束。 [C05][C06]

| 种子 | 训练实际机器／卡位 | 训练状态 | 实际结束／预计结束 |
|---|---|---|---|
| 20261006 | 142 GPU1（A100） | 已完成 150/150 | 11/28 07:47:30，实测守护终态，无剩余训练 [C05] |
| 20261007 | 142 GPU0 的 MIG（mig0） | 已完成 150/150 | 11/28 09:37:49，实测守护终态，无剩余训练 [C05] |
| 20261008 | 142 GPU1（A100） | 已完成 150/150 | 12/02 06:51:04，实测守护终态，无剩余训练 [C05][C06] |

三颗开发集账本、F3、打分与 Δ_WF 锁定已有记录；CL807 三颗各 20/20 份额、退出 0 并有清单，是**噪声前向生产**完成，不是噪声读数、训练或留出完成。不要重做这些已核环节。CL1010 候选已冻结且未放行，G4 三颗各 2,915 窗、不可评分零窗。 [C07][C08][C09][C10][C11]

## 剩余任务
“读真值”分开发集原真值、已有 dev 打分／派生训练表、唯一留出标签三个层次。表内未定设备不等于随意挑卡；用时是计算／占位预算，不含签字和排队，除非单列 [C01][C02]。

| 做什么 | 机器／卡 | 前置条件 | 预计用时及依据 | 真值／负责人签字 |
|---|---|---|---|---|
| 1. 用 r3 转换三颗已登记 dev 打分，生成三片并组装；验收输出身份 | 241 CPU，不用 GPU；账本、缓存、特征和打分已在 241 | 统筹出 WALK/EVIDENCE，负责人批准确切转换版本；三颗预留须事先登记，三颗账本和回执先全部核完 | **估不了**：只有小样 CPU 端到端演练，缺实际三表转换、哈希与 I/O 计时 | 不重开原 dev 真值；会打开已登记的三份真实 dev 打分。须独立放行并登记 [C03][C04][C10] |
| 2. 第一轮策略：own P5/P6 五折 OOF、V-add 与 V-loso，交验收回执 | 241 GPU1，已同意顺序、未占卡 | #1 成功并绑定装配表与解锁；MTR WOMD 08 完训、AutoBot WOMD 多对象前向完毕并释放卡；统筹 WALK/EVIDENCE、负责人明确放行 | **估计 18–38 卡时**：同卡 AutoBot CL231 三模式实测合计 18:51:48，14 槽异模型参考，不是 Wayformer 实测 | 读 dev 派生拟合表，不重开原 dev 真值；须拟合独立放行并登记 [C02][C03][C04][C10] |
| 3. D2 日级依赖检查与审定 | CPU，主机未绑定；可用 241 同机仅是候选 | #2 OOF 回执，绑定 Wayformer 三颗、日级键与登记排除，并完成负例；工程准备可并行 | **估计 0.5–3 小时**含验收审定，AutoBot CL966 同类 CPU 执行实测 23 秒；不是 Wayformer 速度，也不含等签 | 用已产出的 dev OOF，不计划重新打开原真值；审定须进入 7b。若需新开 dev 派生受控件，须先按该用途登记 [C01][C02] |
| 4. 暴露历史普查、四旗标和两类命中键；同时补 7b 用的无标签适配、独立枚举与容量预算 | CPU，无指定主机或 GPU | 用已准许的历史及计数输入；确认范围、换机时的 dev 子集比对与端到端替身凭据；不等重训、M_X/M_Y、placebo 或 T3 | **估不了**：缺 Wayformer 本轮实际材料缺项、普查用时与 CPU 交付计划 | 不读真值；保留范围和覆盖裁定，负责人最终纳入 7b 的确切摘要 [C01][C02] |
| 5. 盲终拟合替身两次；逐字节一致后再做三颗全 dev 盲终拟合、独立 N6/S、P_diff 封存 | 合成与真实发布槽的主机／卡均未绑定，不自动继承 241 GPU1 | #2 及下游适用审定完成；合成两次通过、Wayformer 专用表和入口绑定、封存发布位置定案；实跑前独立放行 | **估计 11–21 小时**全阶段，不含排队；AutoBot CL984 每颗发布槽约 3 小时、三颗约 9 卡时作代理；Wayformer 替身时长、实际 GPU 占用均未测 | 替身不读真值；正式盲拟合用获批 dev 标签输入，访问须登记且负责人签；不读留出、不打开私封输出 [C01][C02] |
| 6. Wayformer 自己的 7b 逐项核 1–12 并由负责人签第 13 项 | 文档／CPU，无占卡；受保护构建机和前向卡须在此确定 | #3、#4、#5 及冻结计划、末轮权重、无标签预算与脚本等摘要齐备；不借用 AutoBot 放行 | **估计 12–36 小时**备料后审查窗口，无实测速率或签字承诺 | 不读、不列 confirmation；**须负责人签确切摘要集合** [C01][C02] |
| 7. 在一台机器重建 243 段录制的受保护输入，独立双向键比对及全 30 位掩码核验 | CPU，单一主机待 7b 定；243 是录制段数，不是指定服务器 | #6 已签，绑定单机、输入、写入器、独立枚举器与比较器；先核容量 | **估计 2–5 小时**：AutoBot CL999D CPU 1:32:49 作规模代理，Wayformer 实数未取得 | 不接真值标签；但密封输入只能在签过的 7b 范围内构建，验收后再前向 [C01][C02] |
| 8. 三颗完整六模态留出账本前向与核验 | GPU，机器、卡、装批待 7b 和执行绑定 | #7 同机键／30 位掩码回执通过；实际输入量、空间、版本和资源许可齐备 | **估计 8–14 卡时**：Wayformer 同模型 dev 419.18 动作/秒，按 4,817 窗外线规模作纯情景、三颗串行约 8.4 小时原算，非本线真实窗数或吞吐 | 无标签前向；须在负责人 7b 放行与所绑定阶段内执行，不另推断放行 [C01][C02] |
| 9. 无标签套用与封存：各臂动作、参照、难度与切点、M2 供体图、匹配缺口、共同键、四标志与两组命中键 | 先按 CPU 估；正式主机和执行配置待绑定 | #8 验收，#5 私封物经授权入口套用，先封存再请求唯一接标签 | **估计 2–4 小时**含封存／接标签前核对；AutoBot CL999F CPU 套用约 60m49s 为参考 | 不读真值；签核封存清单与接标签条件，不能把套用完成当接标签放行 [C01][C02] |
| 10. 唯一接留出标签，先全集、再边际／剔除表，交登记读数 | 主机和资源未定；不预设 GPU | #9 完整封存、固定访问记录和本人权限，负责人对确切入口及受保护绑定明确放行 | **估不了**：缺 Wayformer 实际窗口／动作复杂度、最终脚本、实测接标签时长；此前情景只估到能接，不含读后验收 | **需读一次留出标签，须负责人签**；连接后遇非有限按登记保留分母并记 NA，不重读 [C01][C02] |
| 并行线 N. CL807 噪声对照读数：三颗 N1/N1b、N2 打分及描述／迁移、汇总 | 冻结计划定 241 保存约束输出；实际卡型／CPU 和读数槽未绑定 | 三颗已产清单，仍须核零幅、正幅和相应入口／登记后放行；不把前向回执当分析回执 | **估不了**：缺双类登记脚本的 Wayformer I/O、15 次读数和汇总计时；不拿旧生产耗时顶替 | 按 §2.4 登记读 dev 真值，共 15 次进程读（N1/N1b 每颗共享一次，N2 每颗每幅两进程），需负责人放行；不是留出标签。与主链分列，未见新的 7b 串行等待裁定 [C01][C02][C08][C09][C11] |

**12/29 判断：没有训练尾巴，瓶颈是下游放行与卡位。** 旧排程的 35–61 GPU 卡时是条件情景（#2、#5 的真实拟合代理、#8），不含候选 CPU 转换、排队、额外合成卡时、噪声读数及正式接标签后的用时。241 GPU1 确切释放时间、盲终拟合与留出卡、各签字时间都未锁，不能承诺 12/29，也不把旧 12/14–19 情景当日期。先并行备 #3/#4 和 N 的无标签材料；拿到 241 卡位与转换实测后重算关键路径。 [C01][C02][C03][C04][C10]

```claims
C01 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | cl704_wayformer_line_roadmap/WAYFORMER_NUPLAN_SECOND_ROUND_PREP_AND_CAPACITY_20261211.md | dfbf9208d5bd435c2fa78e8994ea1d885942bcdadae7807f12371899ba579a7f
C03 | sha | cl704_wayformer_line_roadmap/NOTE_WAYFORMER_NUPLAN_POLICY_PLACEMENT_20261211.md | 0a082ccee31b4bdb1039d3c109ed9152744ebb280fb9a9ab08a524ffd20ac17c
C04 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b
C05 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/TERMINAL_02_RAW.txt | 86b874764e0a9490b6367a6c92ce6f45f947b7b34c84b14d3d10c0a83e8bbb23
C06 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/STATUS_POSTTRAINING_01.md | 5978a6f8f8b200582839158508a6dc1350cf4b95a0e9a3f152545f46988fe9a7
C07 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DELIVERY_CL1001_DELTA_WF_LOCK_r3.md | f308c6365e7bb822eba09fa673de367a6de80775c03d6e5ab63bb64c284581cb
C08 | sha | cl807_wayformer_noise_production/REPORT_S06_FINAL_MANIFEST_COMPLETE_20261205.md | ccbcb08803e18c0224b59e9fe9f3447b3e12c528e591922323c6e72e8a093f12
C09 | sha | cl807_wayformer_noise_production/records/CL807_S07_PRODUCTION_PROGRESS_126_RAW.txt | 5319881e78bacd3785735b1f9faf09b9b292b1e1e4a8bdf228dce8a4b26a1c8d
C10 | sha | cl1010_gate_wf_nuplan_policy31_bundle_20261211/GATE_CL1010_R2_SUPPLEMENT_CHECK.md | 0a57187b87107afbb08f8514e65b05f5a74f3de33ef82dc6f76a4e16b9ee5c3b
C11 | sha | cl471_wayformer_training/remote/ssh142_log/2582_10.2.15.142/stdout.txt | fef94827c6168955faa9570f5822fcacb2062bd5649a964b4c7537c22c557798
N01 | nocode | Only a schedule and status inventory; no commands or access authorized.
```
