"""Local one-shot init/open/close/record-result gate; no network operations."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v3 as c


def validate_entry(entry, plan, pin):
    c.require(entry["schema"] == "skillformer_k_read1_gate_entry_v1"
              and entry["plan"] == pin and entry["entry"] == plan["entry"], "policy entry binding differs")
    c.require(entry["gate_sha256"] == c.sha(__file__) and entry["chain_sha256"] == plan["chain_sha256"],
              "policy chain binding differs")


def run(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["init", "open", "close", "record-result"])
    p.add_argument("--policy", type=Path, required=True)
    p.add_argument("--before-sha256", required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--plan-sha256", required=True)
    p.add_argument("--audit", type=Path, required=True)
    p.add_argument("--request", type=Path)
    p.add_argument("--request-sha256")
    p.add_argument("--approval", type=Path)
    p.add_argument("--approval-sha256")
    p.add_argument("--open-audit", type=Path)
    p.add_argument("--open-audit-sha256")
    p.add_argument("--execution-started", choices=["yes", "no"])
    args = p.parse_args(argv)
    pin = {"path": str(args.plan.resolve()), "sha256": args.plan_sha256}
    plan, _ = c.load_plan(pin)
    record = c.record_path(plan)
    base = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py",
                        "febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6", "kr1_policy_writer")
    base.POLICY_ENTRY = plan["entry"]
    base.AUDIT_SCHEMA = "skillformer_k_read1_gate_audit_v1"
    base.AUTHORIZATION_SWITCHES = frozenset(c.AUTH)
    all_policy = json.loads(args.policy.read_bytes())

    def build(before):
        if args.mode == "init":
            request_pin = {"path": str(args.request.resolve()), "sha256": args.request_sha256}
            c.read_pin(request_pin)
            entry = {"schema": "skillformer_k_read1_gate_entry_v1", "entry": plan["entry"],
                     "plan": pin, "request": request_pin, "chain_sha256": plan["chain_sha256"],
                     "gate_sha256": c.sha(__file__), "status": "LOCKED_NOT_STARTED",
                     "attempts_started": 0, "active_approval": None, "execution_forbidden": True,
                     "active_action": None, **{key: False for key in c.AUTH}}
            return entry, {"record_directory": str(record)}
        validate_entry(before, plan, pin)
        entry = json.loads(json.dumps(before))
        locked = entry["execution_forbidden"] is True and not base.true_switches(entry)
        if args.mode == "open":
            c.read_pin(entry["request"])
            c.require(not any(name.startswith("k_read1_") and name != plan["entry"]
                              and value.get("execution_forbidden") is False
                              for name,value in all_policy.items() if isinstance(value, dict)),
                      "another read1 action is open")
            c.require(locked and entry["attempts_started"] == 0
                      and entry["status"] == "LOCKED_NOT_STARTED" and not record.exists(), "action is not unused and locked")
            a = json.loads(c.read_pin({"path": str(args.approval.resolve()), "sha256": args.approval_sha256}))
            c.validate_approval(a, pin["sha256"], entry["request"]["sha256"])
            if plan["action"] == "read":
                pred = all_policy.get(plan["upload_entry"], {})
                c.require(pred.get("status") == "PASS" and pred.get("remote_root") == plan["remote_root"]
                          and pred.get("spec_sha256") == plan["reader_spec"]["sha256"], "read requires same-root uploaded PASS")
            entry.update(status="OPEN_ONCE", active_action=plan["action"], execution_forbidden=False,
                         attempts_started=1, active_approval=a)
            entry.update({key: (key != "real_data_read_authorized" or plan["action"] == "read") for key in c.AUTH})
            return entry, {"approval_sha256": args.approval_sha256, "record_directory": str(record)}
        if args.mode == "close":
            audit = json.loads(c.read_pin({"path": str(args.open_audit.resolve()), "sha256": args.open_audit_sha256}))
            c.require(not locked and entry["status"] == "OPEN_ONCE"
                      and audit["mode"] == "open" and audit["target_entry"] == plan["entry"]
                      and audit["policy_sha256_after"] == args.before_sha256,
                      "close does not match audited open policy")
            c.require(args.execution_started in {"yes", "no"}
                      and record.exists() == (args.execution_started == "yes"), "started fact differs")
            entry.update(status="CLOSED_PENDING_RESULT" if record.exists() else "NOT_RUN_NO_RETRY",
                         active_action=None, execution_forbidden=True, active_approval=None)
            entry.update({key: False for key in c.AUTH})
            return entry, {"record_directory": str(record)}
        c.require(locked and entry["status"] in {"CLOSED_PENDING_RESULT", "NOT_RUN_NO_RETRY"},
                  "record-result requires close first")
        if entry["status"] == "NOT_RUN_NO_RETRY":
            c.require(not record.exists() and not entry.get("not_run_recorded"), "not-run result already recorded")
            entry["not_run_recorded"] = True
            return entry, {"result_status": "NOT_RUN_NO_RETRY", "record_directory": str(record)}
        summary = json.loads((record / "SUMMARY.json").read_bytes())
        c.require(summary["entry"] == plan["entry"] and summary["plan_sha256"] == pin["sha256"]
                  and summary["runner_sha256"] == c.sha(c.HERE / "k_read1_runner_v3.py"), "summary binding differs")
        runner = c.load_exact(c.HERE / "k_read1_runner_v3.py", summary["runner_sha256"], "kr1_result_checker")
        if summary["status"] in {"PASS", "MISSING_POSE_REQUIRES_USER", "D2_GRID_MISMATCH_REQUIRES_USER"}:
            raw = (record / "stdout.bin").read_bytes()
            c.require(c.digest(raw) == summary["stdout_sha256"], "result envelope changed")
            result, report = runner.validate_result(raw, plan)
            c.require(result == summary["status"], "result status differs")
            if report is not None:
                c.require((record / "report.json").read_bytes() == report, "local report changed")
                from verify_read1_d2_certificate_v2 import compare, read_certificate
                acceptance = compare(json.loads(report), json.loads(c.read_pin(plan["reader_spec"])),
                                     read_certificate(plan["timeline_certificate"]))
                c.require((record / "D2_CERTIFICATE_ACCEPTANCE.json").read_bytes() == c.canon(acceptance),
                          "D2 certificate acceptance record differs")
        else:
            c.require(summary["status"] == "FAILED_NO_RETRY", "unknown summary status")
        entry.update(status=summary["status"], result_summary_sha256=c.sha(record / "SUMMARY.json"),
                     remote_root=plan["remote_root"], spec_sha256=plan["reader_spec"]["sha256"])
        return entry, {"result_status": summary["status"], "record_directory": str(record)}

    return base.write_entry(args.policy, args.audit, args.before_sha256, args.mode, build)


def main(argv=None):
    try:
        run(argv)
        return 0
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
