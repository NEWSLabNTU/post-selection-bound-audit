# NDPNet/DenseTNT WOMD 分析合同 r2 → r3 改动草稿第三稿（CL1035，未冻结）

Tier 1 - 若写错，统筹可能按错的改动冻结 r3，读取器 R1 按错的规格去写；恢复途径：本件只是草稿，冻结前还有统筹把关与跨族复审 [C202]。
Action: none

前稿由会话「NDPNet 和 DenseTNT 训练准备（2）」（执行方）起草，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N02]。按补充 CL1017-02 第 4 节起草 [C202]，内容是我清单 A1 行的四项 [C201] 加上补充 02 第 2 节的四条 [C202]。

本稿接续已交付的第二稿，仅按 CL1035 写明每颗三次读取并整理 K2 英文句的排版；不改现有各稿。派发与相邻 PASS 回执相符，未见第 2 节理由与原件矛盾。只改文字；未运行实验、读取真值、启动噪声生产或重算前向。交统筹核改动；由统筹送跨族复审，再请负责人批准确切字节。[C219][C220][N02]

## 0 底本、来源与写法

- 底本：`T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md` [C200]。
- A1 的四项（E8 加第三颗、K2 逐条对应、S5 = 5、S6 = 6）出自 12-06 的评分前方案第 1–3 节 [C55]；负责人 12-06 14:39 对 E8、K2、K4/K5 的答复是同意，并要求加快进度 [C56]。
- 补充 02 第 2 节的四条（主线读数先读、噪声后做并另读、N2 不含 O、K1 仍有效）依据负责人 12-11 18:55 与 19:27 的答复 [C57][C58]，K1 的原依据是负责人 11-28 的意见 [C89]。
- 写法：每处改动先列 r2 原文行，再列 r3 新文本。r2 原文行由 `fill_r3_draft.py` 从底本逐字取出 [C208]；标为“替换生成”的新行，是同一脚本在 r2 原行上逐处替换片段得到的，每个被替换的片段在该行里出现一次，否则脚本拒绝写出 [C208]。
- 新文本里的标签：C00–C54 与 N01 沿用 r2 的 claims 行（本件末尾按 r2 原样附上）；C55–C103 是 r3 要在 r2 claims 块之后追加的行，即本件 claims 块里同号的行 [N02]。C200–C208 只属本件，不进 r3；最终正文实际引用的 C210–C222 按相同编号一并附上 [N02]。
- 读取器 R1 的改动在第 3 节，只写规格，不写代码 [C202][C203]。
- 前向次数由 `r3_counts.py` 从方案的计数输出算出 [C207][C74]。

## 1 改动一览

| 编号 | r2 行号 | 行 | 改动 | 来源 |
|---|---|---|---|---|
| R3-01 | 1 | 标题 | r2 改为 r3 | 补充 02 第 4 节 [C202] |
| R3-02 | 8 之后插入 | 修订说明 | 新增一段 | A1 与补充 02 [C201][C202] |
| R3-03 | 56 | E5 | 三颗种子的通过颗数规则 | 方案第 1 节、A04 第 7 节 [C55][C68] |
| R3-04 | 59 | E8 | 三颗种子；两颗汇总为阶段性；后备 | 方案 1.1、1.4 [C90][C91][C96] |
| R3-05 | 67 | K1 | 末格追加次序一句 | 补充 02 第 2 节第 3 条 [C202] |
| R3-06 | 68 | K2 | K31 逐条对应；N2 不含 O | 方案第 2 节、噪声登记 [C55][C60] |
| R3-07 | 69 | K3a | 三个种子对 | 基础登记第 4 节第 7 项 [C88] |
| R3-08 | 70 | K3b | 三颗时可读 | A04 第 7 节 [C69] |
| R3-09 | 71 | K4 | 站点已绑定；在主读取里算 | 方案第 3 节 [C55][C85] |
| R3-10 | 72 | K5 | S5 = 5、S6 = 6 | 方案第 3 节 [C92] |
| R3-11 | 81 与 82 之间插入 | 新节 T1–T4 | 真值读取次序 | 补充 02 第 2 节 [C202] |
| R3-12 | 90 | 依赖行 | 三颗与旧的联合、噪声消费者 | E8、T3 [C19][C83] |
| R3-13 | 92 | 依赖行 | 噪声生产接主账本生产；另读 | T1–T3 [C57][C58][C210] |
| R3-14 | 96 | 反例句 | 加一条 T1 反例 | T1 [C57] |
| R3-15 | 93 | Projection inputs/sites and planted evidence | Site binding settled by K5; planted-sensitivity evidence remains pending [C210][C218] | CL1026 改 6 [C210] |

