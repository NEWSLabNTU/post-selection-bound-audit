# CL1210｜Wayformer nuPlan 留出集 7b 如何通过 [C01][C02][N01]
Tier 3 - Premature admission risks protected access. Hold B and C until the evidence is complete.
Action: none

科研（9） · 2026-12-14 21:26 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## A 已签　未决时，先分清三种结果 [N01]

已核｜负责人仅签 A，指定科研（9）保管日志。保留预约，按「待核可能访问」停线，不记零次、不重试。本文推演该情形，未查正本或私有标记，未认定发生新访问。标记先于 H5 校验，不能定有无。[C01][C02][C05][C08]

拟处置｜凭另获准的独立回执追加核正。证实未启动或读 H5 前拒绝，保留预约并记零，仍须签 B。证实读过 H5 即记，首份成功封存完整且身份匹配就复用。若读后失败，按 O4 另审，同种子从第 0 步重做中断的 P_diff，逐次披露。残件不查不删。[C02][C03][C09][N01]

推断｜始终核不清，盲态待审。不能据此判破盲或证明合格，不占留出接标签名额。第 3、4 项证据不齐，不能跳过该种子或签 C。查清这一步不靠试读。[C02][C03][C05][N01]

## B 未签　241 CPU 开发集盲终拟合 [N01]

已核｜缺新启动入口的合成端到端回执、获准落点、外部签署核验、与 CL286 的日志独占安排、上线走查和独立终审。旧版两次同摘要不覆盖新入口。科研（9）核账与把关，负责人按确切摘要单签，Wayformer 执行方实施。[C02][C04][C05][C07][C09][C18]

拟范围｜核清后，仅对缺合格封存且获批的系统新读受保护开发标签。06、07、08 逐颗做，每颗首次尝试一个读者周期、2915 窗。N6、S 分存，交 P_diff 首份成功封存许可回执和未看开发输出声明。不接留出标签。[C02][C03][C07][C09][N01]

## C 未签　Wayformer 自有 7b 第 13 项 [N01]

已核｜执行方按项交日期和摘要，科研（9）逐核 1–12，负责人签第 13 项。缺修订及 D2 全表、B 实物回执、揭盲前锁定及登记状态、暴露史及四指标、142 环境和输入清单、地图与库依赖、S05 记账及容量预算、19/44 套用与分析合成全程、顺序和未列读声明。[C02][C03][C04][C06][C07]

已核｜三颗 nuPlan 第 150 轮摘要与账本来源记录和前向代码相符，未核机上实物。签 C 本身不用新读。签后才准在 142 单机受保护构建同一批 243 段录制，独立枚举、双方查重、双向比键和全部 30 位掩码。执行方交回执，协调方按摘要放行无标签前向。封存后唯一接标签另签。[C02][C03][C04][C06][C14][C15][C16][C17]

## 142 GPU1　可交卡时刻取决于两道条件 [N01]

已核｜12 月 14 日 21:16，GPU0 仍留实验室。GPU1 跑 WOMD 08 第 127 轮，MTR nuPlan 07 已排队。推断｜近期不同均速推至 15 日 07:39、08:16 或 09:26。07:41 无保证，前向约 12 小时 9 分，不含构建和等待。[C02][C10][C11][C12][C13][N01]

拟排｜最早等卡空和构建比较通过、互斥放行均满足。若能先接，07 后排，暂停单作废。否则 07 先跑。只有 CL1207 签署生效、服务器衔接另审部署且前向就绪，才在下一轮末核过检查点及副本后交卡。当前无可承诺时刻，未部署让卡程序。[C02][C11][C13][N01]

条款定位｜冻结方案 330–349、355–371 行，CL704 第 27–30 行，CL439 第 116、118、136 行，工作进程 258–271 行。A 项对应 CL1206 r4，本文不签 B 或 C，不建立预约。[C01][C02][C03][C04][C08][C09][N01]

```claims
C01 | sha | T5\cl1210_wayformer_7b_route\OWNER_DECISION_A_ONLY.txt | f513aaf158d3528d59b1b122ad696b7a2cd9b605eff03ea8659643f0017bc4d7
C02 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C03 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C04 | sha | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 49f7a086e4b3bc82d6ea1c3d26994ca02192c22382e57e05c8aad35b4381ced1
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C09 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C10 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2877_10.2.15.142\stdout.txt | c4cbf43e4dbfd3a6bf765be6501b88a90ac5237c3b270394241e6398a6c56205
C11 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2878_10.2.15.142\stdout.txt | 2c1e47b215864674f2e34ea0c91f8f98ba2c805b0972dcce3e4fe1a056fe5405
C12 | sha | T5\cl1203_keyan9_scheduling_and_receipts\audit_01.txt | 765ba916526601475d2a8b38f097f2e35293ef188c631a79e8a14ee21ec05324
C13 | sha | T5\cl1207_mtr07_resume_equivalence_142\DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.md | dcb9725c01c6a30d5217020d7127791922b7368189b5de99a9f51e7fa462c77e
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\terminal08.json | b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\models.review.json | 002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\lineage.json | 59bad9a4bf5b17043f49426c87d16ac37059ff7c018fcad82798b9181a059081
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C18 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\source_audit02.txt | 19f2e7a6b3d589d73e9231f10b3e78637d4e85fc316516749b30ade8697370ab
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
