"""The exact prepare/verify CLIs on local copies and synthetic approval only."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prepare_prereg_k_write_v1 as k
from a4_action_wire_v1 import canonical, digest


def main():
    baseline = k.PREREG.read_bytes()
    policy = k.c.LIVE_POLICY.read_bytes()
    evidence = HERE / "test-evidence"
    evidence.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="prereg_k_", dir=evidence) as td:
        root = Path(td)
        review = root / "SYNTHETIC_review.md"
        review.write_bytes(b"VERDICT: PASS\nSYNTHETIC TEST ONLY\n")
        before = root / "preregistration_before_SYNTHETIC.json"
        before.write_bytes(baseline)
        record = root / "SYNTHETIC_approval_record.json"
        output = root / "prepared"
        template = k.approval_template()
        template["delivery_review_response"] = {"path": str(review), "sha256": digest(review.read_bytes())}

        def run(mode, value, expected, *args):
            raw = canonical(value)
            record.write_bytes(raw)
            result = subprocess.run([sys.executable, "-I", "-B", str(HERE / "prepare_prereg_k_write_v1.py"),
                                     mode, "--baseline", str(before), "--approval-record", str(record),
                                     "--approval-record-sha256", digest(raw), *args],
                                    capture_output=True, text=True, timeout=45)
            assert result.returncode == expected, (result.stdout, result.stderr)
            return result

        run("prepare", template, 2, "--output", str(output))
        assert not output.exists()
        approval = dict(template, decision=k.AUTHORIZED, user_write_approval_verbatim="SYNTHETIC ONLY",
                        user_approved_at_utc="2026-11-06T00:00:00+00:00")
        result = run("prepare", approval, 0, "--output", str(output))
        proof = json.loads(result.stdout)
        candidate = output / "K_WRITE_CANDIDATE.json"
        new = candidate.read_bytes()
        a, b = proof["old_entry_span"]
        x, y = proof["new_entry_span"]
        assert baseline[:a] == new[:x] and baseline[b:] == new[y:]
        item = json.loads(new[x:y])
        assert item["value"] == k.VALUES and len(item["evidence"]) == 5
        assert item["evidence"][-1] == proof["approval_record"]
        assert item["evidence"][-1]["sha256"] == digest(record.read_bytes())
        assert item["evidence"][-1]["path"] in item["frozen_by"]
        run("verify", approval, 0, "--actual", str(candidate))
        changed = root / "outside_byte_fault.json"
        changed.write_bytes(b" " + new)
        fault = run("verify", approval, 2, "--actual", str(changed))
        assert "exact K-only candidate" in fault.stderr
    assert k.PREREG.read_bytes() == baseline and k.c.LIVE_POLICY.read_bytes() == policy
    print(json.dumps({"status": "PASS", "synthetic_only": True, "draft_approval_refused": True,
                      "outside_entry_bytes_equal": True, "new_evidence_count": 5,
                      "tampered_outside_byte_refused": True,
                      "live_preregistration_sha256": digest(baseline), "live_policy_sha256": digest(policy)},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