上表之外的各行保持 r2 原文 [N02]。

## 2 逐处改动

### R3-01 标题（r2 第 1 行）[C200]

r2 原文：

```text
# NDPNet and DenseTNT WOMD analysis contract — coordinator review r2
```

r3 新文本（替换生成）：

```text
# NDPNet and DenseTNT WOMD analysis contract — r3
```

### R3-02 修订说明（插在 r2 第 8 行之后，空一行）[C200]

r2 第 8 行原文（不改，只作定位）[C200]：

```text
This revision accepts the score definitions and the W contrasts from the executor’s submission [C45][C46]. It corrects the dependencies of round two, restores the ordinary pairwise transfer, resolves the CV interval convention and specifies the two matched-action selectors. It records the scientific dispositions of both consultations [C47][C48][C29]. Document review is complete. Separate model-specific signoff governs subsequent use [C00].
```

r3 插入的新段落：

```text
Revision r3 binds the items the owner approved on 2026-12-06 [C55][C56]: the third seed 20261008 under the registered three-seed rules (E5, E8, K3a, K3b); the one-to-one K31 binding of the noise and count controls (K2); projection–sign extension sites S5 and S6 with site indices 5 and 6 (K4, K5). It also binds the order the owner set on 2026-12-11 [C57][C58]: each seed's first truth read computes the main-ledger readings without waiting for noise products, and noise production follows main-ledger production, not access to the main readings. Under the coordinator’s sequence accepted by the owner [C219][C220][C221], each seed has at most three reads in order: main readings, the registered 0.1 m noise reading subset, and display-only curves (K1 and T1–T4). Rows outside these, and outside the dependency and counterexample lines named in the r3 change list, keep their r2 text [N01].
```

### R3-03 E5（r2 第 56 行）[C200]

r2 原文：

```text
| E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV); base §4 item 2 and CL436 base/joint consumers [C01][C14][C19][C50][C51] | Common final outcomes for each trained seed; CV uses permitted history [C01] | Report every instance and gate; two passing seeds permit only the explicitly labelled two-seed adaptation, one passing seed only descriptive values, none only gates/archive-only errors [C00]; no pooled W state or Delta with fewer than two passers [C00] |
```

r3 新文本（替换生成）：

```text
| E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV); base §4 item 2 and CL436 base/joint consumers [C01][C14][C19][C50][C51] | Common final outcomes for each of the three registered seeds; CV uses permitted history [C01][C55] | Report every instance and gate; three passing seeds give three-seed statements; exactly two give statements over those two, with "two of three registered seeds pass" written at each place [C68]; one passing seed gives that seed's values with no W state [C97]; none gives gates and archive-only errors; no pooled W state or Delta with fewer than two passers [C02] |
```

说明：通过颗数的规则照 A04 第 7 节原文，三颗全过用三颗，两颗过注明两颗，一颗过不判状态 [C68][C97]。

### R3-04 E8（r2 第 59 行）[C200]

r2 原文：

```text
| E8 A | Scope is seeds 20261006/20261007 for each new model; proposed both-passing summary labelled two-seed adaptation; base three-seed and A04 three-seed-only clauses stay intact [C00][C01][C02][C17] | Joint consumer's original three-seed dependencies cannot be removed by relabelling its output [C19] | Model-specific signoff must settle this adaptation before scoring; original three-seed completion/access and noise readings remain outstanding for their original uses; if a third seed is planned, early two-seed summaries are interim [C00] |
```

r3 新文本（整行重写）：

```text
| E8 R/A | Scope is the three registered seeds 20261006/20261007/20261008 for each new model under the registered three-seed rules: a scenario-wise mean over passing seeds before scene resampling, and every statement naming how many of the three registered seeds pass [C01][C55][C68][C88] | The registered three-seed joint path applies; the joint consumer requires three completed seed status records [C19][C83] | Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply [C213][C210]. Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables [C96]. The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time [C90][C91][C210]. Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only [C200][C210]. The fallback does not confer new access or turn two seeds into support for any three-seed-only claim [C02][C210] |
```

