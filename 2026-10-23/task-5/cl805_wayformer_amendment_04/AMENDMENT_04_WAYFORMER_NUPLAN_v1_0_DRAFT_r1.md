# Wayformer nuPlan secondary replication plan | Amendment 04 (draft r1, not registered): slot order in the permutation control and in the noise-control inputs

Apply this amendment together with the frozen v1.0 plan from registration push 57 (SHA-256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e), Amendment 01 (SHA-256 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df), Amendment 02 (SHA-256 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c) and Amendment 03 (SHA-256 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301) [C26][C27][C28][C29]. The sections below are the complete normative delta of this amendment. Authority to access labels or run experiments follows the existing site procedures.

## 1. Facts this amendment rests on (label-free)

1. Wayformer adds a trainable agent position parameter to each agent's encoding by slot index (UniTraj `wayformer.py`, lines 64 to 67 and 130 to 131) [C01][C02]. The map position embedding is commented out (line 74) [C03]. In the ledger adapter, cache slot k takes index k+1 and index 0 is the target [C04].
2. The native writer orders the non-target agents by distance to the target at the anchor frame; agents invalid at that frame get the distance 1e10 and so come last; the nearest agents fill the slots (development writer base, lines 627 to 630) [C05][C06][C07]. The training writer has the same base digest [C08][C09]. The per-slot cache fields equal the H5 fields bit for bit [C10]. A label-free count over the full development cache found no order violation among the 2,563,170 native, deletion and replacement inputs, nor among the unperturbed native inputs of N1 and N1b [C11].
3. AutoBot's only positional encoding runs along the time axis (UniTraj `autobot.py`, lines 223 and 276) [C12][C13]; its attention across agents has no agent-index parameter. Its output therefore does not depend on the order of the agent slots, except through floating-point summation order.
4. Under the registered fixed permutation (v1.0, lines 72 and 318), the target's trajectories on four rehearsal windows of seed 20261007 moved by 0.033 m to 2.450 m with Top-1 unchanged in all 16 runs; same-input repeats differed by 0 [C14]. With the position parameter of an isolated copy reordered together with the slots, all 16 runs passed (largest difference 3.82e-6 m, Top-1 identical) [C15].

## 2. B10 permutation control

This section replaces, for Wayformer, the fixed permutation of B10 (v1.0, line 72), its numerical gate (v1.0, line 318, "置换") and the clause of Amendment 03 section 1 item 3 that keeps the fixed permutation's Top-1 requirement [C16][C17][C18]. The repeat forward (T5), the changed-batch test, the map-order control of Amendment 01 and the packing comparisons of Amendment 03 are unchanged.

1. **Synchronised permutation (gate).** For each final checkpoint, on the speed list locked before any label (v1.0, line 327): every native input, every under-filled native input and every deletion input on that list that has at least two occupied non-target slots. Orders: the four orders of the registered construction over the occupied non-target slots (their reversal and three orders drawn once with PCG64 seed 20261111) [C19]. Each order is applied to the occupied slots of the input and, in an isolated in-memory copy of the checkpoint, to the agent position parameter along the agent axis; the target index and the indices of empty slots stay in place. Pass: a six-mode first-30-frame coordinate difference of at most 1e-3 m against the unpermuted input forwarded by the original model, and identical Top-1 (the criterion of v1.0 line 318, unchanged).
2. **Isolation.** The checkpoint file digest is recorded before and after; the original model's position parameter is identical before and after; the copy's parameter has its own storage; the copy enters no ledger and no reading [N01]. The code and the order list are bound by digest before the run.
3. **Execution witness.** For every run of item 1, the same order is also applied to the input alone and forwarded by the original model. Each such run must move at least two valid agents, and its output must not equal the unpermuted output bit for bit. A run that fails the witness is an integrity hold for that checkpoint until the cause is found. No coordinate line applies to the witness.
4. **Description, not a control.** The unsynchronised differences of item 3 (largest coordinate difference and Top-1 identity per run), together with the 16 rehearsal runs, are reported as label-free description. They are not compared with any headroom, carry no threshold and are not scored. Reason: in training and in every ledger input the slots are in native order (section 1 item 2), so a reordered input lies outside the training distribution; its output change measures the model's response to an input it was never trained on, not a property of the ledger.
5. **Rank check of the full ledger.** For each seed, before its development label access, every input of the formal ledger is checked: valid non-target agents in non-decreasing native distance, computed by the native function on the stored anchor-frame coordinates in their stored precision; agents invalid at the anchor frame after every valid one; empty slots after every occupied one. Exact ties between valid agents are not violations. Any violation is an integrity hold for that seed before scoring. Counts per input type are reported.
6. **Candidate contribution.** No new reading. The registered theta4 (v1.0, line 35) already compares a replacement with the deletion of the same slot [C20].

