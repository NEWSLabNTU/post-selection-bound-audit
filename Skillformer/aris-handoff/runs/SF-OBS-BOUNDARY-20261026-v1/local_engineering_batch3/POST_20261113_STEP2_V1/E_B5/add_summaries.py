# -*- coding: utf-8 -*-
"""Insert approval summaries before the final Review line of the b5 request documents (derived from E_B4/add_summaries.py).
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
         "P2I_FROZEN_SHAS_20261117.txt on the user's \"Approve freeze\"), the chain that ran b3 and b4. E-det is outside "
         "amendments v6.3 and v6.4, so the later chain s2ej (package 2j, v6.4) is not needed here. An s2ei action "
         "refuses while a process tree of an s2ef batch carries our marker on 241 (P2I_SELF_CHECK_V1_ADDENDUM.md); "
         "b1-b4 have ended, so none is expected; if one is found, stop and report.\n")
texts = {
 "UPLOAD_PLAN_REQUEST.md": """
Approval summary (b5, plan folder): NOT TO BE EXECUTED. The plan folder a4_s2e_plan is already uploaded (policy entry
a4_s2e_plan PASS, the same four files and SHAs; only this batch's local copy paths differ); the b5 launch depends on
that PASS entry.
""",
 "UPLOAD_BUNDLE_REQUEST.md": """
Approval summary (b5, code bundle):
- Uploads only the pinned static code bundle of this plan (56 files, each with its SHA-256 in the plan) to the new root /home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b5_bundle.
- The file set and every SHA equal the b3 and b4 bundles (same frozen chain s2ei).
- No training, no other process, nothing deleted.
""",
 "LAUNCH_REQUEST.md": """
Approval summary (batch E segment Edet_Qa, the E-det solo batch b5; the locked path of the registered Q-a lock c47238c8...):
- One run, the E-det solo edqa_so (edet_solo): q ego_only, raw_waypoint head, lr 1e-3, seed 1001, 960 updates from initialization, first attempt (s2_k1_edqa_so), GPU cap 8,192 MiB, alone at max_parallel 1 (e_roster_v2.check_edet_batch), no parallel authorization.
- Order per PACKAGE2B_DESIGN_ADDENDUM_V3: the pair batch b4 ran first (2026-11-19T15:27Z-16:33Z, both CHILD_EXIT0, r1 READBACK_PASS, stage 1 recorded); this solo batch now, so its window is disjoint from the pair window; then C7 for all three rows, then the triple state and edet_report_v3; Q2 only if the triple is COMPLETE_VALID.
- Run cap 21,600 s: E-det is outside amendments v6.3 and v6.4 and keeps the general cap; no amendment pin (prepare_step2_v2c rule "EDET").
- Action window 36,660 s (10 h 11 min) = 1 x (21,600 + 660) + W 14,400.
- Run authorization expiry: 2026-11-24T02:58:31Z (Taipei 2026-11-24 10:58:31).
- Launch deadline: the expiry minus local_hard 37,235 s = 2026-11-23T16:37:56Z (Taipei 2026-11-24 00:37:56), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution.
- Shared GPU: the scheduler admits the run only when free GPU memory covers the cap plus 2,048 MiB; a refusal there waits (poll 60 s) and uses no admission. The solo run's training time is the single-run reference for the pair throughput condition (b) of edet_report_v3; it is measured as it happens on the shared GPU and never forced. Other users' processes are never signalled.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Outcomes unchanged: a time-budget failure stops and reports; the registered OOM retry and the two-tier OOM rule apply (a solo tier-A OOM leaves the triple PENDING with one solo retry); numerical failure stops for the user.
""",
}
for i in (1, 2, 3):
    texts["READBACK_R%d_REQUEST.md" % i] = """
Approval summary (b5, stage-1 readback r%d): read-only readback of batch b5 through chain s2ei (remote v18i reads watchdog.json; supervisor v17i publishes it with the 120 s receipt budget). Run only after the batch should have ended; r%d only if the earlier readbacks did not settle the batch.
""" % (i, i)
(HERE / "PRE_EDIT").mkdir()
for name, text in texts.items():
    p = B / name
    raw = p.read_bytes()
    assert raw.count(ANCHOR) == 1 and b"\r" not in raw, name
    shutil.copyfile(p, HERE / "PRE_EDIT" / name)
    p.write_bytes(raw.replace(ANCHOR, (text + CHAIN + DELEG).encode("utf-8") + ANCHOR))
print("ok")