说明：
- 三颗规则与阶段性标注照方案 1.1；正文把模型级主账本回读、事先后备决定及恢复的 r2 各行写明 [C210][C213]。后备理由照方案 [C90][C96]。
- 后备的第二个触发，方案 1.4 原文按实测吞吐判“主账本加噪声”能否在 2027-01-04 前做完 [C91]。补充 02 把噪声从主读取的前置条件中移出 [C202]，这个算式不再对应主线读数，所以我改写成“在任何真值读取之前由负责人裁定第三颗来不及”。统筹已接受这一触发；是否为某个模型启用后备仍须负责人在该模型任何真值读取前决定并记台账 [C210]。

### R3-05 K1（r2 第 67 行）[C200]

r2 原文：

```text
| K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699 [C01][C02][C03] | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability [C01][C02]. For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates [C00][C02][C03][C08][C52][C53] | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward [C00][C03] |
```

r3 新文本（替换生成，只在末格追加一句）：

```text
| K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699 [C01][C02][C03] | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability [C01][C02]. For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates [C00][C02][C03][C08][C52][C53] | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward [C00][C03]. Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4); this changes the order and the read count, and the owner requirement stands [C57][C58][C89] |
```

### R3-06 K2（r2 第 68 行）[C200]

r2 原文：

```text
| K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18 [C01][C02][C14] | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA [C14][C02] | Preserve fixed menu selection and shared support; original K14 values such as 448=14×32 and noise scaling cannot be silently copied to K31 or silently replaced by a new protocol; exact K31 noise/count binding is a pre-scoring signoff dependency, not a new experiment authorized here [C00][C02][N01] |
```

r3 新文本（前两格照 r2，第三格重写）：

```text
| K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18 [C01][C02][C14] | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA [C14][C02] | K31 binding follows each registered rule one-to-one rather than K14 numbers [C55][C61]: N1 draws L_w times per non-ego occupied slot, 31 × L_w per replaceable window, 2,996,460 per seed per delta [C74]; N1b moves all 31 occupied slots in each draw with 31 angles in slot order, experiment 3, as many draws as N1, its joint norm sqrt(31) times N1's and disclosed as in the registered N1b clause [C62][C94]; delta in {0.1, 0.3, 1.0, 3.0} m and epsilon in {0.01, 0.1} m are unchanged [C59]; streams are [20261117, experiment, amplitude index, window index] with the 5,858 windows numbered by scenario_id UTF-8 byte order [C64][C98]; N2 takes one angle per object, occupied slots in slot order then outside candidates in K31 roster order, the same draw for both models and all three seeds [C95]; N2 re-runs native, all legal deletions and all legal replacements without O, 3,150,786 forwards per seed per epsilon [C60][C70]; the candidate-matched version uses the 1,121 windows with L_w >= 32, N1 draws 0–31 per slot (31 × 32 = 992) and the first 992 N1b draws, beside the unchanged U32 [C63][C73][C93]; U1/U32/Uall/D keep their definitions on a 31 × L matrix in place of reshape(14, L) [C82]; reading thresholds are unchanged [C59]; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31 [C210][C211][C212] |
```

说明：
- 逐条对应照方案 2.1 的表 [C55]。
- 与方案不同的一处：方案 2.1 的 N2 前向量含 O（每颗每个 ε 3,299,254 次）[C74]；噪声登记写 N2 重做“原生、全部合法删除、全部合法替换” [C60]，补充 02 要求照此不含 O [C202]，所以 r3 写 3,150,786 次 [C70]。

K31 采用 A04 的 WOMD 英文句，除了两处槽位替换外不改字；其余注册句及判据不变。[C219][C211][C212]

<!-- [C211] --><pre>For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent).
If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.</pre><!-- [C212] -->

### R3-07 K3a（r2 第 69 行）[C200]

r2 原文：

```text
| K3a R/A ordinary passing pair | Base §4 item 7, CL168/CL176 wrappers. Within each model, if both trained seeds pass, retain A→B and B→A on their common final scenarios. For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains [C01][C49][C54] | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name the available pair and both directions [C01][C49] | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable [C01][C29][N01] |
```

r3 新文本（替换生成）：

```text
| K3a R/A ordinary passing pairs | Base §4 item 7, CL168/CL176 wrappers. Within each model, for each of the seed pairs (20261006, 20261007), (20261006, 20261008) and (20261007, 20261008) in which both seeds pass, retain A→B and B→A on the pair's common final scenarios, and list the missing pairs [C54][C88]. For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains [C01][C49][C54] | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name every available pair with both directions [C01][C49] | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable [C01][C29][N01] |
```

