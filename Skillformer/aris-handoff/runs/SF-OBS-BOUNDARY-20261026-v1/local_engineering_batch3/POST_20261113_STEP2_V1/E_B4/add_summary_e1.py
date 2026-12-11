# -*- coding: utf-8 -*-
"""Insert the context disclosure into E_B4/bindings/EVIDENCE_E1_REQUEST.md before its final Review line (as b3's E1
disclosure). Existing lines stay byte-identical; old bytes in PRE_EDIT_E1/."""
import shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
p = HERE / "bindings" / "EVIDENCE_E1_REQUEST.md"
ANCHOR = b"\nReview: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.\n"
TEXT = """
Context (b4, the E-det pair, chain s2ei):
- Stage 1: readback r1 (executor v16i, delegated approval under CODEX_REVIEW_ATTEMPT66) returned COMPLETE; batch ALL_RUNS_ENDED with no pause, 2026-11-19T15:27:35Z-16:33:39Z. edqa_pa and edqa_pb were admitted one second apart (both admission 1) and ended together, each CHILD_EXIT0 after 3,963 s wall; gate reconcile released b4 and wrote the stage-1 entry a4_s2e_b99548f5_b4_r1.
- The stage-1 summary pins both runs COMPLETE with a checkpoint present; the two final checkpoint SHA-256 values recorded there are equal (1cfb5d48...). This is a stage-1 observation only: determinism is decided later by edet_report_v3 on the accepted evidence, together with the solo run.
- This action reads the pinned RETURNED_PATHS evidence of both rows (8 files, 20,691,212 raw bytes: provenance, prefix curve, steps and diagnostics per row). It decides nothing: stage-2 classes come from the frozen evidence acceptor at record-result; the E-det triple state needs the solo batch b5 and its C7 as well.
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
