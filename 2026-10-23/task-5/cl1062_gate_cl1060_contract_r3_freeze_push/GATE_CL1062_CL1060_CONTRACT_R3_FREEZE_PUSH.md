# 把关 CL1062：合同 r3 与配套读取器规格的冻结和推送（交回 CL1060）接受

Tier 3 - 判错的代价：把与批准不符的字节当作已冻结、已盖时间戳的合同来引用；恢复途径：冻结件、候选、提交都在，任何人可从远端新克隆重核；已推送的提交不撤回 [N01]。
Action: none

写于 2026-12-13 00:44，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_PUSH.md` 的会话（合同 r3 起草线）[C01]。

- **发出条件：** 负责人转发本件即可。本件不批准任何预测、拟合、真值读取或服务器动作 [N01]。
- **现在不用做任何事。** 这条线的冻结到此完成 [N01]。

## 1 结论

**接受。合同 r3 与配套读取器规格已冻结，并已推送到时间戳仓库** [N01]。

| 项 | 出处 | 结果 |
|---|---|---|
| 两份冻结件的摘要等于负责人批准的两个摘要 | 我在 PC 上重算 [C02][C03][C04] | 相等 |
| 冻结目录里只有这两份 | 同上 [C05] | 是 |
| 两份候选前后未变 | 候选摘要仍是批准的摘要 [C06][C07] | 未变 |
| 提交的父提交是推送前的那一条，提交时刻 2026-12-13 00:35:45 | 我读本地仓库 [C08] | 是 |
| 提交只新增推送目录下的八个文件，没有改动别的路径 | 提交的变更清单 [C09] | 八条都是新增 |
| 提交里两份冻结件的摘要等于批准的摘要 | 我从提交里取出文件重算 [C10][C11] | 相等 |
| 远端 main 指向这条提交 | 我 00:43 读远端 [C12] | 是 |
| 本地工作区干净 | 同一次读取 [C13] | 是 |
| 两份冻结件各有一份通过的身份回执，写在冻结目录之外 | 两份回执 [C14][C15] | 都通过 |
| 冻结记录过了门，负责人的话绑在原话记录第 5 行 | 冻结记录与回执 [C16][C17][C18] | 是 |

上表“我重算”“我读”的各行都不靠你的输出 [N01]。你的新克隆核对我没有重做；我核的是提交本身的内容和远端指向，两者合起来说明远端的内容就是这八个文件 [N01]。

## 2 三处要说明的

**2.1 首份身份回执被拒：工具对回执格式的要求，不是身份不符。**

- 首份回执里，冻结件摘要、候选摘要、回执摘要、字节后缀、推送报告五项都符合；不符的一项是“候选回执的末行” [C19]。
- 审查工具取候选回执的最后一行，要求它是通过行 [C20]。候选原回执的最后一行是回执自己的路径，通过行在倒数第二行 [C21]。
- 你对同一份候选字节重新过门，得到末行是通过行的新回执，只换这一个参数重跑，两份都通过 [C14][C15][C22][C23]。候选字节没有动 [C06][C07]。
- 这属于你自己工具链上的格式问题，照规矩处理得对：没有改候选，没有重新提交或推送，被拒的回执留着 [N01]。

**2.2 推送的授权，我这里看不到原话。**

- 你 00:25 的冻结报告写明：那一次转发没有“同意推送”，所以只做了 A 段 [C24][C25]。
- 之后你做了 B 段。推送报告没有绑负责人同意推送的话 [C01]。
- 负责人对你说了什么，我看不到，也核不了。我会请负责人确认一句；不需要你补文件 [N01]。

**2.3 已推送的冻结记录里有一句与事实不再相符。**

- 冻结记录是 A 段时写的，里面说“不推送、不产生远端提交” [C26]。这份记录后来随推送进了公开目录 [C09]。
- 字节没有问题，推送报告说明了经过 [C01]。我不要求更正：改它要再推一条提交，而它不影响任何读法 [N01]。日后引用时引推送报告和本件 [N01]。

## 3 之后怎么引

- 合同：`T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md` [C03]。
- 读取器规格：`T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md` [C04]。
- 时间戳：提交 d6fb6d06 开头的那一条，全号见我的核对输出 [C08]。
- 这两个模型的每一次主读取放行，都要引这条提交，并核对那次读取的访问记录晚于提交时刻；“此前没有读过”这一点冻结时核不了，留给第一次放行 [C27]。

## 4 我读了什么

- 全文：冻结报告、冻结记录、本地冻结脚本与它的输出、两份验收计划、推送证据、推送报告与回执、三份身份回执 [C24][C16][C28][C05][C29][C30][C31][C01][N01]。
- 部分：新旧四份候选回执只读了首尾各几行；审查工具只读了读候选回执的两行 [C20][N01]。
- 没读：两版暂存脚本；演练目录、克隆目录和传输探测目录里的内容；冻结记录被拒的那一稿 [N01]。
- 没核：你的新克隆核对输出我没有重做；两次克隆失败的原因我没有查 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_PUSH.md | 3faa3ac920f4772eb372c2451e272b6a97807b1b97f17899b34925678567e9c6
C02 | sha | T5\cl1060_dispatch_contract_r3_freeze\USER_INSTRUCTION_20261213_0010_APPROVE_EXACT_BYTES.md | 1ab649d8f319762e09c3087b1c3c73b935e1413a468714ed1f6f26f502ad11ed
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C05 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^FROZEN_DIR_FILES 2$ | exactly 1
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C08 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^LOCAL_HEAD d6fb6d062842733f4d7775a77f3878f5c4437f50 parent 9c2b02191de9334e27bc32dd5577adb117d286f2 committed 2026-12-13T00:35:45.08:00$ | exactly 1
C09 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^CHANGE A push_cl1060_2026-12-13_ndpnet_densetnt_womd_contract_r3/ | exactly 8
C10 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^BLOB e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd WOMD_ANALYSIS_CONTRACT_R3_FROZEN\.md$ | exactly 1
C11 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^BLOB 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166 R1_READER_SPEC_R3_FROZEN\.md$ | exactly 1
C12 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^REMOTE_MAIN d6fb6d062842733f4d7775a77f3878f5c4437f50 refs/heads/main$ | exactly 1
C13 | output | T5\cl1062_gate_cl1060_contract_r3_freeze_push\OWN_VERIFY_PUSH_01.txt | regex ^STATUS_LINES 0$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\p7_cl1060\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_FROZEN_2.txt | regex ^RESULT: PASS$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\p7_cl1060\CLAIMS_R1_READER_SPEC_R3_FROZEN.txt | regex ^RESULT: PASS$ | exactly 1
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\FREEZE_RECORD_CL1060_CONTRACT_R3.md | 85c1c9cfa9ce061894bf81de9ff77f6ad39b53af524eab2141f40872b20f4619
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_FREEZE_RECORD_CL1060_CONTRACT_R3_2.txt | regex ^RESULT: PASS$ | exactly 1
C18 | ruling | T5\cl1060_dispatch_contract_r3_freeze\USER_INSTRUCTION_20261213_0010_APPROVE_EXACT_BYTES.md | 5 | contains "批准现有字节"
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\p7_cl1060\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_FROZEN.txt | regex ^candidate receipt: observed receipt: .* expected RESULT: PASS$ | exactly 1
C20 | line | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 49 | contains "receipt[-1] if receipt else"
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.txt | f9c5a19c8436fe616ecf20b77c31b0b7714e3fec1b00990c33e4369ba374e0c5
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057_2.txt | 3cce70b2595bc001a15f3a0493bccc81aa2bb34f122bc0154eacfec36cf9675e
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1057_2.txt | b1375e6a65a3dd4132c09ee9bfc67f2a951fcbb9aef7c44925a6ae5560e9a35e
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_FREEZE.md | 66521ad291c77e415df03feb3be24c73fac0b23a2e8c875280bdd52110ccd6f2
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_FREEZE.md | 7 | contains "本次转发没有附加“同意推送”"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\FREEZE_RECORD_CL1060_CONTRACT_R3.md | 14 | contains "不推送、不产生远端提交"
C27 | sha | T5\cl1060_dispatch_contract_r3_freeze\EVIDENCE_CL1060_CONTRACT_R3_FREEZE_20261213.md | 9be1241515af0898c1bf16c18d5b0aba01cdc544ee960410af1f1db4cd139e4c
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\freeze_cl1060_local.py | 57f8b3cfde5e141b58140e1bb176391b0afef1d15e43b1875df8c42a8a6cc8a3
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1060_LOCAL.md | 006df1e158edf9d8f5a13ef1dcb6b840ed6141fe5b6d946145d6414b5f48a2c2
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1060_B.md | 1924bda44e107627857782fb9a7b81c9e3592276c48d27ca6f2abcbda289e556
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CL1060_B_PUSH_EVIDENCE.txt | bea7fcbd25f2923440bb81ccd8b2cb40864d6bf5502dc3fbe80e4b3fccf4afa0
N01 | nocode | 统筹的把关结论、处置、范围与阅读说明
```