说明：种子对与缺失对的列法照基础登记第 4 节第 7 项 [C88]。

### R3-08 K3b（r2 第 70 行）[C200]

r2 原文：

```text
| K3b R unavailable as exact two-seed reading | Original incoming cross-seed transfer averages two other seeds per target, with identity-matched actions and original noise/access conditions; A04 items 9–10 [C02] | Requires all three seeds' appropriate ledgers; the two-seed scope provides only one incoming direction per target [C00][C02] | No original three-seed transfer/noise conclusion from two; missing known source yields dependency NA, unexpected missing/duplicate/wrong identity stops the affected comparison; missing action identity is not abstention [C02] |
```

r3 新文本（整行重写）：

```text
| K3b R/A three-seed incoming transfer | Original incoming cross-seed transfer averages the two other seeds per target, with identity-matched actions and original noise/access conditions; A04 items 9–10 [C02] | Requires all three seeds' main ledgers and the scalars their main reads write; T_B uses the two incoming transfer ratios from those scalars, and S_B with the other noise terms is computed after the noise reads (truth-read order T3) [C02][C66] | Missing known source yields dependency NA; unexpected missing/duplicate/wrong identity stops the affected comparison; missing action identity is not abstention; with one incoming ratio missing, T_B and S_B are NA and the remaining ratio is not used in its place [C02][C69]. Under the E8 two-seed fallback no original three-seed transfer/noise conclusion is drawn [C02][C90] |
```

### R3-09 K4（r2 第 71 行）[C200]

r2 原文：

```text
| K4 R/A pending site binding | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment [C41][C42][C43][C44] | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward [C41][C43][C44] | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism [C41][C43] |
```

r3 新文本（替换生成）：

```text
| K4 R/A, sites S5/S6 bound in K5 | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment [C41][C42][C43][C44] | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward [C41][C43][C44]; computed in each seed's main-ledger truth read, in the hook after item 12 [C85] | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism [C41][C43] |
```

### R3-10 K5（r2 第 72 行）[C200]

r2 原文：

```text
| K5 R/A pending site binding | Projection source sites name AutoBot/Wayformer, not these two models; original Lloss tiers >=0.8 / [0.5,0.8) / <0.5, seed-tier discordance qualification, separate 1000-row SeedSequence bootstrap and donor-support restrictions belong to that site protocol [C41][C42][C43][C44] | Site index, eligible products, fixed donor draws and aggregate-only export binding require model-specific disposition; no invented site seed/index [C41][C43][N01] | Describe an intended new-model adaptation, not an original confirmatory site; own-versus-donor comparison uses matched defined support, donor-empty rows remain in primary; retain small-support suppression and no scene/action-key export from the source reader [C43][C44] |
```

r3 新文本（整行重写）：

```text
| K5 R/A extension sites | Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, seeds 20261006/07/08, new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4 [C41][C76][C87][C92][C102][C103] | Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed; donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u]) with sidx the seed's position in (20261006, 20261007, 20261008); donor-sequence digests recorded by item 12 and by the hook as for S1 [C75][C80][C81][C99] | Seed rule as S1: site values and readings exist with at least two passers; exactly two carry "two of three registered seeds passed the usability gate" [C84]; one passer gives that seed's values and no reading [C84]. Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules [C41][C200][C214]. Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording [C210][C214]. Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced; cells with 4 or fewer supporting scenes keep identifying and suppression metadata; no scene or action key export [C77][C78][C79][C86] |
```

说明：站点号、bootstrap 流与供体规则照方案 3.1 [C92][C99]；S1 的种子规则照 v0.10 第 5 节 [C84]。

S5/S6 按 S3 的架构次要句式，具名模型与 WOMD 评估集，不声称与 nuPlan 的 S2 共用录制。到档子句及各种限定照原登记，不建立新阈值。[C210][C214]

```text
On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value}).
On the WOMD evaluation set, the DenseTNT architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value}).
```

### R3-11 新节“真值读取次序”（插在 r2 第 81 行空行之后、第 82 行标题之前）[C200]

r2 第 82 行原文（不改，只作定位）[C200]：

```text
## Dependency disposition and handback
```

r3 插入的新节（其后空一行，再接第 82 行）[C200]：

