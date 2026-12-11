"""Exercise the write package CLI with a disposable preregistration copy."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prereg_nonfinite_write_v1 as tool


def main():
    live = tool.read(tool.PREREG)
    assert tool.sha(live) == tool.BEFORE
    # Keep the timestamped snapshot path below Windows' legacy path limit.
    root = HERE / "test-evidence" / f"t{time.time_ns():x}"
    root.mkdir(parents=True)
    target = root / "preregistration_copy.json"
    tool.exclusive(target, live)
    draft = HERE / "USER_NONFINITE_PREREG_WRITE_APPROVAL_V1_DRAFT.json"
    assert json.loads(tool.read(draft)) == tool.approval_template()
    review = root / "SYNTHETIC_TEST_REVIEW.md"
    tool.exclusive(review, b"Verdict: PASS\nSynthetic test only.\n")
    review_sha = tool.sha(tool.read(review))
    approval = dict(tool.approval_template(), decision="AUTHORIZED", test_only=True,
                    delivery_review_response={"path": str(review), "sha256": review_sha},
                    user_approved_at_utc="2026-11-07T00:00:00Z",
                    user_write_approval_verbatim=tool.verbatim(review_sha))
    approval_file = root / "SYNTHETIC_TEST_APPROVAL.json"
    tool.exclusive(approval_file, tool.canonical(approval))
    record = root / "RECORD"
    calls = []

    def cli(mode, *, expected=0, error=None, **values):
        argv = [sys.executable, "-I", "-B", str(HERE / "prereg_nonfinite_write_v1.py"), mode]
        for name, value in values.items():
            argv.extend(("--" + name.replace("_", "-"), str(value)))
        completed = subprocess.run(argv, capture_output=True, timeout=15)
        assert completed.returncode == expected, (argv, completed.stdout, completed.stderr)
        if error:
            assert error in completed.stderr.decode("utf-8"), completed.stderr
        output = json.loads(completed.stdout) if completed.stdout else None
        calls.append({"argv": argv, "exit": expected, "result": output,
                      "stderr": completed.stderr.decode("utf-8")})
        return output

    def run_write(auth, *, chosen=target, expected=0, error=None):
        return cli("test-copy", expected=expected, error=error, target=chosen,
                   record=record, approval=auth, approval_sha256=tool.sha(tool.read(auth)))

    prepared = root / "PREPARED_CANDIDATE"
    proof = cli("prepare", baseline=target, out=prepared)
    candidate = prepared / "PREREGISTRATION_CANDIDATE.json"
    candidate_bytes = tool.read(candidate)
    assert proof == cli("verify", baseline=target, actual=candidate)
    assert len(proof["added_fields"]) == 7
    assert proof["outside_insertion_bytes_equal"] and proof["all_other_json_fields_equal"]
    assert (proof["crlf_lines_before"], proof["crlf_lines_after"]) == (829, 838)
    run_write(draft, expected=2, error="separate write approval required")
    run_write(approval_file, chosen=tool.PREREG, expected=2, error="test write requires a copy")

    with tempfile.TemporaryDirectory(dir=root) as folder:
        negative = Path(folder)
        wrong_baseline = negative / "wrong_baseline.json"
        wrong_baseline.write_bytes(live + b" ")
        cli("prepare", expected=2, error="baseline SHA differs", baseline=wrong_baseline, out=negative / "no")
        bad_crlf = negative / "mixed.json"
        offset = proof["insertion_byte_span"][0]
        bad_crlf.write_bytes(candidate_bytes[:offset] + candidate_bytes[offset:].replace(b"\r\n", b"\n", 1))
        cli("verify", expected=2, error="candidate/writeback bytes or SHA differ", baseline=target, actual=bad_crlf)
        bad_field = negative / "other_field.json"
        other = candidate_bytes.replace(b'"batch_size": 32,', b'"batch_size": 31,', 1)
        assert other != candidate_bytes
        bad_field.write_bytes(other)
        cli("verify", expected=2, error="candidate/writeback bytes or SHA differ", baseline=target, actual=bad_field)
        block = negative / "block.md"
        block.write_bytes(b"Verdict: BLOCK\nSynthetic test only.\n")
        block_sha = tool.sha(tool.read(block))
        blocked_approval = negative / "blocked.json"
        blocked_approval.write_bytes(tool.canonical(dict(approval,
            delivery_review_response={"path": str(block), "sha256": block_sha},
            user_write_approval_verbatim=tool.verbatim(block_sha))))
        run_write(blocked_approval, expected=2, error="write-package PASS required")
        changed_text = negative / "changed_text.json"
        changed_text.write_bytes(tool.canonical(dict(approval, user_write_approval_verbatim="approve")))
        run_write(changed_text, expected=2, error="exact user write approval text required")
    assert tool.read(target) == live and not record.exists()
    result = run_write(approval_file)
    snapshot, = record.glob("preregistration_before_nonfinite_*.json")
    assert tool.read(snapshot) == live
    assert result["status"] == "APPLIED_TEST_COPY" and result["verify_exit"] == 0
    assert result["prepared_audit_sha256"] == tool.sha(tool.read(record / "AUDIT_PREPARED.json"))
    assert json.loads(tool.read(record / "AUDIT_COMMITTED.json")) == result
    assert cli("verify", baseline=snapshot, actual=target) == proof
    run_write(approval_file, expected=2, error="baseline SHA differs")
    assert tool.read(tool.PREREG) == live
    tool.exclusive(root / "CLI_RESULTS.json", tool.canonical({"live_preregistration_written": False,
                                                            "calls": calls, "status": "PASS"}))
    print(f"{len(calls)} CLI checks PASS; copy SHA {tool.sha(tool.read(target))}; real SHA {tool.sha(live)}")
    print(root)


if __name__ == "__main__":
    main()
