# EVIDENCE · CL788 四窗演练 r5 实测证据

Tier 2 - 科学解释待审查。四窗事实对应原始回执。
Action: none
写于 2026-11-30 12:01（台北时间）。

接续 r4 EVIDENCE。四窗原历史缓存、输入验收和原模型控制由已有回执绑定 [C01][C02][C03][C16][C17][C18]。

## I1 模型参数和写入排序

142 #176 用只读脚本复算绑定模型 `wayformer.py` 和 worker patch `base_dataset.py` 的 SHA-256，二者与开训绑定吻合。完整摘要见原始输出的 `I1_SHA` 两行。`base_dataset.py:620` 至 `base_dataset.py:632` 显示，锚帧中心坐标 XY 取范数，无效锚帧的距离设为 `1e10`，按距离 `argsort` 取前 K，对历史数据、掩码、位置与末帧位置使用同一顺序 [C03][C04][C05]。

同摘要的本机模型源码中，`wayformer.py:64` 定义可训练的 `agents_positional_embedding`，`wayformer.py:124` 至 `wayformer.py:132` 在智能体编码上相加。前向拼入的 ego 编码用参数轴 0，缓存槽 0 用参数轴 1，缓存非目标槽 `s` 用参数轴 `s+1`。142 取回模型摘要，位置参数的行来自本机规范化字节同摘要的副本 [C03][C04][C06][C07][C31]。

## I2 诊断副本的固定置换

同一 20261007 末轮检查点和原四窗上建内存诊断副本，输入与槽位置参数同步重排。每窗经过原四个固定置换。原模型参数相等校验通过，诊断回执为 `diagnostic_only=true`。原 16 次最大坐标差 2,450.333 mm，同步重排后全部满足 1 mm 和 Top-1 原门 [C02][C07][C08][C09][C10][C18][C29]。

| 锚点 µs | 通过 | 同步重排最大坐标差 mm | Top-1 翻转 |
| --- | ---: | ---: | ---: |
| 1620928605001142 | 4/4 | 0.003820397 | 0 |
| 1620928860001106 | 4/4 | 0.003817607 | 0 |
| 1620929130000999 | 4/4 | 0.001670592 | 0 |
| 1620929475000770 | 4/4 | 0.000479681 | 0 |

按预先写定读法，这 16 例支持假设甲。槽位置参数足以解释本轮测得的置换超线。科学解释提交审查 [C02][C08][C23]。

## I3 四窗的完整槽序检查

输入来自本机保存的已接收历史 tar。用同一 `build_action` 生成 D/R，从历史的最后一帧取中心坐标 XY，按生产者的无效哨兵检查。每个 S0、D、R 都枚举已占用的非目标槽对，候选独立对照所在窗槽 31。四窗的槽 31 锚帧均有效。违反明细的 JSONL 为空，0 处违反 [C03][C11][C12][C13][C14][C15][C16]。

| 锚点 µs | 槽 31 距离 m | S0 例 / 违反 | 候选例 / 违反 | D 例 / 违反 | R 例 / 违反 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1620928605001142 | 36.108185 | 1 / 0 | 104 / 0 | 31 / 0 | 3,224 / 0 |
| 1620928860001106 | 52.339973 | 1 / 0 | 22 / 0 | 31 / 0 | 682 / 0 |
| 1620929130000999 | 30.828913 | 1 / 0 | 54 / 0 | 31 / 0 | 1,674 / 0 |
| 1620929475000770 | 27.062904 | 1 / 0 | 59 / 0 | 31 / 0 | 1,829 / 0 |
| 合计 | | 4 / 0 | 239 / 0 | 124 / 0 | 7,409 / 0 |

## r5 绑定与装批

r5 入场复核逐项控制与输入预检身份。固定置换为唯一失败项时允许继续，账本头包含原回执的 UTF-8 内容与摘要，并标 `fixed_permutation_hold=true`。本机 4 项替身通过，包括拒绝 T5 超线、缺项和新增控制，以及保留和复核原字节。实机证书在入场前复核正式头，比较与访问前裁定各复核两份头的原回执内容摘要。两份账本头的独立本机字节回读待补 [C02][C17][C18][C19][C20][C21][C22][C23][C24][C26][C27][C28][C30]。

142 #180 与 #181 的标准输出保存完成与 GPU 统计回执。比较终态为 7,537 动作，最大坐标差 0.022892845 mm，Top-1 翻转 0，低于 0.1 mm 自动 ready 线。`access_check` 返回 `settled`、`comparison=include`、`decision_sha256=null`，并绑定该装批回执。逐动作的原表仍在 142，现有本机证据可复核终态摘要 [C25][C26][C27][C28][C29]。