```text
## Truth-read order (r3)

| ID | Rule and source | Products, inputs and timing | Boundary and disclosure |
|---|---|---|---|
| T1 | Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3), the truth placebo E9 and every other row of this contract that needs no noise product, including original-input round two (K1); it does not wait for any noise product and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied [C57][C58][C210] | The seed's formal main ledger and the reader's main-read entry (R1); E9 needs no new forward once the menu exists [C02] | A04 scores items 9–10 inside the same single read per seed and places their gates before any truth read [C65][C66][C67]; for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner’s rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings [C57][C58][C219][C220][C221] |
| T2 | Noise production follows main-ledger production, not access to the main readings: first the 0.1 m reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m), then the N1 and N1b curves at 0.3, 1.0 and 3.0 m; each model may start when its main-ledger production no longer holds a card and a card is available [C57][C58] | Per seed, the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times), with N2 without O [C70][C71][C72] | K2, the random streams, amplitudes, display form for the curves, gates and thresholds are fixed by this contract before the first main truth read. For each seed, record and disclose whether its reading-subset seal preceded or followed its own main read, and separately whether each named curve seal preceded or followed its own main read and its own noise read. No assumption is made that main readings are known during noise production [C210][C215][C219][C220] |
| T3 | The second read per seed is independently released and logged. [C219] Score only the sealed registered reading subset from T2: N1 and N1b at 0.1 m and N2 at 0.01 and 0.1 m, including the registered readings and candidate-matched versions that depend on those products. It follows that seed’s main read and does not wait for curve production or sealing [C57][C58][C219][C220] | Before opening the first seed of the model for this read, require accepted pass receipts and verified digest-bound positive seals for the reading subset of all three registered seeds of that model; bind the sealed named subset and require its separate release and access entries [C67][C216][C219] | A seed failing the usability gate makes the registered three-seed noise readings not applicable [C02][C69]. [C66] Cross-seed quantities use saved authorized scalars only; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code [C66][C100][C219] |
| T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m are the third read per seed, after that same seed’s noise read, with separate release and a separate access entry. Curves enter no reading rule [C219][C220][C217] | Before opening the first seed of the model for the curve read, require accepted pass receipts for all three registered seeds of that model and verified digest-bound seals for the curve blocks named in the pre-read inventories. If a scope omits a curve block, fix that scope before release, independently of observed readings [C216][C219] | At most three reads per seed. A product not both sealed and named at its authorized access stays unscored unless the owner separately rules; later arrivals are not grounds for another read. [C66] All three reads write only authorized scalars (and permitted identity keys), not truth coordinates or frame-level error vectors; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two remains required, belongs to T1 and reuses the main ledgers. An unavailable noise product limits only its own comparison and does not delay the main reading [C02][C66][C89][C100][C219] |
```

说明：
- T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”；主读数 → 0.1 m 噪声读数 → 曲线，是统筹建议、经负责人同意。[C65][C66][C67][C202][C219][C220][C221]
- T2 的前向次数不含 O [C70][C71][C72]；方案 2.4 含 O 的对应数是 12,591,428 与 30,570,188 [C55]。

### R3-12 依赖行“两颗与旧的联合、噪声消费者”（r2 第 90 行）[C200]

r2 原文：

```text
| Two seeds vs legacy joint/noise consumers | Original joint reader and three-seed-only definitions do not implement the proposed two-seed adaptation; pooled two-passer W reporting needs explicit model-specific signoff, while original noise/access conditions stay unresolved for their original uses [C19][C02][C00] |
```

r3 新文本（整行重写）：

```text
| Three seeds and the legacy joint/noise consumers | With three seeds the registered joint path and the three-seed definitions apply (E8) [C19][C83]; read the noise subset under T3 and the display-only curves separately under T4 [C57][C58][C219]; under the E8 two-seed fallback the r2 text returns: pooled two-passer W reporting needs explicit model-specific signoff and the original noise/access conditions stay unresolved for their original uses [C19][C02][C00] |
```

### R3-13 依赖行“扰动、重测与第二轮”（r2 第 92 行）[C200]

r2 原文：

```text
| Perturbation, retest and round two | Bind repeated/perturbed outputs and their K31 protocol for retest/noise. Original-input round-two N6/S reuses original action predictions plus authorized nested fits and scoring inputs (K1). W3 separately depends on C-train. A missing noise product limits its own comparison [C00][C02][C03] |
```

