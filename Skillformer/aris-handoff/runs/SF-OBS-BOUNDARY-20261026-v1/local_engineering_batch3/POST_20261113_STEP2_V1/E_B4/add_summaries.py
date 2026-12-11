# -*- coding: utf-8 -*-
"""Insert approval summaries before the final Review line of the b4 request documents (as E_B3/add_summaries.py).
Existing lines stay byte-identical; old bytes in PRE_EDIT/."""
import shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = HERE / "bindings"
ANCHOR = b"\nReview: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.\n"
DELEG = ("Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA "
         "ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of "
         "2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.\n")
CHAIN = ("Chain: s2ei (package 2i, design PASS CODEX_REVIEW_ATTEMPT57, code PASS CODEX_REVIEW_ATTEMPT58, frozen "
         "P2I_FROZEN_SHAS_20261117.txt on the user's \"Approve freeze\"), the chain that ran b3. E-det is outside "
         "amendments v6.3 and v6.4, so the later chain s2ej (package 2j, v6.4) is not needed here. An s2ei action "
         "refuses while a process tree of an s2ef batch carries our marker on 241 (P2I_SELF_CHECK_V1_ADDENDUM.md); "
         "b1, b2 and b3 have ended, so none is expected; if one is found, stop and report.\n")
texts = {
 "UPLOAD_PLAN_REQUEST.md": """
Approval summary (b4, plan folder): NOT TO BE EXECUTED. The plan folder a4_s2e_plan is already uploaded (policy entry
a4_s2e_plan PASS, the same four files and SHAs; only this batch's local copy paths differ); the b4 launch depends on
that PASS entry.
""",
 "UPLOAD_BUNDLE_REQUEST.md": """
Approval summary (b4, code bundle):
- Uploads only the pinned static code bundle of this plan (56 files, each with its SHA-256 in the plan) to the new root /home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b4_bundle.
- The file set and every SHA equal the b3 bundle (same frozen chain s2ei).
- No training, no other process, nothing deleted.
""",
 "LAUNCH_REQUEST.md": """
Approval summary (batch E segment Edet_Qa, the E-det pair batch b4; the locked path of the registered Q-a lock c47238c8...):
- Two runs, the E-det pair edqa_pa (edet_pair_a) and edqa_pb (edet_pair_b): q ego_only, raw_waypoint head, lr 1e-3, seed 1001, 960 updates each from initialization, first attempts (s2_k1_<row>), GPU cap 8,192 MiB.
- max_parallel 2 with edet_pair_parallel_authorized on both runs (user decision 2026-11-14: only the E-det pair runs two lanes). Order per PACKAGE2B_DESIGN_ADDENDUM_V3: this pair batch first, then the solo batch b5 (edqa_so, generated after this batch, alone at max_parallel 1), then C7 for all three, then the triple state and edet_report_v3; Q2 only if the triple is COMPLETE_VALID.
- Run cap 21,600 s per run: E-det is outside amendments v6.3 and v6.4 and keeps the general cap; no amendment pin (prepare_step2_v2c rule "EDET").
- Action window 58,920 s (16 h 22 min) = 2 x (21,600 + 660) + W 14,400 (serial sum, so it also covers the pair running one after the other).
- Run authorization expiry: 2026-11-23T07:35:57Z (Taipei 2026-11-23 15:35:57).
- Launch deadline: the expiry minus local_hard 59,495 s = 2026-11-22T15:04:22Z (Taipei 2026-11-22 23:04:22), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution.
- Shared GPU (disclosed): the scheduler admits a run only when free GPU memory minus the unallocated part of our running runs' caps covers the cap plus 2,048 MiB; a refusal there waits (poll 60 s) and uses no admission. With the other mainline holding about 15.3 GB of 32.6 GB (probe j2t2_p), the second pair member will probably wait for the first to finish. edet_report_v3 then gives release 1 (reason (c): overlap below 90 %); determinism (bitwise, stages 1-3) is unaffected, and release 1 means Q2 at one lane, which is the user's 2026-11-14 decision anyway. The run is never forced and other users' processes are never signalled.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Outcomes unchanged: a time-budget failure stops and reports; the registered OOM retry and the two-tier OOM rule apply; numerical failure stops for the user. A pair member that trains without completing makes the triple INCOMPLETE (decision 13), which stops for the user.
""",
}
for i in (1, 2, 3):
    texts["READBACK_R%d_REQUEST.md" % i] = """
Approval summary (b4, stage-1 readback r%d): read-only readback of batch b4 through chain s2ei (remote v18i reads watchdog.json; supervisor v17i publishes it with the 120 s receipt budget). Run only after the batch should have ended; r%d only if the earlier readbacks did not settle the batch.
""" % (i, i)
(HERE / "PRE_EDIT").mkdir()
for name, text in texts.items():
    p = B / name
    raw = p.read_bytes()
    assert raw.count(ANCHOR) == 1 and b"\r" not in raw, name
    shutil.copyfile(p, HERE / "PRE_EDIT" / name)
    p.write_bytes(raw.replace(ANCHOR, (text + CHAIN + DELEG).encode("utf-8") + ANCHOR))
print("ok")
