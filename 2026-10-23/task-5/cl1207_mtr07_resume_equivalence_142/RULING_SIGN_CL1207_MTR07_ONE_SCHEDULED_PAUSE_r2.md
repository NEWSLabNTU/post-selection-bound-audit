# CL1207 | MTR nuPlan 07 单次排程暂停裁定及负责人签字单 [N01]
Tier 3 - A real interruption changes the declared restart history. Preserve the original and require a signed exception and a reviewed implementation.
Action: none

科研（9） · 2026-12-14 20:56 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
**待签，未生效。** 仅适用 142 GPU1 上的 MTR nuPlan 20261007。负责人已定处置原则。此单不改登记，不向现有训练、放行文件或看守进程写入指令 [C03][C06][C11][C13][N01]。

## 裁定依据

已核。原登记只列有证据的基础设施中断、检查点完整性故障及与评分无关的入口或运行错误。CL1104 仅覆盖 08 那次让卡。此次记为登记外偏离，论文、台账及恢复记录全部使用「一次事先安排的排程暂停」。严禁填入基础设施中断或其他旧理由。决定为主线 Wayformer nuPlan 留出前向让卡，在 07 产出任何验证或测试结果之前作出，与结果无关。保留决定时的放行与等待记录，附签字及时间。若顺序无法证明，暂停不得实施 [C06][C12][C13][N01]。

已核。按 08 的测试方案在 142 使用 07 的入口、种子和原比较器。首次与恢复入口各 17 个文件经摘要核对。合成 CPU 对照共 11 项通过。连续训练 A 与请求在第 1 轮结束的 B 检查点、步记录一致。C 从该点恢复，第 2 轮首批 batch 0、global_step 3，后两轮与 A 一致。缺少 Python、NumPy、Torch、加载器随机状态或移位样本均被检出，错误轮次被拒绝。测试记录及终态见 C19 和 C20 [C01][C02][C03][C04][C05][C14][C15][C16][C17][C18][C19][C20]。

界限。小模型合成样本和模拟副本只核验恢复机制。真实 CUDA 全程逐位一致、真实副本的写入与本次新增的暂停理由路径仍无该项实测。原恢复校验只接纳登记理由，自动恢复遇到受控停止请求会拒绝。当前未装自动让卡，不能以改名或绕开检查解决 [C07][C08][C09][C10][C15][C20][N01]。

## 执行约束及同页续记

1. 08 结束前若 Wayformer 的负责人批准、受保护构建、独立键和掩码回执及前向放行均齐，互斥切换后先跑前向，再初启 07，例外用量为零。否则保留原链先跑 07。GPU0 仍归实验室 [C11][C13][N01]。
2. 仅在前向完全就绪且本例外已签、工程入口另经把关时，允许服务器等待器发一次有摘要的让卡请求。下一轮末按正常停止入口保存，核对轮次、步数、父链、已发布回执、原件与副本同一 SHA，证实进程正常让卡及卡空闲。任何缺项、失配、抢跑或重复请求均停报，禁强杀、删档或从头训练 [C07][C08][C09][C10][N01]。
3. 仅当前向干净完成、核验通过且卡已归还，才从同一检查点自动续跑。复核原始配置及随机状态、首批顺序与步号、暴露连续性。按签署例外单独记录事由，原登记原封保留。现有白名单和受控停止互锁需经独立把关的单次入口衔接。任何一致性核验失败立即停报 [C05][C06][C07][C08][C09][N01]。
4. 同一记录以只追加的附件绑定此单摘要。留存请求原件与时间、决定前状态、前向许可摘要、轮末序号与步号、检查点路径及摘要、远端副本与核验回执、停止时刻、前向起止和终态、续跑时刻与新尝试号、衔接核验、异常与披露。未发生项写未发生，签字正文不回填 [N01]。

**负责人签署句**　我同意按 CL1207 所列限制，仅为主线 Wayformer nuPlan 留出前向允许 07 一次事先安排的排程暂停，按登记外偏离披露 [C06][N01]。我已知合成核验的适用范围，任何不一致停下回报 [C20][N01]。本签字不代替程序把关或任何数据访问批准 [N01]。

负责人 ______　台北时间 ______　签署时绑定本文件最终 SHA-256 ______　状态 待签 [N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\test_stop_resume_cpu_r4.py | 8d36ca8f7db0d4a704472ce2c61c9a931b223385ebc025bde21fed33123529a6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\acceptance\tools\compare_acceptance.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 3bdc535703b4a6ff967361faf3d1730660ec81b82be06f0bdc452ccfade91231
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s07.json | fe64079c438703d312bc3c04faa39096af7c893f1c927524e514ea3636cd254d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C12 | sha | T5\cl1104_ruling_mtr08_restart_basis_lab_card\RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md | 847c810bee5cd1fc94c4f5ece0171a6dfa5364f1ce44623357b64bef116f9ca4
C13 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2863_10.2.15.142\stdout.txt | 101a3c573128f079035d7015f48a67f7adf9bffd6293f3144b76bbd2d6d3a75b
C14 | sha | T5\cl1207_mtr07_resume_equivalence_142\arm_cpu.sh | 202a259bd747dcd7a9944dec2afa3c2ddf10f3cf1eb16a9c0fd503ad9c03deb2
C15 | sha | T5\cl1207_mtr07_resume_equivalence_142\test07.py | fe624e0153fec6288cf73ccbbebb6ed212920554764019d005f91fc70465b787
C16 | sha | T5\cl1207_mtr07_resume_equivalence_142\compare.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C17 | sha | T5\cl1207_mtr07_resume_equivalence_142\prep.py | a28913ae2930e93083e06ce52a37dde122f1f86134df8a76949b8df89953baed
C18 | sha | T5\cl1207_mtr07_resume_equivalence_142\prep_01.txt | 2b9096b50ae5e24df79036683f1af0a9efe9da1b90a374dc006c4d90925f04f0
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2865_10.2.15.142\stdout.txt | c9361ecae8a015ad9cc6f8311c181eecbff65361361b2b572059a0f651d700de
C20 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2869_10.2.15.142\stdout.txt | 9b4e0509a06dcde863325f599aeb2a387333e799bcb1d0c89bacfe0b3e134561
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