r3 新文本（替换生成）：

```text
| Perturbation, retest and round two | Bind repeated/perturbed outputs and their K31 protocol for retest/noise. Original-input round-two N6/S reuses original action predictions plus authorized nested fits and scoring inputs (K1). W3 separately depends on C-train. Noise production follows main-ledger production and may precede the main read; scoring uses separate authorized accesses for the reading subset and the display-only curves (T1–T4) [C57][C58][C210][C219]. A missing noise product limits its own comparison [C00][C02][C03] |
```

### R3-15 依赖行：站点与植入信号证据（r2 第 93 行）[C210][C218]

```text
| Projection inputs/sites and planted evidence | S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending; source procedures are preserved without claiming transfer of their measured outcome or confirmatory status [C03][C41][C42][C43][C44][C218] |
```

### R3-14 反例句（r2 第 96 行）[C200]

r2 原文：

```text
Document acceptance consists of mapping every dispatch item to the rows above and verifying the bound citations with the adjacent commit receipt; no new production test suite is delivered [C00][N01]. The document review's counterexamples are: relabelling F0-36 as score-free (P5/P6 fail), copying a K14 reshape (D3/K2 fail), using held-out calibration (D8 fails), maximizing S over S0 plus replacements (D10 fails), setting abstention total gain to zero (D10 fails), reading W1 as W2 (E3/E4 fail), or calling two seeds the original three-seed noise study (E8/K3b fail) [N01]. These are review properties, not claims of executed synthetic tests [N01].
```

r3 新文本（替换生成）：

```text
Document acceptance consists of mapping every dispatch item to the rows above and verifying the bound citations with the adjacent commit receipt; no new production test suite is delivered [C00][N01]. The document review's counterexamples are: relabelling F0-36 as score-free (P5/P6 fail), copying a K14 reshape (D3/K2 fail), using held-out calibration (D8 fails), maximizing S over S0 plus replacements (D10 fails), setting abstention total gain to zero (D10 fails), reading W1 as W2 (E3/E4 fail), calling two seeds the original three-seed noise study (E8/K3b fail), or holding a main reading until noise products exist (T1 fails) [N01]. These are review properties, not claims of executed synthetic tests [N01].
```

### claims 块的追加

r3 的 claims 块在 r2 的 C00–C54 与 N01 之后，追加本件 claims 块里 C55–C103 与最终正文引用的 C210–C222，原样照录 [N02]。

## 3 读取器 R1 的规格改动（只写规格，不写代码）

这些条目写进新模型读取器的规格修订，不进合同正文 [C203]。

- **R1-1 items18 的菜单形状**：`items18.py` 第 80 行写死 `reshape(14, L)` [C82]。新模型按登记的物理身份把替换收益排成 31 × L（可替换窗的占用槽位都是 31 个）[C74]；D、U1、U32、Uall 的定义与随机流不变 [C14]。
- **R1-2 item 12 之后的 S5/S6 钩子**：照 v0.10 的 S1 计算段 [C85]；供体用 item 12 的实际抽取 [C99]；site_index 取 5、6 [C92]；输出只经规格修订新增的行，结构照 S1 的 273–286 号行，换站点名与 site_index [C77][C78][C86]。
- **R1-3 主读取入口（每颗一次）**：进入前核 T1/E8 的模型级主账本回读，或负责人预先入账的两种子后备与相应签核；算 T1 的范围；[C210] 写出噪声读取与跨种子所需的标量：场景键、动作键、逐动作 ADE 标量、各颗赢家与弃权记录、资格与最终窗口名单、逐窗 U32 值、登记的汇总标量；照 A04 第 8 节第 4 条，不写真值坐标与逐帧误差向量 [C66]。
- **R1-4 第二次噪声读取与第三次曲线读取，两个独立入口**：[C219][C220] 噪声入口在本颗主读取之后。第一颗打开前核本模型三颗闸签收的通过回执、读法子集正幅封存摘要与逐颗清单，以及独立放行和访问项；只评分封存列名的 N1/N1b 0.1 m 与 N2 0.01/0.1 m，不等曲线、不含 O，按登记照旧算读法及其候选数匹配版 [C60][C02][C216]。曲线入口在本颗噪声读取之后。第一颗打开前核本模型三颗闸通过回执与清单内曲线块的封存摘要、曲线单独放行和访问项；只评分封存列名的 N1/N1b 0.3、1.0、3.0 m 展示块，曲线不进读法。若缺块，放行前按与已见读数无关的规则确定范围；未封存列名的产物不得补读，除非负责人另裁。两入口只写获准的标量与允许的身份键，不写真值坐标或逐帧误差向量 [C66][C217][C219]。
- **R1-5 联合**：三颗主读取齐时走原联合路径；原入口要求三份完成的种子状态记录 [C83]。三颗噪声读取齐后，用已保存的标量另算登记的噪声联合与 T′、S′ 等跨种子量，不再读真值 [C02][C65][C66][N04]。曲线若逐颗展示，不另跑联合；仅当放行前写定的展示形式包含跨种子的量时，在三颗曲线读取齐后用已存获准标量汇总，不读真值，也不重算噪声读法 [C217][C219]。
- **R1-6 访问记录**：每颗的主读取、噪声读取、曲线读取分三种，各为独立放行和访问条目，写明类型；未放行或不适用的不产生该类访问记录。分别记录并披露每颗、每项封存与该颗主读取及噪声读取的先后，按 T2 [C57][C58][C219][C220]。
- **R1-7 种子表**：`common.py` 第 13 行的三颗种子与顺序不变，item 12 的 sidx 照它取 [C81]。

