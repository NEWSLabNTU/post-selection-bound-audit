# CL731 派发：再审植入信号对照的设计页 r4、补充说明 05 草稿 v0.2 与审查方的反驳（给 Codex）

级别 1 - 写错的代价是再审漏掉修订稿里的缺口，或审查方不采纳的几处没有得到独立的检验，冻结后要另写补充说明；恢复途径是负责人签字前的又一轮。本派发不批准任何运行。
Action: read-only
写于 2026-11-28 18:42，审查方（写出把关记录 [C01] 的会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：交付了 `REVIEW_CL729_CODEX.md` [C03] 与 `REPORT_CL729_CODEX.md` [C04] 的 Codex 会话。写入目标：你新建的 `T5\cl731_planted_signal_design_codex_rereview\REVIEW_CL731_CODEX.md` 与 `REPORT_CL731_CODEX.md`，以及同一目录下你新建的 `records\`；别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。子代理与工作流的规则同你上一份派发 [C05] 的发送条件一段。

## 0 这项工作服务于论文的哪句话

同上一份派发 [C05] 第 0 节。你的复审结论是 REVISE。审查方逐条判断后写了把关记录 [C01]，改出设计页 r4 [C06] 与补充说明草稿 v0.2 [C07]；有七处没有照复审做，理由写在反驳 [C08] 里。

## 1 你要做的事

1. **第 0 步**：核本派发旁的回执；核 [C06] [C07] [C08] [C01] 的摘要及它们旁边最新的回执 [C09] [C10] [C11] [C12]（以带最大序号、结尾 `RESULT: PASS`、记录的摘要等于该文件摘要的那一份为准）；核第 2 节新增绑定文件的摘要。任何一项不符就停下。
2. **核修订**：你上一轮的每条 MUST 与 SHOULD，在 r4 与 v0.2 里是怎么处理的（采纳、改写后采纳、反驳），处理是否成立；凡改了的句子，对照它引用的原文或代码行核对，核对用你保存的脚本，输出写进 `records\`。
3. **回答反驳**：反驳 [C08] 的七条逐条回答“成立 / 改写后成立 / 不成立”，给理由，并回答它末尾的问题。不为与你上一轮一致而坚持，也不为结束这一轮而让步；看不出的地方写看不出。
4. **找新缺口**：修订引入的新条文（判据、第二族的构造与可行性、阶段 3 的排组、触发线、实施清单）有没有新的缺口，按上一份派发 [C05] 第 1 节第 3 步的 MUST / SHOULD / NIT 定义标级。
5. 写 `REVIEW_CL731_CODEX.md`（英文，不超过约 1,500 词，第一行 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，CLEAN 只在没有 MUST 时用）与 `REPORT_CL731_CODEX.md`（第 0 步结果、打开过的文件清单、核对脚本的路径与摘要、破坏性命令扫描），然后停下。

## 2 绑定的文件

- 上一份派发 [C05] 第 2 节的全部绑定文件，摘要照那里，可以照旧逐个打开。
- 新增：把关记录 [C01]；设计页 r4 [C06]；补充说明 v0.2 [C07]；反驳 [C08]；机时脚本与输出 [C13] [C14]；上一轮你没能读的四个文件：补充说明 01 [C15]、02 [C16]，交接 [C17]，CL723 把关记录 [C18]。

## 3 约束（不可变）

- 同上一份派发 [C05] 第 3 节，读取范围按本派发第 2 节扩大；其余不变：不检索目录、不递归列名、不连服务器、不联网、不运行流程代码；不得打开或列出 T5 下名字里带 sealed 或“封存”的任何目录或文件，`T5\cl719_planted_zero_seeds_own_judgement\`，台账与研究日志，任何真实标签表、真值、确认集与留出集的文件。
- 不改被审的任何文件；意见里可以给替换文字。
- 要防的失误：把工程细节（文件布局、随机流算法、摘要格式、日志格式）定为 MUST；没有推导的数值线；篇幅远超要求。看不懂或拿不准的地方停下问，不要猜。

```claims
C01 | sha | T5\cl730_cl729_review_gate_and_design_r4\GATE_CL730_CL729_CODEX_REVIEW.md | af30917ccd0bee8238b7b3cf9e8f15a7aa4468d5bed183d73fe46dbea179e903
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl729_planted_signal_design_codex_review\REVIEW_CL729_CODEX.md | a8c1592a5bf43d282ea959e544f6d55ee5f9c4908a5c32e4b1b055b39a5e6492
C04 | sha | T5\cl729_planted_signal_design_codex_review\REPORT_CL729_CODEX.md | 9b4a46dbe004bdd5b78948cca8dfde04504c6171ced3594fdf59f4a815f3e229
C05 | sha | T5\cl729_planted_signal_design_codex_review\DISPATCH_CL729_CODEX_REVIEW_PLANTED_SIGNAL_DESIGN.md | 07390e3715202df8a28712a4c1b15084a0a9898631eb3c8709d2dba257e48dba
C06 | sha | T5\cl730_cl729_review_gate_and_design_r4\DESIGN_PLANTED_SIGNAL_20261128_r4.md | 3dd3dcc98acab01d908d7a5688d6a8892bfa5176f73602084fa2b6b070f7eb0e
C07 | sha | T5\cl730_cl729_review_gate_and_design_r4\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_2.md | 48e0989a6e9e3520af42b8d4b7fe682e0fe6dd00519584d9e318658988b43a2f
C08 | sha | T5\cl730_cl729_review_gate_and_design_r4\REBUTTAL_CL730_TO_CODEX.md | 53be9338b0a246c340ecf12feed8e4ff50d2e9993b7ba632c84b143c57ab1659
C09 | sha | T5\cl730_cl729_review_gate_and_design_r4\CLAIMS_DESIGN_PLANTED_SIGNAL_20261128_r4_2.txt | df28306b1708d970b68c319796f2fb7611c54ebd20fe847c0b8251d5c551f8a2
C10 | sha | T5\cl730_cl729_review_gate_and_design_r4\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_2_2.txt | ba81491e4bf8c91359446286a770870618d826ba1ce0a8a3931ada0e734a9ea2
C11 | sha | T5\cl730_cl729_review_gate_and_design_r4\CLAIMS_REBUTTAL_CL730_TO_CODEX_2.txt | 36323c62c5e66d35920ee12ea29b155af4d6fabb26af5e2b65c280afe476225e
C12 | sha | T5\cl730_cl729_review_gate_and_design_r4\CLAIMS_GATE_CL730_CL729_CODEX_REVIEW_2.txt | d2d0b9931ca2ffb20fc51a91d2f55691c318511ae5f34930ce3e9495c822d99c
C13 | sha | T5\cl730_cl729_review_gate_and_design_r4\cost_sets_cl730.py | 80a0cbf05c47b6dc5f1a61b8e54dcc2731d029cfbf7c8975769202fb1ae644ad
C14 | sha | T5\cl730_cl729_review_gate_and_design_r4\cost_sets_cl730_run1.txt | d178d2f499a7fc50641937fcd7146793ed8973bf1868bc2cb72f8d171ae4513a
C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md | 1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712
C16 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md | 6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef
C17 | sha | T5\cl726_rulings_1656_and_design_page_handoff\HANDOFF_CL726_PLANTED_SIGNAL_DESIGN_PAGE.md | 1d70a061df643d02732370703944e747737bb29eb5ff6c8bd2bdeb2465807257
C18 | sha | T5\cl723_cl720_presend_review_gate\GATE_CL723_CL720_PRESEND_REVIEW.md | 103b9056fd29d94d82a6a6e35ef093120199083e1180f8746dccf4609649556f
```
