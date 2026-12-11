"""Copy-only CLI checks of prereg_stabilization_write_v2.py. The real preregistration is never written.

Evidence (CLI_RESULTS.json) is written even if a step fails; each refusal keeps its stderr so the
reason can be checked, not just the exit code.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE / "prereg_stabilization_write_v2.py"
sys.path.insert(0, str(HERE))
import prereg_stabilization_write_v2 as tool  # noqa: E402


def run(*args):
    done = subprocess.run([sys.executable, "-I", "-B", str(TOOL), *map(str, args)], capture_output=True)
    return {"exit": done.returncode, "stdout": done.stdout.decode("utf-8", "replace"),
            "stderr": done.stderr.decode("utf-8", "replace")}


def approval_file(root, name, review_text):
    review = root / (name + "_REVIEW.md")
    review.write_text(review_text, encoding="utf-8")
    review_sha = hashlib.sha256(review.read_bytes()).hexdigest()
    approval = tool.approval_template()
    approval.update(decision="AUTHORIZED", test_only=True,
                    delivery_review_response={"path": str(review), "sha256": review_sha},
                    user_approved_at_utc=datetime.now(timezone.utc).isoformat(),
                    user_write_approval_verbatim=tool.verbatim(review_sha))
    path = root / (name + "_APPROVAL.json")
    path.write_bytes(tool.canonical(approval))
    return path, hashlib.sha256(path.read_bytes()).hexdigest(), approval


def refused(result, reason):
    return result["exit"] == 2 and reason in result["stderr"]


def main():
    live_before = hashlib.sha256(tool.PREREG.read_bytes()).hexdigest()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    root = HERE / "test-evidence" / ("T" + stamp)
    root.mkdir(parents=True)
    results, checks = {}, {}
    try:
        target = root / "preregistration_copy.json"
        shutil.copyfile(tool.PREREG, target)
        out = root / "PREPARED"
        results["prepare"] = run("prepare", "--baseline", target, "--out", out)
        checks["prepare"] = results["prepare"]["exit"] == 0
        results["verify_candidate"] = run("verify", "--baseline", target, "--actual",
                                          out / "PREREGISTRATION_CANDIDATE.json")
        checks["verify_candidate"] = results["verify_candidate"]["exit"] == 0
        field_check = json.loads((out / "FIELD_CHECK.json").read_bytes())
        checks["field_check_keys"] = field_check["changed_keys"] == sorted(tool.KEYS)
        results["field_check_changed_keys"] = field_check["changed_keys"]

        # verdict gate: unit cases
        from verdict_cases_v1 import CASES
        cases = {name: (text, want) for name, text, want in CASES}
        verdicts = {name: tool.verdict_is_pass(text.encode("utf-8")) == want for name, (text, want) in cases.items()}
        results["verdict_unit_cases"] = verdicts
        checks["verdict_unit_cases"] = all(verdicts.values())

        good, good_sha, approval = approval_file(root, "GOOD", "# synthetic\n\nVERDICT: PASS\n")
        # conditional verdict refused through the CLI
        cond, cond_sha, _ = approval_file(root, "COND", "VERDICT: PASS (pending required fixes)\n")
        results["conditional_verdict"] = run("test-copy", "--target", target, "--record", root / "REC_COND",
                                             "--approval", cond, "--approval-sha256", cond_sha)
        checks["conditional_verdict_refused"] = refused(results["conditional_verdict"], "VERDICT: PASS")
        # conflicting Markdown verdict refused through the CLI; the copy stays unchanged
        mixed, mixed_sha, _ = approval_file(root, "MIXED", "VERDICT: PASS\n**VERDICT: BLOCK**\n")
        copy_before = hashlib.sha256(target.read_bytes()).hexdigest()
        results["mixed_verdict"] = run("test-copy", "--target", target, "--record", root / "REC_MIXED",
                                       "--approval", mixed, "--approval-sha256", mixed_sha)
        checks["mixed_verdict_refused"] = (refused(results["mixed_verdict"], "VERDICT: PASS")
                                           and hashlib.sha256(target.read_bytes()).hexdigest() == copy_before)
        # reviewer's list-format example refused through the CLI; the copy stays unchanged
        lst, lst_sha, _ = approval_file(root, "LIST", "VERDICT: PASS\n* **VERDICT: BLOCK**\n")
        copy_before = hashlib.sha256(target.read_bytes()).hexdigest()
        results["list_verdict"] = run("test-copy", "--target", target, "--record", root / "REC_LIST",
                                      "--approval", lst, "--approval-sha256", lst_sha)
        checks["list_verdict_refused"] = (refused(results["list_verdict"], "VERDICT: PASS")
                                          and hashlib.sha256(target.read_bytes()).hexdigest() == copy_before)
        # altered verbatim
        bad = root / "BAD_APPROVAL.json"
        bad.write_bytes(tool.canonical(dict(approval, user_write_approval_verbatim=approval[
            "user_write_approval_verbatim"] + " ")))
        results["altered_verbatim"] = run("test-copy", "--target", target, "--record", root / "REC_BAD",
                                          "--approval", bad, "--approval-sha256",
                                          hashlib.sha256(bad.read_bytes()).hexdigest())
        checks["altered_verbatim_refused"] = refused(results["altered_verbatim"], "exact user write approval")
        # live target in test mode
        results["live_target"] = run("test-copy", "--target", tool.PREREG, "--record", root / "REC_LIVE",
                                     "--approval", good, "--approval-sha256", good_sha)
        checks["live_target_refused"] = refused(results["live_target"], "test write requires a copy")
        # wrong baseline
        wrong = root / "wrong" / "preregistration_copy.json"
        wrong.parent.mkdir()
        wrong.write_bytes(tool.PREREG.read_bytes().replace(b'"batch_size": 32', b'"batch_size": 33'))
        results["wrong_baseline"] = run("test-copy", "--target", wrong, "--record", root / "wrong" / "REC",
                                        "--approval", good, "--approval-sha256", good_sha)
        checks["wrong_baseline_refused"] = refused(results["wrong_baseline"], "baseline SHA differs")
        # positive copy write
        results["copy_write"] = run("test-copy", "--target", target, "--record", root / "RECORD",
                                    "--approval", good, "--approval-sha256", good_sha)
        checks["copy_write"] = results["copy_write"]["exit"] == 0
        results["copy_after_sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
        checks["copy_after_is_candidate"] = results["copy_after_sha256"] == tool.AFTER
        snapshots = list((root / "RECORD").glob("preregistration_before_stabilization_*.json"))
        if checks["copy_write"] and snapshots:
            results["verify_after_write"] = run("verify", "--baseline", snapshots[0], "--actual", target)
            checks["verify_after_write"] = results["verify_after_write"]["exit"] == 0
            prepared = json.loads((root / "RECORD" / "AUDIT_PREPARED.json").read_bytes())
            committed = json.loads((root / "RECORD" / "AUDIT_COMMITTED.json").read_bytes())
            checks["committed_audit"] = (
                prepared["status"] == "PREPARED" and prepared["test_only"] is True
                and prepared["before_sha256"] == tool.BEFORE and prepared["expected_after_sha256"] == tool.AFTER
                and prepared["approval_sha256"] == good_sha
                and committed["status"] == "APPLIED_TEST_COPY" and committed["after_sha256"] == tool.AFTER
                and committed["prepared_audit_sha256"] == hashlib.sha256(
                    (root / "RECORD" / "AUDIT_PREPARED.json").read_bytes()).hexdigest()
                and committed["verify_exit"] == 0)
            checks["no_pending_or_lock_left"] = not any(
                p.name.endswith((".pending", ".lock")) for p in target.parent.iterdir())
        else:
            checks["verify_after_write"] = checks["committed_audit"] = checks["no_pending_or_lock_left"] = False
        # failure just before the atomic replace: no pending or lock left, copy unchanged
        from unittest.mock import patch
        crash = root / "crash" / "preregistration_copy.json"
        crash.parent.mkdir()
        shutil.copyfile(tool.PREREG, crash)
        with patch.object(tool.os, "replace", side_effect=OSError("synthetic replace failure")):
            try:
                tool.apply(crash.resolve(), (root / "crash" / "REC").resolve(), good.resolve(), good_sha, live=False)
                crashed = False
            except OSError:
                crashed = True
        checks["replace_failure_cleans_up"] = (
            crashed and hashlib.sha256(crash.read_bytes()).hexdigest() == tool.BEFORE
            and not any(p.name.endswith((".pending", ".lock")) for p in crash.parent.iterdir()))
        # second apply on the already written copy
        results["second_apply"] = run("test-copy", "--target", target, "--record", root / "RECORD2",
                                      "--approval", good, "--approval-sha256", good_sha)
        checks["second_apply_refused"] = refused(results["second_apply"], "baseline SHA differs")
    except Exception as exc:  # keep evidence even when the harness itself fails
        results["harness_error"] = repr(exc)
        checks["harness_completed"] = False
    finally:
        try:
            checks["live_unchanged"] = hashlib.sha256(tool.PREREG.read_bytes()).hexdigest() == live_before
        except Exception as exc:  # still write the evidence report
            results["live_read_error"] = repr(exc)
            checks["live_unchanged"] = False
        results["checks"] = checks
        results["status"] = "PASS" if checks and all(checks.values()) else "FAIL"
        (root / "CLI_RESULTS.json").write_bytes(tool.canonical(results))
        print(json.dumps({"status": results["status"], "checks": checks, "evidence": str(root)}, indent=1))
    return 0 if results["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
