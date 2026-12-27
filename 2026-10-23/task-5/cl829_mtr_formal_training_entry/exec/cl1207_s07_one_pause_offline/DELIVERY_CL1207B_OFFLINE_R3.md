# CL1207B | MTR nuPlan 07 单次排程暂停离线交付 r3
Tier 1 - 本机合成核验。失败时保留原件并停报。
Action: none

科研（9）交接 · cl635_skills_release_active · v6 · 依据派发及其技能快照 [C18][C91][C92]

## 结论与首个阻断

本机重跑退出码 0。两种顺序、单次占用、拒绝分支、状态摘要比较及损失窗口均按原判据通过 [C09][C12][C13][C14]。CL1207 签字单仍为待签，工程放行与真实订单摘要未绑定 [C20][C10]。本件只交付离线决策程序和源代码差异。没有安装 tmux 服务、发送生产请求、接触 GPU 或读取真实样本。既有启动器和看守仍须完成现场互斥交接才能使用此设计 [C05][N01]。

## GPU0 与 08

负责人裁定 infoROM 属长期存在的固件警告，06 及 08 首轮均在这一状态下完成，警告不阻挡 08 续训。此为负责人裁定，日志检索仅给出出现历史 [N01][C01]。续训仍须同时具备统筹放行件和相邻 PASS 回执、负责人亲口确认「卡已还回」、现场 MIG 完整编号与原绑定逐字相同。空闲显存不能替代归还确认 [N01]。

历史检索文件 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\history.txt
SHA-256 5eb0e7cc038ad0c6b6358aacec0b44694e785d95396f6e3ce77965f59105177a [C01]

history.py 对 CL471 本机编号目录中现存的 1761 份 stdout.txt 做字节串检索，末号 #2880，共 60 份命中。按台北时间，最早 #0001 为 2026-11-21 20:32:13。#2879 前最近无该字符串的是 #2878，2026-12-14 21:16:10。该条缺少完整显卡表。按 NVIDIA-SMI、Processes 和 A100 三项同时出现的口径，未找到此前完整显卡表无警告的记录。缺文件不计为无警告 [C01][C02]。此前 #2879 只读快照显示 08 终态 rc 12、07 等待器 WAIT_CARD、Wayformer WOMD 08 第 127 轮批索引 3187。该快照仅代表采集当时 [C21]。

## 首次失败与修正

本报告取代 DELIVERY_CL1207B_OFFLINE_R2.md，补记首次失败证据的引用用途 [N01]。
SUPERSEDED-OK verification.txt First failed run stdout only. Current verification is verification_02.txt [C03][C09].
SUPERSEDED-OK handoff.py Original failing source required for the type-only comparison with handoff_r2.py [C04][C05].

首次 verify.py 退出码 1。verification.txt 保存标准输出至 missing approval，异常来自会话标准错误，未写入该 stdout。handoff.py 第 46 行向第 21 行的 SHA-256 传入字符串，抛出 TypeError: Strings must be encoded before hashing。原 synthetic 目录及文件保留 [C03][C04][C06][N01]。

handoff_r2.py 取代首次版本用于本次核验。唯一逻辑差异是计算 receipt_sha 时先将 str 按 UTF-8 编码，原始 bytes 直接传递。rerun_02 下以原模块名放置副本，verify.py 与 boundary.py 逐字节沿用。摘要先存 PRE_RUN_SHA_02.txt，再从本目录执行 python -B rerun_02/verify.py。输出 verification_02.txt，含退出码。所有核验项和判据沿用 [C04][C05][C06][C07][C08][C09][C15][C16][C17]。

## 拟绑定与操作走查

1. 唯一对象是 142 GPU1、20261007、a0001 到新 a0002。配置见 C33，身份及卡 UUID 见 C34。拟绑定签字、决策先于任何结果的证据、工程放行、7b 批准、构建、独立键、掩码与前向放行回执。需将真实批准摘要独立固定，并验前序成功、卡归属、进程及目录。合成用的 approved 字段只模拟回执 [C05][C06][C20]。
2. 原链占有 mtr0708_chain/state_07/lock 并以 launch_called 防重，原看守另占 mtr0708_resume/state_07/lock，检查 claim、WATCH_DONE 与 controlled_stop.json。两把锁各管各的。只在两个旧所有者都已交出控制、记录与进程一致时，拟由单一服务器 tmux 仲裁器按链、看守顺序非阻塞持有两锁。不可持锁再调用会重取同锁的原主程序。若原链已启动，按已启动分支核验，绝不再初启。合成输入模拟交权和卡状态，文件独占创建防重。真实锁交接、tmux 守候、批准解析和跨进程竞争尚未联调 [C39][C41][C05][C09]。
3. 先就绪则前向一次，干净完成且归卡后初启一次，例外作废。否则保留原初启。训练中首次齐备时拟绑定 run identity、run ID、branch ID 和唯一请求摘要，实际请求须符合 C37。仅下一轮完整发布且受控退出 rc 12、进程退出、卡空闲、请求获接纳、谱系末行对应轮步与父身份、原件与 NAS 副本 SHA 匹配并且两端回执相同才可交卡。目标末轮自然完成时不得派生恢复。保留原请求。现看守遇待处理请求会拒绝，旧派生器只认基础设施中断，运行时另核准许理由。不得将本次例外写成旧理由 [C37][C38][C39][C40][C05][C20]。
4. 前向失败、重复、卡占用、仍有看守、过期、缺批准、错副本、错顺序、缺 CUDA 状态及步号断裂均按原用例拒绝 [C09]。前向终态核实并归卡后复核同一父件，拟仅从下一轮恢复。exception.diff 为 proposal.py 生成的两处差异，限定一次事先安排的排程暂停，派生器与运行时订单摘要均留空拒绝。正式注册、训练设置和旧代码保持原样。订单包含运行事实，须由独立审核的签署机制提供可信绑定，不能预填未来摘要。真实检查点、请求原件、停止及前向起止、归卡、恢复和异常须只追加存证 [C10][C11][C13][C20]。

