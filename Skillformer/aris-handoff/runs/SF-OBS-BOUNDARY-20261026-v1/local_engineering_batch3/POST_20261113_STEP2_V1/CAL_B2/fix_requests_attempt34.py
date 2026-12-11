from pathlib import Path
B = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261113_STEP2_V1\CAL_B2\bindings")
ANCHOR = b"\nReview: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.\n"
launch = """
Approval summary (amendment v6.2 V2, SHA-256 1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4; added after per-action review ATTEMPT34 B1):
- Run authorization expiry: 2026-11-19T04:00:00Z (Taipei 2026-11-19 12:00), the same for all three runs.
- Action window: 124,380 s (34 h 33 min) = 3 x (36,000 + 660) + W 14,400.
- Launch deadline: 2026-11-19T04:00:00Z minus 124,380 s = 2026-11-17T17:27:00Z (Taipei 2026-11-18 01:27). The launch must pass the strict remaining-window check in server-clock terms before then. It also needs a fresh probe and inspection, the no-argument rasdial record and a fresh server clock measurement, and the gate's margins, all at execution time. This is a hard limit, not a start time.
- What runs: three serial output_only runs (max_parallel 1), in this order:
  - ucal_out_1001, attempt s2_k2_ucal_out_1001, seed 1001;
  - ucal_out_1002, attempt s2_k2_ucal_out_1002, seed 1002;
  - ucal_out_1003, attempt s2_k2_ucal_out_1003, seed 1003.
  Each run does 38,400 updates from initialization (resume false), with exactly 36,000 s per run and a GPU cap of 8,192 MiB.
- Exception: only ucal_out_1001 uses the time-limit exception of its original attempt s2_k1_ucal_out_1001 (failure record 159522360dab05a0...; the user's words "确认 v6.2 1a44d42beb3d", recorded 2026-11-15T02:40:00Z). It is not the registered retry. ucal_out_1002 and ucal_out_1003 follow their NOT_STARTED_PAUSED requeue, with no exception.
- After this batch: any time-limit failure under 36,000 s is a final STOP_REPORT. The registered OOM retry rule is unchanged. A U needs a reviewed computation view (u_extension_view_v2) and the user's own confirmation; this launch does not authorize batch E.
""".encode("utf-8")
upload = """
Approval summary (added after per-action review ATTEMPT34 non-blocking item 5):
- Uploads only the pinned static code bundle of this plan (56 files, each with its SHA-256 in the plan) to the new root /home/thsxw/skillformer_obs_boundary_v1/a4_s2u_ce286e9e_b2_bundle.
- It does not launch training and starts no process beyond the upload, and nothing is deleted.
- The plan folder a4_s2u_plan is not uploaded again: batch 1 uploaded it with the same SHA-256.
""".encode("utf-8")
for name, extra in (("LAUNCH_REQUEST.md", launch), ("UPLOAD_BUNDLE_REQUEST.md", upload)):
    p = B / name
    raw = p.read_bytes()
    assert raw.count(ANCHOR) == 1 and b"\r" not in raw
    p.write_bytes(raw.replace(ANCHOR, extra + ANCHOR))
print("ok")
