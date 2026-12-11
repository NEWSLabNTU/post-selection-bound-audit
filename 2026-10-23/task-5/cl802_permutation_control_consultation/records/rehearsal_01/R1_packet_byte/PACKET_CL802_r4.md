# Consultation packet CL802: replacing the fixed-permutation control for Wayformer

Tier 1 - if the packet is incomplete or leading, the two answers cannot be used and the round is repeated; recovered by a corrected packet under a new name.
Action: none
Written 2026-11-30 13:51 by the CL779 reviewer session (skills release `T5\cl635_skills_release_active`). Two answerers receive this same file: Codex and Fable. The reviewer's own judgement was sealed before this packet was written; its digest is held by the project owner and is not part of the packet.

## 0 How to answer

Answer the two questions of section 6, in English, in about 800 words in total. For each judgement name the fact label it rests on (F1–F10), or mark it as general knowledge or as speculation. End with a list of facts you needed and did not find here, and, separately, any sentence of this packet you consider wrong or leading. Do not write code or registration text.

## 1 Study context

The study audits post-hoc agent selection for trajectory prediction under a fixed input budget. A trained model sees the prediction target plus 31 surrounding agents ("slots"). For every development window a label-free ledger stores the model's outputs for: the native input S0; one deletion per occupied non-target slot; and one replacement per (occupied slot, outside candidate) pair, where L is the number of agents outside the 31 slots, so a full window has 31L replacements [F7][F8]. After a registered access, each action's gain D is the reduction of the target's prediction error relative to S0, and the window's replacement oracle is H = max(0, max D) [F9]. The models are AutoBot (done), Wayformer (this question) and MTR (later). No development label has been read for Wayformer; Wayformer scoring waits for a signed amendment that settles this question.

## 2 Facts about the model and the input layout

- **F1 (Wayformer source).** The UniTraj `wayformer.py` bound to our training defines a trainable per-index agent position parameter and adds it to each agent's encoding by slot index [C01][C02][C03]. The copy quoted here equals the bound file byte for byte after line-ending normalisation; the server's read-back of the bound file gives the same digest [C06]:

```python
# wayformer.py lines 64-67
        self.agents_positional_embedding = nn.parameter.Parameter(
            torch.zeros((1, 1, (self._M + 1), self.d_k)),
            requires_grad=True
        )
# wayformer.py lines 130-131
        agents_emb = (agents_emb + self.agents_positional_embedding[:, :,
                                   :num_agents] + self.temporal_positional_embedding).view(B, -1, self.d_k)
```

- **F2 (slot order at input build).** The UniTraj dataset code orders surrounding agents by distance to the centre object at the last observed frame; agents invalid at that frame get distance 1e10 and so rank last; the nearest `max_num_agents` agents fill the slots, 32 in our read configuration [C04][C05][C20]:

```python
# base_dataset.py lines 618-622
        max_num_agents = self.config['max_num_agents']
        object_dist_to_center = np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)

        object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10
        topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]
```

  The copy quoted is the upstream file; the copy bound on our server is a patched version whose same lines (623–624 there) read identically [C06].
- **F3 (index mapping in our adapter).** The position parameter has 33 entries; index 0 is the ego the model prepends, and cache slot k (k = 0…31) takes index k+1 [C07].

## 3 Registered rules

- **F4 (plan line 71, original and translation).** original text below, one sentence per line; the bracketed tags at line ends are added by the reviewer and are not part of the plan [C08].

  > | B10 不变量与 T6 | A:367–383；V:59–64 | 改 [C08]。
  > 各末轮 checkpoint 单做 T1–T5，计分后解释前做 T6 [C08]。
  > 同输入对照失败停止归因；可重现的 T3 填充差报告受影响结果，仍可打分 [C08]。
  > T5、置换或改批超差先调查后解释 [C08]。
  > | 是 | [C08]。

  Translation: "B10 invariants and T6: each final checkpoint alone does T1–T5; T6 after scoring, before interpretation. A failed same-input control stops attribution; a reproducible T3 padding difference reports the affected results and may still be scored. T5, permutation or re-batching beyond tolerance: investigate first, then interpret." [C08]
