# -*- coding: utf-8 -*-
"""Insert the context disclosure into E_B5/bindings/EVIDENCE_E1_REQUEST.md before its final Review line (as b4's E1
disclosure). Existing lines stay byte-identical; old bytes in PRE_EDIT_E1/."""
import shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
p = HERE / "bindings" / "EVIDENCE_E1_REQUEST.md"
ANCHOR = b"\nReview: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.\n"
TEXT = """
Context (b5, the E-det solo, chain s2ei):
- Stage 1: readback r1 (executor v16i, delegated approval under CODEX_REVIEW_ATTEMPT67) returned COMPLETE; batch ALL_RUNS_ENDED with no pause, 2026-11-20T03:08:04Z-03:32:52Z; edqa_so CHILD_EXIT0 after 1,487 s wall (one admission); gate reconcile released b5 and wrote the stage-1 entry a4_s2e_b99548f5_b5_r1. The solo window is disjoint from the pair window (b4: 2026-11-19T15:27:35Z-16:33:39Z).
- The stage-1 summary pins edqa_so COMPLETE with a checkpoint present whose SHA-256 equals the two pair checkpoints recorded at b4 stage 1 (1cfb5d48...). This is a stage-1 observation only; determinism and the lane release are decided by edet_report_v3 on the accepted evidence of all three rows.
- Order (CODEX_REVIEW_ATTEMPT67 non-blocking item 1): b5 ran and its r1 settled before the b4 C7 e1 (READBACK_PASS, stage 2 recorded for both pair rows); this action is the last C7 of the triple.
- This action reads the pinned RETURNED_PATHS evidence of the solo row (4 files, 10,345,608 raw bytes: provenance, prefix curve, steps and diagnostics). It decides nothing: the stage-2 class comes from the frozen evidence acceptor at record-result. After it, the E-det triple state and edet_report_v3 are computed locally from the ledger and the evidence; Q2 needs COMPLETE_VALID.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Executor: CHAIN_S2EI/execute_delegated_action_v16i.py (chain s2ei, frozen P2I_FROZEN_SHAS_20261117.txt).
- Local path length: the longest record path is 223 characters (Windows limit 260).
- Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843; reviews by Codex through the user's relay); the approval record states 用户委托代理批准.
"""
raw = p.read_bytes()
assert raw.count(ANCHOR) == 1 and b"\r" not in raw
(HERE / "PRE_EDIT_E1").mkdir()
shutil.copyfile(p, HERE / "PRE_EDIT_E1" / p.name)
p.write_bytes(raw.replace(ANCHOR, TEXT.encode("utf-8") + ANCHOR))
print("ok")
