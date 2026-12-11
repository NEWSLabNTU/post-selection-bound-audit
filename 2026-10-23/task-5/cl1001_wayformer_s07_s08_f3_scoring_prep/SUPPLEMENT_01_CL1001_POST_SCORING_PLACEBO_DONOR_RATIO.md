# CL1001 supplement 01 | after the first-round scoring: the Wayformer nuPlan dev stand-in-future ratio (truth placebo donor ratio), exploratory, no new forward

Tier 1 - if this is wrong, an exploratory ratio is built differently from AutoBot's, a seed's development result is opened before the Δ_WF lock, or a development access is spent outside a signed document; recovered by: everything here runs on synthetic targets in a new 241 root, no development target and no access-log entry is touched, and the real run needs the owner's signature on a document that I gate first [N01].
Action: run [cl240_core.py 00ddbf73… C01] (ported into a Wayformer placebo module; synthetic targets alone)
- Recipient: the CL1001 executor session, through the owner [N02].
- Inputs: the owner's request [C02][C03]; dispatch CL1001 [C04]; the AutoBot construction, CL240's frozen core as reused unchanged by CL243 [C01][C05]; the ledger's H4 entry [C06].
- Write targets: one new 241 root and this folder on the PC (access block). Downstream use: I gate the module, the rehearsal and the unsigned document; the owner signs; the three real accesses then run after the Δ_WF lock. Possible spend: CPU on 241; no GPU, no forward, no label, no truth or sealed read in this supplement [N01].