- **F5 (plan line 72).** original text below, one sentence per line; the bracketed tags at line ends are added by the reviewer and are not part of the plan [C09].

  > | B10 写回与地图并列 | A:367–386；V:59–63 | 改 [C09]。
  > 31 槽压紧／原位写回、固定置换分别绑定 [C09]。
  > 403 条记录的新旧地图顺序对照仅用种子 2（20261007）做一次 [C09]。
  > 〔A:97,373–385〕按审查方提出的分工，CL137 写回只用种子 2，比较已绑定测速名单上的全部替换 [C09]。
  > 固定置换与改批测试每颗末轮 checkpoint 均做；T3 补查全部未满槽 S0 及名单上全部删除 [C09]。
  > 31 槽输入及名单均在无标签期限绑定 [C09]。
  > 〔A:97–99,369–385；WFReview:202〕 | 是 | [C09]。

  Translation: "B10 write-back and map ordering: 31-slot compact / in-place write-back and the fixed permutation are bound separately. The old-vs-new map-order comparison on 403 records is done once, seed 2 (20261007). By the reviewer's division of labour, CL137 write-back uses seed 2 and compares all replacements on the bound speed list. The fixed permutation and re-batching tests are done on every final checkpoint; T3 additionally checks every under-filled S0 and every deletion on the list. The 31-slot inputs and lists are bound before any label." [C09]
- **F6 (plan line 318).** original text below, one sentence per line; the bracketed tags at line ends are added by the reviewer and are not part of the plan [C10].

  > | 数值门与名义带 | T5 重复前向轨迹≤1e−5 m、分差≤1e−6、Top-1 相同；置换／批次翻转≤1e−3 m 且 Top-1 相同 [C10]。
  > 评估 highest、确定性 [C10]。
  > 概率加权用存储概率，和偏离 1 超过 1e−6 即停 [C10]。
  > nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0 [C10]。
  > 各读数保留其登记水平与单位 [C10]。
  > | 规则固定；本模型重新验收，不以另一模型通过替代 [C10]。
  > A:79–81,133–143；A1:27；X:122 [C10]。
  > | [C10]。

  Translation: "Numerical gates: T5 repeated forward, trajectory ≤ 1e-5 m, score difference ≤ 1e-6, identical Top-1; permutation / batch flip ≤ 1e-3 m and identical Top-1. ... Rule fixed; this model is re-accepted, another model's pass is not substituted." [C10]

## 4 Facts about the actions

- **F7 (compaction).** A deletion removes slot s, shifts the later slots up by one and leaves the last slot empty; a replacement does the same and writes the outside candidate into the last slot [C11]. Candidates are the agents ranked beyond the 31 slots by the rule in F2.
- **F8 (rehearsal, four windows, seed 20261007).** All four windows have 31 occupied non-target slots. The rank-order check (I3) examined every native input, every candidate, every deletion input and every replacement input of the four windows against anchor-frame distance [C12]:

| window | native inputs | candidates | deletions | replacements | violations |
|---|---|---|---|---|---|
| 1 | 1 | 104 | 31 | 3224 | 0 |
| 2 | 1 | 22 | 31 | 682 | 0 |
| 3 | 1 | 54 | 31 | 1674 | 0 |
| 4 | 1 | 59 | 31 | 1829 | 0 |

- **F9 (oracle and noise controls registered for Wayformer).** H = max(0, max D) over the window's replacements [C13]. The registered noise controls [C14][C15][C16]: N1 translates one occupied non-ego object's history by δ = 0.1 / 0.3 / 1.0 / 3.0 m, L draws per occupied slot, 31L draws per window; N1b translates all 31 objects at once in independent directions, the same 31L draws per window, so that the search count matches the replacement search; N2 re-tests with ε = 0.01 / 0.1 m perturbations of every object and re-runs every native, deletion and replacement action. Generation rule: shift the valid history xy, `obj_trajs_pos` xy and `obj_trajs_last_pos` xy of the designated objects; masks, map, map mask, target index, ego, invalid frames and the remaining fields keep their original values [C21].

## 5 Results so far (label-free)

- **F10a (registered fixed permutation, 16 runs).** Four windows × four fixed orders (the reversal of slots 1–31 and three orders drawn once with PCG64 seed 20261111) [C17]. Same-input repeats differed by 0 in all four windows [C18]. Maximum target-trajectory coordinate difference in metres as computed by the registered control, and Top-1 per run [C18][C22]:

