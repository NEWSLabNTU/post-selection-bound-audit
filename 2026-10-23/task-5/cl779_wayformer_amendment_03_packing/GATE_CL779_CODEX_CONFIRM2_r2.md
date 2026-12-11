# CL779 把关（r2；不带 r2 的一份被提交检查拒绝，作废）：Codex 第二次差异确认（REVISE，一条 MUST）与修订 03 r4 的加强

Tier 3 - if this is wrong, a point-only reading is certified without its predicate holding, or the exact dual scoring is registered with a gap, before the first Wayformer ledger and label access; recovered before the owner signs the exact bytes of r4.
Action: none
Written 2026-11-30 00:21 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Confirmation file [C01]; amendment r3 [C02]; amendment r4 [C03]. Nothing runs; writes: this file.

## 1 结论

- 复审确认 r3 解决了上一轮三条 MUST 中的两条（改批比较、弃权零界），七条 SHOULD 中四条已解决。
- 剩下一条 MUST（第 5.8 节点值类读数的认证条件）成立，但性质是措辞歧义，不是推导缺口：r3 第 5.8 节第一句已把“比较不变”定义为判法在整个范围上取值不变，第三句“classes (a) and (b) are certified on the point alone”我的本意是“按点值的比较来认证”。登记文本不能有两种读法，所以照改；不承认这是一处新的科学缺口。
- 我另做了一处加强（第 3 节），这是本轮的主要改动。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | r3 第 5.8 节第三句可被读成无条件认证 | r3 [C02] 第 5.8 节 | 成立（歧义）；反例：点 +0.1、b = 0.2、判据为严格正，范围 [−0.1, 0.3] 跨零 |
| 2 | 留出轮引用应含第 5 节第 2 条（θ 的逐窗界） | r3 第 7 节第 3 条 [C02] | 成立，r4 已加 |
| 3 | 单独的点值成功句缺“选择与 Δ 固定”的限定 | r3 第 6 节 [C02] | 成立，r4 已加 |
| 4 | 合成用例 (b) 要比的是扰动后端点与正式端点之差；(d) 另一城市的离散抽样可能使 se* 不为 0 | 设计页 r3 第 3 项 [C04] | 成立，设计页 r4 已改 |
| 5 | Wayformer 开发集至今没有任何标签读取 | 开发集访问日志（受保护路径，提交检查不打开；本轮我在设备上检索过，与 Wayformer 有关的只有 11-22 的 H5 构建一条，记为“构建，非读取”） | 据访问日志成立：第一次开发集打分还没发生 |
| 6 | 计划第 327 行列出开发集的登记步骤（访问门、F3、打分、T6、描述、基线 Δ、一次策略运行），没有限定只给正式账本打分 | 计划 v1.0 第 327 行 [C06] | 读到的文字如此；“同一次访问、不增加访问”是 r4 第 5A.1 条新登记的性质，交 Codex 复核计划其余条文有无冲突 |

## 3 加强：在同一次标签访问里给两份账本都打分（r4 第 5A 节、第 7 节第 4 条）

- **为什么能做强。** AutoBot 只能用界，是因为它的开发集标签早已读过，再给单行前向账本打分就是一次新的访问 [C05]。Wayformer 的开发集标签还没读过（第 5 项），留出集也还没接标签。所以把证书账本放进第一次登记的开发集访问、以及留出集唯一那次接标签里一起打分，不增加任何访问，就能对每个登记读数直接算出两种装批下的值。
- **论文能写的变强了。** 原来只能对九个读数说“差不超过 b、读法不变”，界越线时只能说“未能证明”。现在每个登记读数（包括界够不着的概率加权 ADE、minADE、聚类带与第二轮全部对比）都可以写“两种装批下位置相同，最大差 X mm”，或者如实写“取决于装批”。第 7 节原来推迟到 7b 之前另起修订的聚类带界，因此不再需要。
- **界保留。** 第 4、5 节作为接标签之前的事先陈述，也作为证书打分失败时的退路；第 5A.3 条另报每个观测差是否落在它的界内，这在真实数据上检验了界本身。
- **防分叉。** 第 5A.4 条：正式账本在访问之前就定为登记读数，看到两份结果后不改正式装批；不对证书账本重新拟合策略，也不做第二次策略运行 [C06]。
- **这一处超出了你 21:52 的裁定**（裁定只说批量前向加单样本证书 [C07]），所以列为待你签字定的选择。我的决定是采纳。主要风险：某个读数真的取决于装批。那是事实，照登记两种都报、正式为准，不算损失。会改变我判断的证据：如果计划或访问规则禁止在同一次访问里给第二份账本打分；我读了第 327 行与访问日志，没有看到禁止的条文；计划其余条文交 Codex 复核。被否的做法：只保留界。理由：界越线时只能说“未能证明”，而且只覆盖九个读数。

## 4 我的错

- r3 第 5.8 节第三句写成可两读。按规则这类错记 TALLY +1（措辞自身前后对照）。
- 前三轮一直在界的框架里修补，没有先问“Wayformer 的标签读过没有”。这个问题一问，最强的做法（直接测）就出来了。这是“没有先找最强构造”的错，归 result-reading-discipline 第 4 节“Design and ambition”。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM2_CL779_CODEX.md | cddeb5c7466cce25b1c3cee6ab3137b8a3c7ea69d40a0e7306a0fcd047d9dd80
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r3.md | d2dd84b50845aef1a472f3d4a63e1c4101c962769db2c5cb64597b01644d39cb
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r4.md | 00775a12217e2f8a3859477e731f55a374d7392f656ce642a5de09dbef9cd3cd
C04 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261130_r3.md | c384276396ac5643bb3334cf468c319ebbe2f0390856236bf3f2f83b6dca21c2
C05 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 36 | contains "须负责人另行批准"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "再按登记打分、T6、描述、基线 Δ、一次策略运行"
C07 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 3 | contains "Wayformer 评估照日程补充 01 改成批量前向加单样本证书"
```