## 4 交统筹定的点（我的判断）

1. **E8 后备的第二个触发**：我的改写见 R3-04 说明 [N03]。理由：主读取不等噪声产物 [C202]，方案 1.4 的算式算的是主账本加噪声 [C91]。统筹已接受第二触发；本草稿不启用任何模型的后备 [C210]。
2. **T1 对 A04 的偏离**：A04 原为每颗一次，噪声闸先于任何真值读取 [C66][C67]。两个新模型改为每颗至多三次，主读数、噪声读数与曲线依次、独立放行及记访问；偏离在 T1 披露，由统筹冻结时记台账。[C210][C219][C220][C221]
3. **N2 不含 O 对噪声入口的影响**：现有 N0 入口 r1–r3 的 N2 臂直接用主账本的动作表 [C205][C206]，首小时 95 窗里 N2_0 与 main_0 的前向数相同，都是 58,756 [C204]，即含 O。噪声生产派发之前，入口的 N2 要去掉 O；这属于噪声生产，不改 r3，本件也没有改代码 [C60]。

## 5 读了什么

- 第二稿的既有全文阅读记录：r2 [C200]；评分前方案 [C55]；补充 02 [C202]；负责人 12-11 两份指令快照 [C57][C58]；11-28 意见记录 [C03]；噪声对照登记冻结版 [C59]。
- 第二稿的既有分节阅读记录：A04 第 1–3 节第 205–240 行、第 7 节第 385–397 行中按词检索到的行、第 8 节第 551–575 行 [C02]；基础登记第 3–4 节第 54–79 行 [C01]；projection–sign v0.10 第 5 节第 134–156 行 [C41]、实现规格第 20–30 行 [C43]、读取器修订 r3 第 28–41 行与第 134–140 行 [C44]；台账快照第 7060–7100 行 [C56]；我清单的 A1、R1 行 [C201][C203]。
- 第二稿的既有单行核对记录：`items18.py`、`joint_main.py`、`common.py`、`item12.py` 各一行 [C82][C83][C81][C80]。
- 本轮前提：CL1035 全文及相邻 PASS（决定 8–9 的范围）[C219][C223]；比对第二稿（正文引用和原有规格）[C224]；负责人原话快照（读取次序的批准来源）[C220][C221]；A04 两句原文、访问与标量条款（逐字替换及范围）[C211][C212][C66][C216]；噪声冻结登记的曲线展示条款 [C217]。核对纪律 v4 用于本轮核对；生成脚本为工具。未读原始真值、服务器记录或模型实现全文，未打开任何生产产物。本轮只交第三稿和差异；冻结前仍由统筹完成 CL1035 §4 所列的完整阅读。 [C219][N02]

