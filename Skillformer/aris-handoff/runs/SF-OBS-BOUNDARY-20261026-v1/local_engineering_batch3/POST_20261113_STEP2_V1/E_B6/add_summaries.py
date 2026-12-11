# -*- coding: utf-8 -*-
"""Insert approval summaries before the final Review line of the b6 request documents (derived from E_B5/add_summaries.py).
Existing lines stay byte-identical; old bytes in PRE_EDIT/."""
import shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = HERE / "bindings"
ANCHOR = b"\nReview: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.\n"
DELEG = ("Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA "
         "ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of "
         "2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.\n")
CHAIN = ("Chain: s2ej (package 2j, amendment v6.4: design PASS CODEX_REVIEW_ATTEMPT64, code PASS CODEX_REVIEW_ATTEMPT65, "
         "frozen P2J_FROZEN_SHAS_20261119.txt on the user's \"Approve freeze\"). Its only functional change from s2ei is "
         "the v6.4 cap rule and the prepare v2d config schema (key v64); supervisor v17i and remote v18i are byte copies, "
         "so the bundle equals b5's. b1-b5 have ended; an unexpected process tree carrying our marker stops the action "
         "and is reported.\n")
texts = {
 "UPLOAD_PLAN_REQUEST.md": """
Approval summary (b6, plan folder): NOT TO BE EXECUTED. The plan folder a4_s2e_plan is already uploaded (policy entry
a4_s2e_plan PASS, the same four files and SHAs; only this batch's local copy paths differ); the b6 launch depends on
that PASS entry.
""",
 "UPLOAD_BUNDLE_REQUEST.md": """
Approval summary (b6, code bundle):
- Uploads only the pinned static code bundle of this plan (56 files, each with its SHA-256 in the plan) to the new root /home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b6_bundle.
- The file set and every SHA equal the b5 bundle (chain s2ej's supervisor v17i and remote v18i are byte copies of s2ei's).
- No training, no other process, nothing deleted.
""",
 "LAUNCH_REQUEST.md": """
Approval summary (batch E segment Q2a, first of two Q2a batches, b6; amendment v6.4 V2, SHA e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440):
- Eight serial runs (max_parallel 1), the first eight main rows of Q2a in DD5 D6 order (four head pairs): q2a_o_em_1e3_1001, q2a_r_em_1e3_1001, q2a_o_em_1e3_1002, q2a_r_em_1e3_1002, q2a_o_em_1e3_1003, q2a_r_em_1e3_1003 (q ego_map, seeds 1001-1003), q2a_o_eo_1e3_1001, q2a_r_eo_1e3_1001 (q ego_only, seed 1001); heads output_only_frozen_D and raw_waypoint, lr 1e-3, each 38,400 updates from initialization, exactly 64,800 s per run, GPU cap 8,192 MiB, first attempts (s2_k1_<row>). The remaining four main rows and the three joint rows form the second Q2a batch (generated later).
- Gates (pinned in gates.json and re-run from the frozen snapshot): the registered Q-a lock c47238c8... unlocks Q2a; the Q1c gate is five ACCEPTED_PASS plus q1c_r_f_1e4_1003 OTHER_STOP_REPORT bound to the user's proceed record 681e0aa9...; the Edet_Qa triple state is COMPLETE_VALID with release 1 (bitwise; E_DET_QA/EDET_QA_RESULT_SUMMARY_V1.md), so one lane only, which is the user's 2026-11-14 decision.
- Action window 538,080 s (149 h 28 min) = 8 x (64,800 + 660) + W 14,400; local hard limit 538,655 s.
- Run authorization expiry: 2026-11-27T03:26:05Z (Taipei 2026-11-27 11:26:05).
- Launch deadline: the expiry minus local_hard 538,655 s and the clock margin (about 332 s) = 2026-11-20T21:42:58Z (Taipei 2026-11-21 05:42:58), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution. The approval expiry (run expiry + margin) is within 7 days of any approval reply after 2026-11-20T03:31:37Z.
- Expected GPU time (b3 timings at 38,400 updates): typically 5-7 h per run, about 40-55 GPU-hours for the batch (about 2 days of wall clock, serial); about 20 GPU-hours if the GPU is mostly free; up to the 64,800 s cap per run (144 GPU-hours in all) if it stays crowded.
- Shared GPU: the scheduler admits each run only when free GPU memory covers the cap plus 2,048 MiB; a refusal there waits (poll 60 s) and uses no admission. Other users' processes are never signalled.
- Outcomes unchanged: a time-budget failure under 64,800 s stops and reports (the user decides); the registered OOM retry and the two-tier OOM rule apply; numerical failure stops for the user. Q2a results feed the Q2 engineering gates only; formal learning-rate selection, U and B are not read here.
""",
}
for i in (1, 2, 3):
    texts["READBACK_R%d_REQUEST.md" % i] = """
Approval summary (b6, stage-1 readback r%d): read-only readback of batch b6 through chain s2ej (remote v18i reads watchdog.json; supervisor v17i publishes it with the 120 s receipt budget). Run only after the batch should have ended; r%d only if the earlier readbacks did not settle the batch.
""" % (i, i)
(HERE / "PRE_EDIT").mkdir()
for name, text in texts.items():
    p = B / name
    raw = p.read_bytes()
    assert raw.count(ANCHOR) == 1 and b"\r" not in raw, name
    shutil.copyfile(p, HERE / "PRE_EDIT" / name)
    p.write_bytes(raw.replace(ANCHOR, (text + CHAIN + DELEG).encode("utf-8") + ANCHOR))
print("ok")
