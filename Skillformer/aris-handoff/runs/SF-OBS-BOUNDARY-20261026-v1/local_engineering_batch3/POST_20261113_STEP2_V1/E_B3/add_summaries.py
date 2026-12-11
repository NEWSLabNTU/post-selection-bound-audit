# -*- coding: utf-8 -*-
"""Insert approval summaries before the final Review line of the b3 request documents (as E_B2/add_summaries.py).
Existing lines stay byte-identical; old bytes in PRE_EDIT/."""
from pathlib import Path
B = Path(__file__).resolve().parent / "bindings"
ANCHOR = b"\nReview: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.\n"
DELEG = ("Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA "
         "ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of "
         "2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.\n")
CHAIN = ("Chain: s2ei (package 2i, design PASS CODEX_REVIEW_ATTEMPT57, code PASS CODEX_REVIEW_ATTEMPT58, frozen "
         "P2I_FROZEN_SHAS_20261117.txt on the user's \"Approve freeze\"). Its only functional change is supervisor v17i "
         "(watchdog receipt budget 120 s, capped at hard - 0.5 s); executor v16i keeps the 2g sshd fix. An s2ei action "
         "refuses while a process tree of an s2ef batch carries our marker on 241 (P2I_SELF_CHECK_V1_ADDENDUM.md); "
         "b1 and b2 are released, so none is expected; if one is found, stop and report.\n")
texts = {
 "UPLOAD_PLAN_REQUEST.md": """
Approval summary (b3, plan folder): NOT TO BE EXECUTED. The plan folder a4_s2e_plan is already uploaded (policy entry
a4_s2e_plan PASS, the same files and SHAs); the b3 launch depends on that PASS entry.
""",
 "UPLOAD_BUNDLE_REQUEST.md": """
Approval summary (b3, code bundle):
- Uploads only the pinned static code bundle of this plan (56 files, each with its SHA-256 in the plan) to the new root /home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b3_bundle.
- The file set differs from the b2 bundle only by the supervisor: a4_detached_supervisor_v17i.py instead of v17 (package 2i); every other file and SHA is equal.
- No training, no other process, nothing deleted.
""",
 "LAUNCH_REQUEST.md": """
Approval summary (batch E segment Q1c, batch b3; user decision 2026-11-14 "补 1e-4 覆盖"; amendment v6.3 V2, SHA 092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f):
- Six serial runs (max_parallel 1): q1c_o_f_1e4_1001, q1c_r_f_1e4_1001, q1c_o_f_1e4_1002, q1c_r_f_1e4_1002, q1c_o_f_1e4_1003, q1c_r_f_1e4_1003 (q full, lr 1e-4, output_only and raw_waypoint, seeds 1001-1003), each 38,400 updates from initialization, exactly 36,000 s per run, GPU cap 8,192 MiB. First attempts (s2_k1_<row>).
- Q1c is coverage only: never an input of the Q lock (registered Q-a, c47238c8...), never formal learning-rate selection, U or B. If Q1c does not fully pass, the user's own proceed decision is required (delegation item 6).
- Action window 234,360 s (65 h 6 min) = 6 x (36,000 + 660) + W 14,400.
- Run authorization expiry: 2026-11-21T15:52:39Z (Taipei 2026-11-21 23:52:39).
- Launch deadline: the expiry minus local_hard 234,935 s = 2026-11-18T22:37:04Z (Taipei 2026-11-19 06:37:04), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution.
- Outcomes unchanged: a time-budget failure under 36,000 s stops and reports; the registered OOM retry and the two-tier OOM rule apply; numerical failure stops for the user.
""",
}
for i in (1, 2, 3):
    texts["READBACK_R%d_REQUEST.md" % i] = """
Approval summary (b3, stage-1 readback r%d): read-only readback of batch b3 through chain s2ei (remote v18i reads watchdog.json; supervisor v17i publishes it with the 120 s receipt budget). Run only after the batch should have ended; r%d only if the earlier readbacks did not settle the batch.
""" % (i, i)
for name, text in texts.items():
    p = B / name
    raw = p.read_bytes()
    assert raw.count(ANCHOR) == 1 and b"\r" not in raw, name
    p.write_bytes(raw.replace(ANCHOR, (text + CHAIN + DELEG).encode("utf-8") + ANCHOR))
print("ok")