| window | occupied slots | L | actions | order | max xy diff (m) | Top-1 identical | passes ≤1e-3 m |
|---|---|---|---|---|---|---|---|
| 1 | 31 | 104 | 3256 | reversal | 2.4503 | True | False |
| 1 | 31 | 104 | 3256 | drawn #1 | 0.5926 | True | False |
| 1 | 31 | 104 | 3256 | drawn #2 | 2.0917 | True | False |
| 1 | 31 | 104 | 3256 | drawn #3 | 0.3033 | True | False |
| 1 | | | | same-input repeat | 0.0000 | True | |
| 2 | 31 | 22 | 714 | reversal | 0.2558 | True | False |
| 2 | 31 | 22 | 714 | drawn #1 | 0.1889 | True | False |
| 2 | 31 | 22 | 714 | drawn #2 | 0.1916 | True | False |
| 2 | 31 | 22 | 714 | drawn #3 | 0.1916 | True | False |
| 2 | | | | same-input repeat | 0.0000 | True | |
| 3 | 31 | 54 | 1706 | reversal | 0.4581 | True | False |
| 3 | 31 | 54 | 1706 | drawn #1 | 0.0508 | True | False |
| 3 | 31 | 54 | 1706 | drawn #2 | 0.3840 | True | False |
| 3 | 31 | 54 | 1706 | drawn #3 | 0.2388 | True | False |
| 3 | | | | same-input repeat | 0.0000 | True | |
| 4 | 31 | 59 | 1861 | reversal | 0.1493 | True | False |
| 4 | 31 | 59 | 1861 | drawn #1 | 0.2307 | True | False |
| 4 | 31 | 59 | 1861 | drawn #2 | 0.0334 | True | False |
| 4 | 31 | 59 | 1861 | drawn #3 | 0.0613 | True | False |
| 4 | | | | same-input repeat | 0.0000 | True | |

- **F10b (embedding-synchronised permutation, diagnostic).** An in-memory copy of the same checkpoint had its position parameter reordered along the agent axis by the same order as the inputs; the original model was left unchanged and the copy entered no ledger [C07][C19]. Result: 16 of 16 runs pass; maximum coordinate difference 3.820e-06 m; Top-1 identical in 16 of 16.
- **F10c (rank order of all actions).** As in F8: zero violations among all inputs examined [C12].

## 6 The two options, as proposed, and the two questions

**Option 1.** Replace the fixed-permutation control by the embedding-synchronised permutation equivalence control, and add a "reorder-only" null control (reorder the slots, change no content) whose achievable gain is reported beside the registered noise controls. Its proposer's reason: a referee will ask how much of Wayformer's headroom comes merely from changing the order of the inputs; quantify it beside the noise controls rather than explain it afterwards. As proposed, option 1 does not yet fix how many reorderings are drawn per window or how they are drawn.

**Option 2.** Replace the fixed-permutation control by the embedding-synchronised permutation equivalence control, and add a rank-consistency check on every action in the full ledger; no null control. Its proposer's reasons: in training the slots are always distance-sorted, so a reordered input is outside the training distribution; the "gain" it measures is the model's sensitivity to such unfamiliar inputs, not numerical noise; and its sample count does not match the action count.

**Question 1.** Is the embedding-synchronised permutation equivalence control sufficient to replace the registered fixed-permutation control (F4–F6) for Wayformer?

**Question 2.** Does the "reorder-only" null control still carry interpretive value for this study?

```claims
C01 | sha | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py | 3946d8af8fe0c62db21408b8c09777f84224d0925993d3cd80df8653df0789d7
C02 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py | 64 | contains "self.agents_positional_embedding = nn.parameter.Parameter("
C03 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/wayformer/wayformer.py | 130 | contains "agents_emb = (agents_emb + self.agents_positional_embedding"
C04 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py | 621 | contains "= 1e10"
C05 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py | 622 | contains "np.argsort(object_dist_to_center"
C06 | sha | cl471_wayformer_training/remote/ssh142_log/0176_10.2.15.142/stdout.txt | 25eae52d2fc1c6f6f1403728a7fc856eb627d5455832a36580a4e2460d165f21
C07 | line | cl788_wayformer_ledger_stage_b/code/diagnostic_i2_r5.py | 21 | contains "return slots, [0, *[slot + 1 for slot in slots]]"
C08 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "T5、置换或改批超差先调查后解释"
C09 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "固定置换与改批测试每颗末轮 checkpoint 均做"
C10 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "置换／批次翻转≤1e−3 m 且 Top-1 相同"
C11 | line | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 194 | contains "dst[-1] = window.candidates[name][action.candidate] if swapped else 0"
C12 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C13 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 43 | contains "H=max(0,max D)"
C14 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 261 | contains "每窗 31L 次；δ=0.1/0.3/1.0/3.0 m"
C15 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 262 | contains "与单对象保留同一搜索次数"
C16 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 265 | contains "重走全部原生、删除、替换"
C17 | line | cl788_wayformer_ledger_stage_b/code/prechecks_r2.py | 94 | contains "return [occ[::-1], *[list(map(int, rng.permutation(occ))) for _ in range(3)]]"
C18 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C19 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/i2.json | f0cd28c61c80facb8deff6740565158d7c3147d601843c1246d31fde84c314a9
C20 | line | cl788_wayformer_ledger_stage_b/code/project_r2.py | 131 | contains "(21, 32, 0)"
C21 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C22 | line | cl471_wayformer_training/cl787_stage_a/wfledger/preflight.py | 74 | contains "delta = original[0]"
```