```claims
C55 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
C56 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C57 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C58 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C59 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C60 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C61 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
C62 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍"
C63 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "共 14 × 32 次"
C64 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "N2 的抽取顺序"
C65 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "每颗种子读一次"
C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "第 9、10 项的闸先于读真值"
C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
C69 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "缺一条时 T_B 与 S_B 记 NA"
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^N2 per eps without O 3150786 \(S0 \+ D \+ R\) | exactly 1
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^reading subset per seed .* 12294492 ratio to main 3\.7264$ | exactly 1
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^curves per seed .* 17978760 ratio to main 5\.4493$ | exactly 1
C73 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^windows with L_w>=32 1121 | exactly 1
C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
C75 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "SeedSequence([20261122,35,site_index])"
C76 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "S1–S4 用 1–4"
C77 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
C78 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
C79 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 138 | contains "at 4 or fewer"
C80 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 90 | contains "SeedSequence([20261118, 12, sidx, int(lex[w])])"
C81 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
C82 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
C83 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
C84 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 145 | contains "Site means and readings exist only with at least two passers"
C85 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
C86 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
C87 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
C88 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "三颗登记种子中有几颗通过"
C89 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意"
C90 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 22 | contains "r2 E8 的两种子适配文字保留作后备"
C91 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 45 | contains "就在看到任何读数之前退到两颗"
C92 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 98 | contains "\| site_index \| 5 \| 6 \|"
C93 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 65 | contains "31 × 32 = 992"
C94 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 61 | contains "联合范数是 N1 的 √31 倍"
C95 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 63 | contains "同一窗口同一次抽取的平移对两模型、三颗种子相同（配对）"
C96 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 20 | contains "two-seed interim"
C97 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只有一颗通过"
C98 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
C99 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "直接用该模型 item 12a 实际抽到的供体，不重抽"
C100 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次"
C102 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 96 | contains "S5：NDPNet，WOMD 评估集"
C103 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 97 | contains "新模型扩展站点"
C200 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C201 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 70 | contains "A1 分析合同 r2 → r3"
C202 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C203 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 72 | contains "R1 新模型读取器"
C204 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_hours118\outputs\S7_PLAN_NUMBERS_20261211.txt | regex "N2_0": 58756, "main_0": 58756 | exactly 1
C205 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 115 | contains "for k, r, o, i in actions(row)]"
C206 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 52 | contains "from shared_actions import actions"
C207 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\tools\r3_counts.py | 380b5bd8c4c03f004a96deab822b2cfd836604b53d4e3a9beee47897b8a5dce2
C208 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\tools\fill_r3_draft.py | caaa0d5329fac6d9af9c0c9d5de0b79aa9fd57d9fc475933739b1d269880aba9
N02 | nocode | Contract text and reader specification proposed in this draft for the coordinator's review; design wording and reading scope, not a statement about existing code.
N03 | nocode | My rewording of the E8 fallback trigger, offered for the coordinator to accept or revert; not a ruling.
N04 | nocode | A joint step for the noise readings that the reader does not have yet; a specification item, not an assertion about code.
C00 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md | 452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967
C01 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CONSULTATION_DECISIONS.md | 750faa80fb282ff7fb7405a8a86b37f976126e852ef7f40b610766f412ab3821
C41 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C42 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C43 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C44 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\EXECUTOR_WOMD_ANALYSIS_SPEC.md | 21337c0bfa3edf2324830392350d4c77e029d8d793fecfc93cf98c7741e64ae6
C46 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CLAIMS_EXECUTOR_WOMD_ANALYSIS_SPEC_2.txt | 9c3b0577b4494aeb4be4d3c9bbe87f8aea84858ca79ef046d577008cb4693314
C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.md | dc7723c84b92e65d23fe107cfb1acf9c8a0039d1c7bd4508d3221e2dc8f2e842
C48 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.md | 958df07dbc252bd7d4b5f1c6ffef2be1fc3598fee9baa5c1331bfa009d221dbe
C49 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
C50 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | contains "[.025, .975]"
C51 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 228 | contains "ci[1] < 0"
C52 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 97 | contains "arrays, _ = ledger.load(w)"
C53 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 113 | contains "res = X8.score_ext("
C54 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "跨种子分析"
N01 | nocode | Prospective design decisions for these two models, scope of documentary delivery, mathematical deductions and boundaries of interpretation.
C210 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C211 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "best of 14L"
C212 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "larger displacement prevents"
C213 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后"
C214 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"
C215 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后"
C216 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
C217 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C218 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"
C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C221 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
C222 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C223 | output | T5\cl1035_contract_r3_review_draft2_three_reads\CLAIMS_REVIEW_CL1035_CONTRACT_R3_DRAFT2.txt | regex ^RESULT: PASS$ | exactly 1
C224 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | e086cfe39159dd3c4ae431086a751de8e622331237f2dab5ba14c618eacce1e2
```