## 状态与损失

沿用 C31、C32、C35 及 CL1207A 的 CPU 比较与 241 CUDA 补测 [C19]。本次 compare_state 对合成权重、优化器、调度器、学习率与步号、Python、NumPy、Torch CPU、逐可见 CUDA、加载器生成器、采样轮次及全序列进行比对。32-true 要求无活动缩放器，另有活动缩放器摘要分支。真实状态需在同一恢复阶段、下一次随机抽样前取证并对齐完整暴露顺序。本次使用合成摘要和序列，未证明真实 GPU 模型逐位等价 [C06][C07][C09][C19]。

boundary.py 的位置参数依次为父段与续段 rank 0 步日志、父检查点导出的 cl89_meta JSON、新输出路径。保留末五与首五条微批原行及摘要，解码浮点损失，核对轮批号、累积步号和恢复学习率。合成窗口输出 HOLD_OWNER_REVIEW。相邻微批样本不同，损失差值无签署阈值。缺行、非有限、错步或无法判定均须停报。独立命令写证据后返回 2，供上层暂停流程复核，本身不能阻止正在运行的训练继续推进。真实续跑的同步等待点及人工判读仍待工程与负责人确认。禁止按损失选点 [C07][C12][C19][N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\history.txt | 5eb0e7cc038ad0c6b6358aacec0b44694e785d95396f6e3ce77965f59105177a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\history.py | 4d3decdfd2e685fd4a3a6ce534b2db7f554a2eaf27994a235b2027a8debb9d54
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verification.txt | 02422e06ce8262adbdb5b77bd455e66e2329dcc29e2cb0d003dd33ce0b1ce08f
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\handoff.py | 93cb1c13a2ff20d41c65dd584b931562dabc02ab96ec173f913309a6c5e55929
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\handoff_r2.py | 01bb234c9c8d634253606a3e148b6d73b976634e119497bf51461692d52f96fb
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verify.py | f2cd30ec88e6772c8a8b68655fac7726a64aac8b140f1bb68344fe1cc58d1620
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\boundary.py | 1e6f47e581a77460d8ea134ff4e8bf92e01029de0e25472cc2d50790abca6456
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\PRE_RUN_SHA_02.txt | 796d7bb5e554ae94ab4a80186b222ed8825e3c0f448a4d985386d64a49e73a0a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\verification_02.txt | 8839c637ba774b402595ff1969a1af4572a0f0bdbe71a226671c3f793aca13ad
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\exception.diff | eec839ae34421898d501fc469a6d12f67419c06f11c792d917ceb82e17d52654
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\proposal.py | 5a072898c84fad2e7b51532154a234219aca80b9937deda81fcdae2ff98f72b6
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\synthetic\window.json | f6667edaaf9ce1de5ad57b6069111ec9bb1d8edd4b97a60ea2716e7fd797f39c
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\synthetic\normal\synthetic.jsonl | 0cc7d56d8b4dc6204b6b0c250a02346fd917674ac4bce8aa0b88d475a3307591
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\synthetic\early\synthetic.jsonl | 684f93e7118127571a930dfd51667c80f3d5ddb3b5454e4152de0d8849cb202d
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\verify.py | f2cd30ec88e6772c8a8b68655fac7726a64aac8b140f1bb68344fe1cc58d1620
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\boundary.py | 1e6f47e581a77460d8ea134ff4e8bf92e01029de0e25472cc2d50790abca6456
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\rerun_02\handoff.py | 01bb234c9c8d634253606a3e148b6d73b976634e119497bf51461692d52f96fb
C18 | sha | T5\cl1207_mtr07_resume_equivalence_142\DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.md | dcb9725c01c6a30d5217020d7127791922b7368189b5de99a9f51e7fa462c77e
C19 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C20 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C21 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2879_10.2.15.142\stdout.txt | 01abe07dbd2fea51df8e7838717024baca1b16c5933765984cdb08ad77d5cb23
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\test_stop_resume_cpu_r4.py | 8d36ca8f7db0d4a704472ce2c61c9a931b223385ebc025bde21fed33123529a6
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\acceptance\tools\compare_acceptance.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 3bdc535703b4a6ff967361faf3d1730660ec81b82be06f0bdc452ccfade91231
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Owner instructions, first stderr transcript, offline scope, judgment and proposed operator procedure
```
