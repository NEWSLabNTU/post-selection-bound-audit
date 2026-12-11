"""Execute exactly one gate-approved SSH, preserving bounded binary evidence."""
import argparse
import base64
import json
import gzip
import math
import subprocess
import sys
import threading
import time
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read2_common_v1 as c


def validate_result(raw, plan):
    c.require(len(raw) <= c.WIRE_CAP, "wire transfer exceeds cap")
    value = json.loads(raw)
    c.require(raw == c.canon(value) and value["schema"] == "skillformer_k_read2_remote_result_v1"
              and value["action"] == plan["action"], "remote envelope identity/format differs")
    c.require(c.instant(value["server_finished_at"]) >= c.instant(value["server_started_at"]),
              "server time interval differs")
    c.require(value["verified_uploads"] == {n: v["sha256"] for n, v in plan["uploads"].items()},
              "remote file-by-file SHA proof differs")
    samples = value["gate_samples"]
    c.require(2 <= len(samples) <= 61, "gate samples absent or excessive")
    remote = c.load_exact(c.HERE / "k_read2_remote_v1.py", plan["chain_sha256"]["k_read2_remote_v1.py"], "kr1_remote_validator")
    for row in samples:
        pressure = {key: row[key] for key in ("load1", "mem_available_kib", "io_some_avg60", "io_full_avg60")}
        hard, conservative = remote.gate_flags(pressure)
        c.require(row["hard_pass"] == hard and row["conservative_pass"] == conservative,
                  "gate sample flags differ")
    c.require(all(row["hard_pass"] and row["conservative_pass"] for row in samples[-2:]),
              "final gate samples did not release")
    times = [c.instant(row["at_utc"]) for row in samples]
    c.require(all((right-left).total_seconds() >= 30 for left,right in zip(times,times[1:]))
              and (times[-1]-times[0]).total_seconds() < 1800, "gate wait timing differs")
    if plan["action"] == "upload":
        c.require(value["status"] == "UPLOAD_VERIFIED" and value["reader_exit"] is None,
                  "upload outcome differs")
        return "PASS", None
    c.require(type(value["report_size"]) is int and 0 < value["report_size"] <= c.REPORT_CAP,
              "report return size exceeds cap")
    c.require(isinstance(value["report_b64"], str)
              and len(value["report_b64"]) <= 4*((c.REPORT_CAP+2)//3), "base64 return size exceeds cap")
    report = base64.b64decode(value["report_b64"], validate=True)
    c.require(len(report) == value["report_size"] and c.digest(report) == value["report_sha256"],
              "returned report SHA/size differs")
    r = json.loads(report)
    spec = json.loads(c.read_pin(plan["reader_spec"]))
    c.require(r["schema"] == "skillformer_read2_report_v1" and r["status"] == "READ2_METADATA_COMPLETE"
              and r["contract_id"] == c.CONTRACT and r["parents"] == spec["parents"]
              and r["spec_sha256"] == plan["reader_spec"]["sha256"]
              and r["B_access"] is False and r["DB_read"] is False and r["A_array_read"] is False
              and r["feature_target_map_array_read"] is False and value["reader_exit"] == 0
              and value["status"] == "READ_COMPLETE", "read2 report binding/scope differs")
    c.require(r["d1_source"]["parents"] == spec["d1_action"]["parents"]
              and [(x["role"],x["parent_log"]) for x in r["reason_counts"]["by_parent"]]
                == [(x["role"],x["parent_log"]) for x in spec["parents"]], "read2 output scope incomplete")
    counted=r['reason_counts']
    c.require(counted['schema']=='skillformer_exclusion_reason_counts_report_v3'
        and counted['status']=='COUNTED_D0_V0_A_DIAGNOSTIC_ONLY'
        and counted['A_arrays_read'] is False and counted['statistical_method_changed'] is False,
        'reason-count provenance differs')
    receipt_index={}
    for row in spec['count_action']['receipts']:
        name=Path(row['path']).name
        rec=json.loads(c.read_pin(plan['uploads'][name],4<<20))
        receipt_index[(rec['role'],rec['parent_log'])]=rec
    totals={}
    for row in r['d1_source']['rows']:
        key=(row['role'],row['parent_log']);v=totals.setdefault(key,[0,0,{}])
        c.require(type(row['eligible']) is bool,'D1 eligibility differs')
        v[0 if row['eligible'] else 1]+=1
        if not row['eligible']:v[2][row['reason']]=v[2].get(row['reason'],0)+1
    for row in counted['by_parent']:
        key=(row['role'],row['parent_log']);rec=receipt_index[key];nr,ne=rec['records'],rec['exclusion_count']
        c.require(type(row['records']) is int and type(row['exclusions']) is int
            and row['records']==nr and row['exclusions']==ne and isinstance(row['by_reason'],dict)
            and all(isinstance(k,str) and k.strip() and type(v) is int and v>0 for k,v in row['by_reason'].items())
            and sum(row['by_reason'].values())==ne and row['excluded_fraction']==(ne/(nr+ne) if nr+ne else None)
            and row['records_meaning']==('INPUT_ONLY_CANDIDATES_NOT_FINAL_FULL_VALID_A' if key[0]=='A' else 'FULL_TIME_RULE_ACCEPTED'),
            'reason counts differ from accepted receipt/diagnostic ratio')
        if key[0]!='A':c.require(totals[key]==[nr,ne,row['by_reason']],'D1/count output disagrees')
    c.require(counted['total_exclusions']==sum(x['exclusions'] for x in counted['by_parent']),'reason count total differs')
    return "COMPARISON_REQUIRES_USER", report


def transport_once(argv, payload, timeout, record):
    c.require(len(payload) <= c.SCRIPT_CAP, "script exceeds transport cap")
    proc = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, shell=False)
    errors = []

    def consume(source, name, cap):
        total = 0
        with open(record / name, "xb") as out:
            while True:
                block = source.read(65536)
                if not block:
                    break
                total += len(block)
                if total > cap:
                    errors.append(name + " exceeds cap")
                    proc.kill()
                    break
                out.write(block)

    def send():
        try:
            proc.stdin.write(payload)
            proc.stdin.close()
        except (OSError, ValueError) as exc:
            errors.append("stdin: " + str(exc))

    threads = [threading.Thread(target=consume, args=(proc.stdout, "stdout.bin", c.WIRE_CAP)),
               threading.Thread(target=consume, args=(proc.stderr, "stderr.bin", c.STDERR_CAP)),
               threading.Thread(target=send)]
    for thread in threads:
        thread.start()
    try:
        rc = proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        errors.append("SSH timeout; remote bounded command may preserve partial files")
        proc.kill()
        rc = proc.wait(timeout=10)
    for thread in threads:
        thread.join(timeout=10)
    c.require(not any(t.is_alive() for t in threads), "transport stream did not finish")
    return rc, errors


def run(policy_path, plan_pin):
    plan, _ = c.load_plan(plan_pin)
    entry = json.loads(Path(policy_path).read_bytes()).get(plan["entry"], {})
    expected_auth = c.AUTH if plan["action"] == "read" else c.AUTH - {"real_data_read_authorized", "numeric_array_read_authorized", "exclusion_file_read_authorized"}
    c.require(entry.get("status") == "OPEN_ONCE" and entry.get("attempts_started") == 1
              and entry.get("execution_forbidden") is False
              and {k for k,v in entry.items() if k.endswith("_authorized") and v is True} == expected_auth
              and entry.get("active_action") == plan["action"] and entry.get("plan") == plan_pin,
              "runner gate is not exactly open")
    c.require(entry["gate_sha256"] == c.sha(c.HERE / "k_read2_gate_v1.py")
              and entry["chain_sha256"] == plan["chain_sha256"], "approved chain differs")
    c.read_pin(entry["request"])
    a = entry["active_approval"]
    c.validate_approval(a, plan_pin["sha256"], entry["request"]["sha256"])
    budget = plan["reader_seconds"] if plan["action"] == "read" else 60
    seconds = 1800 + budget + 60
    c.require((c.instant(a["expires_at"]) - c.instant(c.utc())).total_seconds() > seconds + 300
              and a["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]*60 >= seconds+300,
              "authorization/quiet window insufficient for bounded action")
    clock = json.loads(c.read_pin(a["clock_measurement"]))
    # Same conservative clock budgeting ingredients as the batch chain:
    # full RTT, 30 seconds drift and 300 seconds safety, never a faster expiry.
    server_cutoff = c.instant(a["server_expires_at"]) - timedelta(
        seconds=math.ceil(clock["round_trip_seconds"])+30+300)
    conf = {"action": plan["action"], "remote_root": plan["remote_root"],
            "reader_seconds": budget, "report_cap_bytes": c.REPORT_CAP,
            "server_expires_at": server_cutoff.isoformat(), "files": {}}
    for name, pin in plan["uploads"].items():
        conf["files"][name] = {"sha256": pin["sha256"]}
    if plan["action"] == "upload":
        package = c.canon({n: base64.b64encode(c.read_pin(pin,4<<20)).decode("ascii")
                           for n,pin in plan["uploads"].items()})
        c.require(len(package) <= c.PACKAGE_CAP, "unpacked package exceeds cap")
        conf["package_b64"] = base64.b64encode(gzip.compress(package,mtime=0)).decode("ascii")
    payload = ("CONFIG=" + repr(conf) + "\n").encode("ascii") + (c.HERE / "k_read2_remote_v1.py").read_bytes()
    transport = c.load_exact(c.TOOLS / "first_d0_server_request_runner_v3.py",
                             "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87", "kr1_transport")
    transport.validate_runtime()
    command = ("/usr/bin/nice -n 19 /usr/bin/timeout -k 5 " + str(seconds)
               + " /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES= "
               + "PYTHONDONTWRITEBYTECODE=1 HOME="+plan["remote_root"]+" TMPDIR="+plan["remote_root"]
               + " " + c.REMOTE_PYTHON + " -E -s -B -")
    argv = [str(x) for x in transport.ssh_argv(command)]
    record = c.record_path(plan)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.mkdir()  # exclusive single attempt
    status, error, server = "FAILED_NO_RETRY", None, {}
    started = c.utc()
    c.new_json(record / "METHOD.json", {"runner_argv": [sys.executable, "-I", "-B", str(Path(__file__).resolve()),
        "--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]],
        "ssh_argv": argv, "shell": False, "ssh_launches_max": 1, "retry": False, "cleanup": False,
        "operator_escalation_requirement": "require_escalated only for this runner command; outer approval record required",
        "payload_size": len(payload), "payload_sha256": c.digest(payload)})
    try:
        # Recheck the exact policy, approval and T8 evidence immediately at the boundary.
        current = json.loads(Path(policy_path).read_bytes()).get(plan["entry"])
        c.require(current == entry, "policy changed before SSH")
        c.validate_approval(a, plan_pin["sha256"], entry["request"]["sha256"])
        rc, errors = transport_once(argv, payload, seconds+30, record)
        c.require(rc == 0 and not errors and (record / "stderr.bin").stat().st_size == 0,
                  "SSH transport failure: " + str(errors) + "; rc=" + str(rc))
        raw = (record / "stdout.bin").read_bytes()
        server = json.loads(raw)
        status, report = validate_result(raw, plan)
        if report is not None:
            with open(record / "report.json", "xb") as out:
                out.write(report)
            c.require(c.sha(record / "report.json") == server["report_sha256"], "local report writeback SHA differs")
            import read2_local_pipeline_v1 as pipeline
            c.new_json(record / "LOCAL_ACCEPTANCE.json", pipeline.run(plan, record, c, write=True))
    except (OSError, ValueError, KeyError, TypeError, ImportError, subprocess.SubprocessError) as exc:
        error = str(exc)
        status = "FAILED_NO_RETRY"
    c.new_json(record / "SUMMARY.json", {"schema": "skillformer_k_read2_runner_summary_v1",
        "entry": plan["entry"], "plan_sha256": plan_pin["sha256"], "runner_sha256": c.sha(__file__),
        "status": status, "error": error, "local_started_at": started, "local_finished_at": c.utc(),
        "server_started_at": server.get("server_started_at"), "server_finished_at": server.get("server_finished_at"),
        "server_time_unavailable_reason": None if server else "SSH failed/timeout or invalid envelope",
        "stdout_sha256": c.sha(record / "stdout.bin") if (record / "stdout.bin").exists() else None,
        "retry_performed": False, "automatic_cleanup_performed": False})
    return 0 if status in {"PASS", "COMPARISON_REQUIRES_USER"} else 2


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--policy", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--plan-sha256", required=True)
    a = p.parse_args(argv)
    try:
        return run(a.policy, {"path": str(a.plan.resolve()), "sha256": a.plan_sha256})
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