## 3. Noise-control inputs

This section governs which inputs the Wayformer noise controls N1, N1b and N2 (v1.0, lines 261 to 280; the noise registration addendum 03, sections 1 and 2, as applied by v1.0) are read on [C21][C22][C23][C24]. Experiment definitions, amplitudes, draw counts, random streams, thresholds, sentences and the fifteen accesses are unchanged.

1. **Two versions of every perturbed input.** R(x) is the registered input of v1.0 line 276. S(x) is R(x) with its non-target slots put in native order: ascending native distance computed from the anchor-frame coordinates of R(x) by the native function in the stored precision; agents invalid at the anchor frame after every valid one; agents at equal distance in the stored precision, and agents invalid at the anchor frame, keep their order in R(x); empty slots last [N01]. All per-slot fields move together. The target, map, map mask and prediction-target index are unchanged. No agent is added or removed.
2. **Reason.** For Wayformer, S(x) is what native preprocessing gives for the perturbed positions when the set of agents in the slots is held fixed; it makes the noise controls of Wayformer and AutoBot measure the same quantity (section 1 items 1 to 3).
3. **Primary reading.** S is the primary input of N1, N1b and N2 for Wayformer at every amplitude and for every registered reading: the search reading at 0.1 m (addendum 03, section 1), the curves at every amplitude and the fixed U32 rows, the retest premise and branches at 0.1 m with the 0.01 m premise (addendum 03, section 2), H′, T′, S′ and the retention and stability table. Paper sentences come from the primary reading only.
4. **Secondary reading.** The same readings on R, with points and bands, and no sentence. When a sentence reading falls in a different branch on R than on S, the text adds, once per reading: "With the registered inputs without re-sorting, the same reading fell in the {branch} branch; the slot-order mismatch of those inputs is reported in {table}."
5. **Pairing.** S and R share every random vector, the draw order and the assignment of vectors to agents, which follows each agent's original slot. An N2 action keeps its registered key: the agent at original slot o and candidate i; its S input is S applied to its R input. For each registered mean and ratio, the paired difference (S minus R) is reported with a point and a band from the same 10,000 resamples; it is descriptive and carries no sentence.
6. **Gates.** At zero amplitude S equals R bit for bit for every input; a difference is an integrity failure. Check T also confirms that every positive-amplitude S input equals its R input permuted by the stable native order. The round trip K covers both versions. All positive-amplitude predictions of both versions are sealed by file digest before the noise-control label access.
7. **Accesses and packing.** Both versions are scored in the same registered accesses; no access is added (v1.0, line 280). Both are forwarded in the seed's formal packing (Amendment 03, section 1 item 1). Outputs may be shared between versions for a batch whose inputs are identical bit for bit, and for no other batch [N01].
8. **AutoBot.** AutoBot's registered noise readings are not recomputed. Its registered input and the S version of that input give the same output up to floating-point summation order (section 1 item 3), so its registered rows are the comparison for Wayformer's primary rows.

## 4. Disclosure of slot order and of the slot boundary

For each method and amplitude, label-free and independent of the checkpoint:

1. **Wayformer order mismatch.** The share of inputs with S not equal to R, and its window-level distribution.
2. **Boundary, both models.** N1 and N1b: among inputs of windows with L > 0, the share in which the largest valid in-slot distance after the perturbation exceeds the smallest valid distance outside the slots. N2: the outward, inward and two-sided shares and the share new relative to the unperturbed action. AutoBot uses the same definitions and the same code on its 14 slots.
3. **Where they are printed.** At 0.1 m, beside the sentence reading. At 0.3, 1 and 3 m, beside every curve point, with: "At δ = {δ} m, {w}% of Wayformer's and {a}% of AutoBot's perturbed inputs had an agent cross the slot boundary; native preprocessing would have replaced that agent by an outside agent, so on those inputs neither version equals the native input. As registered, the curve at this amplitude carries no sentence threshold."
4. **No exclusion.** No input is excluded, no agent is reselected and no threshold is placed on these shares.
5. **Values known at registration (Wayformer).** Measured on the full development cache before this amendment [C11][C25]:

| Method | Amplitude (m) | S differs from R | Boundary crossed (N2: new) |
|---|---:|---:|---:|
| N1 | 0.1 | 10.095% | 0.230% |
| N1 | 0.3 | 25.238% | 0.687% |
| N1 | 1 | 52.794% | 2.265% |
| N1 | 3 | 76.625% | 6.807% |
| N1b | 0.1 | 80.437% | 6.706% |
| N1b | 0.3 | 97.694% | 18.411% |
| N1b | 1 | 99.961% | 44.107% |
| N1b | 3 | 100.000% | 74.351% |
| N2 | 0.01 | 18.691% | 0.077% |
| N2 | 0.1 | 76.740% | 1.537% |

The AutoBot values are measured by the same code and bound before any Wayformer noise-control label access.

## 5. Timing and disclosure

Register this version before the first Wayformer noise-control forward, before any Wayformer scoring and before any Wayformer development label is read. The text discloses that the primary version was chosen after the label-free counts of section 4 item 5 were known, and that the 16 fixed-permutation rehearsal runs and the synchronised diagnostic of section 1 item 4 were seen before this amendment.

```claims
C01 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 64 | contains "self.agents_positional_embedding = nn.parameter.Parameter("
C02 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 130 | contains "agents_emb = (agents_emb + self.agents_positional_embedding"
C03 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 74 | contains "# self.map_positional_embedding"
C04 | line | T5\cl788_wayformer_ledger_stage_b\code\diagnostic_i2_r5.py | 21 | contains "return slots, [0, *[slot + 1 for slot in slots]]"
C05 | line | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 627 | contains "np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)"
C06 | line | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 629 | contains "= 1e10"
C07 | line | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 630 | contains "np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
C08 | sha | T5\cl133_dev_to_241_and_783\deploy\code\base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C09 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 71 | contains "651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7"
C10 | line | T5\cl788_wayformer_ledger_stage_b\code\project_r2.py | 115 | contains "wanted.tobytes() != rebuilt.tobytes()"
C11 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 8f835be8d61f55032efe3697f142d06c7f5599b36d4f25446ef84da5fe8821e3
C12 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\autobot\autobot.py | 223 | contains "PositionalEncoding(self.d_k, dropout=0.0, max_len=self.past)"
C13 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\autobot\autobot.py | 276 | contains "self.pos_encoder(agents_emb.reshape(T_obs, B * (num_agents), -1))"
C14 | sha | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r4_exec_01\readback_174\model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C15 | sha | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\i2.json | f0cd28c61c80facb8deff6740565158d7c3147d601843c1246d31fde84c314a9
C16 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "固定置换与改批测试每颗末轮 checkpoint 均做"
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "置换／批次翻转≤1e−3 m 且 Top-1 相同"
C18 | line | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment03\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 9 | contains "the fixed permutation control of B10"
C19 | line | T5\cl788_wayformer_ledger_stage_b\code\prechecks_r2.py | 94 | contains "return [occ[::-1], *[list(map(int, rng.permutation(occ))) for _ in range(3)]]"
C20 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 35 | contains "所选替换减删除所选 o"
C21 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C22 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 280 | contains "合计 3+3×2×2=15"
C23 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 11 | contains "在 δ=0.1 m，对每颗种子分别取 N1 的 ρ=P̄/H̄ 与 N1b 的 ρ_b=P̄_b/H̄"
C24 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 25 | contains "更大幅度的曲线及候选数对齐版均无论文句门槛"
C26 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C27 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C28 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment02\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C29 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\wayformer_amendment03\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
N01 | nocode | a procedure this amendment registers for code not yet written, not a statement about existing code
C25 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
```