Written 2026-12-07 13:18, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active` [C07], reviewer tools v6 r3.

## 0 What is settled

1. The owner agrees to add, after the Wayformer nuPlan first-round scoring, the dev stand-in-future ratio (truth placebo donor ratio), with no new forward, labelled exploratory, by the same algorithm as AutoBot's nuPlan dev set [C02]. The owner asks me to schedule it after scoring and hand it to the executor session concerned [C03].
2. Placement, my reading: the real run comes after the Δ_WF lock run. Seed 06's real scoring outputs stay unopened until the lock run reads them, and no formal ACTIONS or WINDOWS file is opened before it [C08][C09]. The ratio feeds neither Δ_WF nor any policy gain [N01].
3. Why it matters: H4 says hindsight headroom does not measure decision-time value and has to be read against placebo truth; CL240 found that AutoBot keeps 78% of its swap headroom with donor errors (ρ 0.776) [C06]. This item asks the same question of the second predictor. The donor shares the window's speed-tier bias, so H̄ − H̄′ is not a clean null [C06][N01].
4. AutoBot's driver and placebo specification sit in a folder whose name the owner's folder rule closes; I did not open them, and you do not open them either. The window-level construction is bound to the core file below, which CL243 recorded as CL240's frozen file reused unchanged [C05][N01].

## 1 Order of work

1. P1 to P6 of the dispatch come first; this work never delays them [N02].
2. Prepare now, in their gaps (P7 to P9 below), on 241 CPU under the dispatch's resource rules [C10][N02].
3. Real run: after my one-line release of the lock run and its receipt, and after the owner signs the P9 document. One access per seed, 06, 07, 08, serially on the shared development access log [N02].

## 2 Properties

For each property, write the check, one case that passes and one single-field case that the check refuses [N04]; record the plan rows and their digest before the first run [N02].

**P7 Same window-level construction as AutoBot.** For every window of a seed's formal ledger:
- J and the gain D(a) = J(S0) − J(a) in mm on the Top-1 trajectory, as in the core [C11][C12]. Frames, coordinates and the Top-1 rule are the registered Wayformer scoring's; where they differ from the core's constants, the scoring governs and you report the difference [N02].
- Swap headroom H = max(0, max over replacement actions of D); deletion headroom over deletion actions when the window has a swap candidate, as in the core [C13]. The two action sets are the ledger's replacement and deletion actions as the registered scoring defines them [N02].
- Donor pool: same speed tier (cut points 0.5 and 5.0 m/s on the ego speed at t0), another vehicle-day, J(S0) > 0, the 20 nearest by (J(S0), window_id) rank [C14][C15].
- Twenty draws per window from the stream SeedSequence([20261117, 31, seed number, window number]) [C16][C17][C18]. Seed number is the seed integer; window number is a fixed per-window integer taken from the formal ledger's window order, written into the plan before the first run [N02].
- Donor error fields scaled to the window's J(S0); H′ is the mean over the twenty draws of the window's headroom with truth y0 − e′ [C19][C20].
- A window with an empty pool has no H′; count it and leave it out of every ratio [C21][N02].
Check: a port test that runs the core file itself and your module on the same constructed windows, and finds H, H′, deletion H and deletion H′ equal bit for bit [N02]. Refused: a donor from the same vehicle-day admitted; the scaling left out; a pool of 19 [N04].

**P8 Synthetic rehearsal.** On 241, CPU, synthetic targets read the way the P4 rehearsals read them, over the full formal ledgers of all three seeds: seed 06's full paired rehearsal root and the 07 and 08 P4 roots [C22][N02]. Deliver per seed the window count, pool-size quantiles, empty-pool count, the largest relative deviation of the donor scale, the largest identity-check deviation (e′ = e gives back D, core lines 186-188), and the outputs listed in P9 item 3 [C23][N02]. Refused: the module pointed at the real development H5 root; it refuses before opening anything [N04].

**P9 Unsigned document, for after the lock.** One document, three sections, one per seed, built like your F3 and scoring documents [C24][N02]:
1. A purpose-specific unlock draft and a log transaction of its own for each seed, through the registered access code. If that code admits no third purpose, report it at step 1 and propose a form in the document; do not change the access code [N02].
2. Before any placebo quantity, in the same process right after the truth read: an anchor of each window's J(S0) against the registered scoring's native S0 Top-1 ADE, relative difference at most 1e-9 with NA positions equal; on a miss, stop and compute nothing more [N02]. The anchor reads the real scoring outputs, which the lock run has already read [C09][N01].
3. Outputs, each file marked exploratory: per seed, H̄ and H̄′ for swaps and for deletions, each as the simple window mean and as the registered day-equal mean (window, recording, vehicle-day, equal day weight) [C25]; ρ = H̄′ ÷ H̄ and H̄ − H̄′ for each. Across seeds: the ratio of the three-seed means and the mean of the three per-seed ratios, for both aggregations [N02]. Which form CL240 used sits in the closed folder; reporting both covers it [N01].
4. Truth and e stay in 241 memory and are never written; per-window rows stay in the 241 run root; aggregates alone come to the PC [C26][N02].
5. Status UNSIGNED / HOLD; it comes to me first [N02].

## 3 Step 0 and step 1

Step 0: the CLAIMS receipt beside this file ends in RESULT: PASS and records the digest of the bytes you received; name any file that contradicts a reason in sections 0 to 2, and stop on a contradiction backed by a file [N02].
Step 1, read-only, reported together with your next delivery: where the ledger carries ego speed at t0 and vehicle-day per window, and their producer; whether the formal ledgers carry every action's trajectories and mode probabilities; whether the registered access code admits a third purpose; df for the new root [N02].

## 4 Stop items

- The port test finds any difference from the core file [N02].
- A refused case passes [N02].
- Any step would open a development H5 or a real scoring output before the lock run [N02].
- Work that needs a write outside the access block [N02].

```access
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep
WRITE  | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\*
READ   | pc  | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch
READ   | pc  | T5\wayformer_posttraining_ports
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py   # the 241 wrapper, executed on the PC
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
NOWRITE | pc | T5\cl149_seed2_usability_gate   # the shared development access log; no entry in this supplement
READ   | 241 | /home/thsxw/cl812_s06_rehearsal_01
READ   | 241 | /home/thsxw/cl812_s07_rehearsal_01
READ   | 241 | /home/thsxw/cl812_s08_rehearsal_01
WRITE  | 241 | /home/thsxw/cl1001_placebo_rehearsal_01
RUN    | 241 | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py   # imported by the port test and the placebo module; synthetic targets
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5
FORBID | 241 | /home/thsxw/cl812_s06_production_01/real_f3_06_01
FORBID | 241 | /home/thsxw/cl812_s06_production_01/real_score_06_01
```

```claims
C01 | exec | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C02 | line | T5\cl807_wayformer_noise_production\OWNER_REQUEST_S07_R2_GATE_AND_PLACEBO_RATIO_20261207_REVIEWER_COPY.txt | 7 | contains "加一项开发集替身未来比例（真值安慰剂供体比值），不需要新前向，标探索性，算法与 AutoBot nuPlan 开发集相同"
C03 | line | T5\cl807_wayformer_noise_production\OWNER_REQUEST_S07_R2_GATE_AND_PLACEBO_RATIO_20261207_REVIEWER_COPY.txt | 8 | contains "请排进打分之后的步骤，交给相应的执行会话"
C04 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C05 | line | T5\cl243_stratum_prior_lower_bound\CODE_FREEZE_CL243.md | 7 | contains "CL240 冻结文件原样复用"
C06 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261207_H4_CL240_PLACEBO.txt | 6 | contains "仍得到 H̄ 的 78%（ρ 0.776）"
C07 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C08 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 16 | contains "Its real scoring and F3 outputs stay unopened until the real lock run reads them"
C09 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 59 | contains "nobody opens a formal ACTIONS or WINDOWS file of any seed before it"
C10 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 63 | contains "under nice 15 and ionice best-effort level 7"
C11 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 51 | contains "return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES"
C12 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 61 | contains "return J[:, s0:s0 + 1] - J"
C13 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 90 | contains "Hd, Wd = (pos_max(D[de]), pos_max(-D[de])) if L_w >= 1 else (0.0, 0.0)"
C14 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 18 | contains "SPEED_CUTS = (0.5, 5.0)"
C15 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 113 | contains "elig = [c for c in members if c != w and days[c] != days[w] and J0[c] > 0]"
C16 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 20 | contains "R_DONOR = 20"
C17 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 23 | contains "STREAM_PREFIX = (20261117, 31)"
C18 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 191 | contains "draws = rng.integers(0, len(pool), size=R_DONOR)"
C19 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 124 | contains "return e_donors * (J0_target / j)[:, None, None]"
C20 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 201 | contains "res['donor'] = (float(np.mean(h)), float(np.mean(w_)), float(np.mean(hd)), float(np.mean(wd)))"
C21 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 205 | contains "res['donor'] = (None, None, None, None)"
C22 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 49 | contains "On 241, CPU, synthetic targets, a fresh private run root per seed"
C23 | line | T5\cl243_stratum_prior_lower_bound\code\cl240_core.py | 187 | contains "Did = gains(Y, s0, y0 - e)"
C24 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 20 | contains "with a purpose-specific unlock draft and a log transaction of its own for each"
C25 | line | T5\wayformer_posttraining_ports\cl152_kernel.py | 237 | contains "Window -> recording -> vehicle-day, equal day weight (ego_scorer.aggregate)"
C26 | line | T5\cl243_stratum_prior_lower_bound\SPEC_CL243_v1_0.md | 39 | contains "e 与真值坐标只在 241 内存中"
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
N02 | nocode | a property or instruction for the executor; not an assertion about what existing code does
N04 | nonacceptance | a case that the executor's own check refuses; the executor derives that check and its plan row from this property, so no plan row exists yet
```