取证使用历史缓存、原检查点与无标签的比较产物。补充 03 的科学解释审查仍待进行 [C02][C08][C13][C18][C28]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_REHEARSAL_R4_STOP_20261130.md | 3545d864eedcb17dbed5d9e0e35ee5a5b3a412da6e7c34b84885465274f71730
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C03 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_04_CL788_I1_I3_SCOPE.md | 3461fa4777a7de7fe6326ebe02087cf57c8f6c06bc3146db98f38561230ff777
C04 | sha | cl471_wayformer_training/remote/ssh142_log/0176_10.2.15.142/stdout.txt | 25eae52d2fc1c6f6f1403728a7fc856eb627d5455832a36580a4e2460d165f21
C05 | sha | cl788_wayformer_ledger_stage_b/records/read_i1_142_r5.sh | cc064bc108a3f110fcc6a3cdab7a807424247bdd77ed51f69060cbbebeeb84e2
C06 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_PACKAGE_RAW.txt | 8fe52ee908f9972be93b93cd9786be33817698ee44286ab742a1a07ec8e6510a
C07 | sha | cl788_wayformer_ledger_stage_b/code/diagnostic_i2_r5.py | 46a4c9eb3906bb042f3776e1dd7234845813bf5e066299750be522018b6f3315
C08 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/i2.json | f0cd28c61c80facb8deff6740565158d7c3147d601843c1246d31fde84c314a9
C09 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/i2.r5.gpu.json | a31baf19d8636dc4533df28e0195b7c127911883abc8676132fb1f02eea2463e
C10 | sha | cl471_wayformer_training/remote/ssh142_log/0179_10.2.15.142/stdout.txt | 7960a6c552abf3ef2426df77bb2911cd35ea255445cf7f5230f547c0129e071e
C11 | sha | cl788_wayformer_ledger_stage_b/code/diagnostic_i3_r5.py | cd26ffc75be1fdac604a1fbaaf7ba6c07bebc4b0975d15dab27f1898df107ec2
C12 | sha | cl788_wayformer_ledger_stage_b/records/prepare_i3_cache_r5.py | fa8330f0fad349c3f0d401ef0c52d7fa8de6977a67c193ee8580f244a97ccc94
C13 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C14 | sha | cl788_wayformer_ledger_stage_b/records/i3_r5_actual/I3_SUMMARY.json | 670bf6352a37b05b3852d37cae3306f61609fbf8ce2b8bd63e905b8282a0f44c
C15 | sha | cl788_wayformer_ledger_stage_b/records/i3_r5_actual/I3_VIOLATIONS.jsonl | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C16 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/history_cache.tar | 7e9d9566bfcbcd8c6d0b917ffa7ab8a6be816e448bf3708310a1ffb5a7d37f0f
C17 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/INPUT_PREFLIGHT.json | 50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3
C18 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C19 | sha | cl788_wayformer_ledger_stage_b/code/controls_r5.py | 28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82
C20 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r5.py | aeb1f7a4a076d85aa62d78dbce898f97c2a4427cbbc19527dfe3048a2fb91620
C21 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R4_TO_R5.diff | 10fc5eeebdefb5d33d3e5d4bc970b37087dd29f041bd1ce6f657bb5a76928d28
C22 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r5.txt | 5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a
C23 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_REHEARSAL_R5.md | 88137fed01b09f1a3f628d3b052ba16521976fc95be96f427a4807fbe5791dea
C24 | sha | cl788_wayformer_ledger_stage_b/records/R5_TEST_RAW.txt | 7bcdda05d716548c324cd83ac2cce6eae6e02d91b5f05406c7fd5e5cce5f5264
C25 | sha | cl471_wayformer_training/remote/ssh142_log/0180_10.2.15.142/stdout.txt | 650f2e67b38605801e0ca86e98d46411a593b5a15a41a1fce8fe6f571df66951
C26 | sha | cl471_wayformer_training/remote/ssh142_log/0181_10.2.15.142/stdout.txt | 343ebf559bd2212798252b15d34e26849f99dda7f8d68fe1ed04b7a5403591d0
C27 | sha | cl471_wayformer_training/remote/ssh142_log/0182_10.2.15.142/stdout.txt | 04f17ec840f6ab191d77de4b41bbe0ec58c7268b569f36ab4533e721eab9ed1c
C28 | sha | cl471_wayformer_training/remote/ssh142_log/0183_10.2.15.142/stdout.txt | 45358e90e2c6601f3d827c7544a5b087eac58f1e3201dafeb40539c7b6e15617
C29 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R5_TERMINAL_RAW.txt | cf9e99d1b339312ea9643ad2230e706148902b76aecb448247cc7a6bd0d13bcf
C30 | sha | cl788_wayformer_ledger_stage_b/records/run_rehearsal_step_r5.py | ff5c98a9b51ac7392572920357af549f62ac79bcabd9e37968e47ad97a1748e3
C31 | sha | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py | 3946d8af8fe0c62db21408b8c09777f84224d0925993d3cd80df8653df0789d7
```
