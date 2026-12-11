# -*- coding: utf-8 -*-
"""Write REVIEW_PACKAGE_<n>/PACKAGE.json for review request 2 (v2: fixes of round 1, server walk, final bindings).

Full files for new or heavily changed modules; unified diffs (against the reviewed versions, generated into
REVIEW_PACKAGE_<n>/diffs) for lightly changed ones. Test and server evidence are listed by the caller.
usage: python -I -B build_review_package_v1.py <REVIEW_PACKAGE_n> <BINDINGS_dir> <evidence file> [...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAB = HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"
CONTEXT = """This is the second review of the 18-run A4 stabilization diagnostic batch chain and its execution bindings.
The first review (API_REVIEW_ATTEMPT1, included) returned BLOCK with B1-B5; REVIEW1_FIXES_V1.md says how each was fixed
and tested, and REVIEW_NOTES_V2.md lists everything that changed since request 1 and what to check first.
Earlier passed versions: the single-run detached chain (gate/runner/common v20, supervisor v13, remote v14, accept v13,
stage v16, run v14, boundary v14, artifacts v5, executor v12) and trainer v6 / native v4 / recorder v1 (Codex review 3
PASS); diffs are against those. Files given in full are new or heavily changed.
User rules that bind this review (verbatim in the plan section):
- toward the other mainline the only rule is never to kill or interrupt its processes; the batch must not stop or yield
  when its processes appear (user, 2026-11-09). If one of your BLOCKING items conflicts with an explicit user decision,
  still report it, marked "conflicts with user decision", and the user's decision stands.
- grading rule adopted by the user on 2026-11-08: an issue that only affects the local label of optional failure
  evidence (raw bytes kept, re-judgeable offline) is NON-BLOCKING; server-side writes, authorization scope, success
  acceptance and terminal-outcome issues stay BLOCKING.
- limits chosen by the user: at most 6 h per run and 72 h per batch; the bindings use those values."""


def main(name, bindings, *evidence):
    package = HERE / name
    diffs = sorted(str(p) for p in (package / "diffs").glob("*.diff"))
    bind = HERE / bindings
    spec = {
        "plan": [str(HERE / n) for n in ("REVIEW_NOTES_V2.md", "REVIEW1_FIXES_V1.md",
                                         "API_REVIEW_ATTEMPT1/RESPONSE_TEXT.md", "AMENDMENT_ENTRY_20261108_EXCERPT.md",
                                         "USER_DIAG_BATCH_DECISIONS_VERBATIM_V1.md",
                                         "USER_OVERNIGHT_DELEGATION_VERBATIM_20261109_V1.md")]
                + [str(bind / n) for n in ("UPLOAD_REQUEST.md", "LAUNCH_REQUEST.md", "READBACK_REQUEST.md")],
        "method": [str(STAB / "CODEX_REVIEW_ATTEMPT3/RESPONSE_TEXT.md")] + list(evidence),
        "implementation": [str(HERE / n) for n in (
            "a4_remote_stage_v17.py", "a4_action_common_v23.py", "a4_detached_accept_v14.py",
            "formal_training_run_v15.py", "formal_diag_calibration_run_v1.py", "freeze_stage17_closure_v1.py",
            "prepare_diag_batch_v1.py", "build_bindings_diag_v1.py", "derive_executor_v13.py",
            "test_stage17_scheduler_wsl_v1.py", "test_supervisor14_classify_wsl_v1.py", "test_run15_gpu_wait_v1.py",
            "test_accept14_fixes_v1.py", "server_walk_v1.py", "walk_patch_v1.py", "walk_gate_v1.py",
            "execute_delegated_action_v13.py", "a4_action_gate_v23.py", "a4_action_runner_v23.py")] + diffs
            + [str(bind / n) for n in ("UPLOAD_FINAL.json", "LAUNCH_FINAL.json", "READBACK_FINAL.json",
                                       "APPROVAL_TEXTS.json", "QUIET_CONFIRMATION.json", "task/task_spec.json",
                                       "task/policy_qout1001.json")]
            + [str(HERE.parent / "POST_20261108_CL107_COEXISTENCE" / n) for n in (
                "OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json", "OTHER_MAINLINE_REPLY_V1.md")]
            + [str(HERE / bindings.replace("BINDINGS", "DRAFTS") / "task/request_qout1001.json")],
        "context": CONTEXT,
    }
    for group in ("plan", "method", "implementation"):
        for path in spec[group]:
            if not Path(path).is_file():
                raise SystemExit("missing: " + path)
    (package / "PACKAGE.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({group: len(spec[group]) for group in ("plan", "method", "implementation")}))


if __name__ == "__main__":
    main(*sys.argv[1:])
