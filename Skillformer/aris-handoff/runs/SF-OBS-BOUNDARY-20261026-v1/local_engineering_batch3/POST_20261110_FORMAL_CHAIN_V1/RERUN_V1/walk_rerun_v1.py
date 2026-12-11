# -*- coding: utf-8 -*-
"""Real-entry walk of the rerun chain on a policy COPY up to the SSH boundary (test only; never registered).

The real executor v14, the real gate v24 (child processes), the real runner v24 (in process) and common v24 carry
upload, launch and readback r1 for NEXT_ATTEMPT(lraw1001, 1) on a copy of the live policy. Only the SSH call is
replaced: an injected Popen runs a local stand-in that saves the payload it receives on stdin and then fails like an
unreachable host (exit 255, "ssh: connect to host 10.4.42.243 port 22: Connection timed out"). Nothing reaches the
server.
Test-only inputs (all under test-evidence/walk_<label>/, all labelled TEST, disclosed in the record):
- the policy copy gains the original readback as READBACK_PASS/COMPLETE and the original task RELEASED (the real
  readback has not happened yet); after the upload walk, the bundle entry as PASS (the upload itself failed at SSH);
- amended_state_v1.decide is replaced by the manifest's pinned output (the real classifier needs the real readback);
- a synthetic probe (the 12:15 probe prr_1215 without our own processes), a synthetic clock measurement and its
  policy-copy entry, a synthetic review (VERDICT: PASS) over the real files, a synthetic user approval and window
  confirmation;
- the VPN check is a real one, recorded by vpn_record_v2 around a bare `rasdial`.
usage: python -I -B walk_rerun_v1.py prepare <label>
       python -I -B walk_rerun_v1.py run <label> {upload|launch|readback1} <vpn_label>
       python -I -B walk_rerun_v1.py check <label>
"""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v14 as ex  # noqa: E402
import prepare_rerun_v1 as prep  # noqa: E402

c, coexist = ex.c, ex.coexist
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

RUN, K = "lraw1001", 1
SOURCE_PROBE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/prr_1215"
STUB = ("import sys; open(sys.argv[1], 'wb').write(sys.stdin.buffer.read()); "
        "sys.stderr.write('ssh: connect to host 10.4.42.243 port 22: Connection timed out\\n'); sys.exit(255)")


def folder(label):
    return HERE / "test-evidence" / ("walk_" + label)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else canonical(value))
    return {"path": str(path.resolve()), "sha256": digest(path.read_bytes())}


def policy_copy(w):
    return w / "policy.json"


def prepare(label):
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    policy, _ = c.read_policy(c.LIVE_POLICY)
    policy[c.ORIGINAL_READBACK] = {"status": "READBACK_PASS", "completed_action": "task-readback",
                                   "execution_forbidden": True, "readback_result": {"outcome": "COMPLETE"},
                                   "TEST_WALK_SYNTHETIC": True}
    policy[c.ORIGINAL_TASK] = dict(policy[c.ORIGINAL_TASK], remote_occupancy="RELEASED")
    write(policy_copy(w), (json.dumps(policy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    state = {"outcome": "NEXT_ATTEMPT", "run_id": RUN, "k": K, "view_sha256": c.ledger_view_sha(policy),
             "note": "TEST WALK synthetic amended_state output"}
    write(w / "state.json", state)
    limits = {"action_seconds": c.RERUN_SECONDS + c.GUARD_MARGIN + c.W_MAX, "gate_overhead_seconds": 60,
              "output_bytes": c.batch_output_bytes(), "return_bytes": c.original()[0]["limits"]["return_bytes"]}
    auth = (now() + timedelta(seconds=c.timeouts(limits)["local_hard"] - 161 + 6 * 3600)).replace(microsecond=0)
    prep.main([str(w / "state.json"), "24", auth.isoformat(), "--with-upload", "--out=" + str(w / "bindings")])
    b = w / "bindings"
    window = {"schema": coexist.WINDOW_SCHEMA, "question_verbatim": coexist.WINDOW_QUESTION,
              "user_answer_verbatim": "TEST WALK (synthetic)", "minutes": 7 * 24 * 60,
              "window_start_utc": now().isoformat(), "listed_gpu_jobs": [coexist.CL107_JOB]}
    write(b / ex.WINDOW_FILE, window)
    records = ex.coexistence_records(window, b)
    required = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__),
                str((b / ex.WINDOW_FILE).resolve()): c.sha(b / ex.WINDOW_FILE),
                **{str(p.resolve()): c.sha(p) for p in (ex.GATE, ex.RUNNER)},
                **{item[k]["path"]: item[k]["sha256"] for item in records.values() for k in ("decision", "reply")}}
    for name in ("UPLOAD", "LAUNCH", "READBACK_R1", "READBACK_R2", "READBACK_R3"):
        for suffix in ("_FINAL.json", "_REQUEST.md"):
            p = (b / (name + suffix)).resolve()
            required[str(p)] = c.sha(p)
    manifest = json.loads((b / "MANIFEST.json").read_bytes())
    required[str((b / "MANIFEST.json").resolve())] = c.sha(b / "MANIFEST.json")
    required[manifest["amended_state"]["path"]] = manifest["amended_state"]["sha256"]
    review = w / "review"
    write(review / "REQUEST_RECORD.json", {"files": required, "note": "TEST WALK synthetic review"})
    review_pin = write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\n\nTEST WALK synthetic review (not a real review).\n")
    shas = {k: c.sha(b / f) for k, f in (("upload", "UPLOAD_FINAL.json"), ("launch", "LAUNCH_FINAL.json"),
                                         ("readback1", "READBACK_R1_FINAL.json"), ("readback2", "READBACK_R2_FINAL.json"),
                                         ("readback3", "READBACK_R3_FINAL.json"))}
    asked = now()
    write(b / ex.RERUN_APPROVAL, {
        "schema": c.RERUN_APPROVAL_SCHEMA, "run_id": RUN, "k": K, "manifest_sha256": c.sha(b / "MANIFEST.json"),
        "plan_sha256": shas, "request_verbatim": (b / "APPROVAL_REQUEST_TEXT.md").read_text(encoding="utf-8"),
        "user_reply_verbatim": "TEST WALK ONLY (synthetic reply)", "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=1)).isoformat(), "review_response": review_pin,
        "reviewer": "TEST WALK synthetic"})
    print(json.dumps({"walk": str(w), "plans": shas}, indent=1))


def synthetic_probe(w, label):
    target = w / "probes" / label
    target.mkdir(parents=True)
    lines = (SOURCE_PROBE / "stdout.txt").read_text(encoding="utf-8").splitlines()
    kept = [line for line in lines if "skillformer_obs_boundary_v1" not in line and " sleep 120" not in line]  # our warmer stops first
    stdout = ("\n".join(kept) + "\n").encode("utf-8")
    (target / "stdout.txt").write_bytes(stdout)
    finished = now().isoformat()
    write(target / "PROBE.json", {"label": label, "outcome": "COMPLETED", "exit_code": 0, "read_only": True,
                                  "connections": 1, "retry": False,
                                  "argv": [str(x) for x in ex.probe_tool.transport.ssh_argv(ex.probe_tool.REMOTE)],
                                  "stdout_sha256": digest(stdout), "finished_at_utc": finished,
                                  "note": "TEST WALK synthetic probe from prr_1215 without our processes"})
    write(target / "INSPECTION.json", {"probe_label": label, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
                                       "inspected_by": "Claude Opus 5.5 (TEST WALK)"})
    return target.parent


def synthetic_clock(w, label):
    root = w / "clocks"
    attempt = root / label / "CLOCK_MEASURE_ATTEMPT1"
    t = now()
    measurement = {"contract_id": c.CONTRACT, "local_before_utc": t.isoformat(),
                   "measured_at_utc": (t + timedelta(seconds=0.5)).isoformat(), "round_trip_seconds": 1.0,
                   "schema": "skillformer_server_clock_offset_measurement_v1", "server_clock_offset_seconds": -161,
                   "server_output": "TEST"}
    write(attempt / "clock_measurement.json", measurement)
    summary = write(attempt / "SUMMARY.json", {"status": "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE", "result": measurement})
    policy = json.loads(policy_copy(w).read_bytes())
    policy[label] = {"schema": "skillformer_reusable_clock_measurement_action_v1", "bound_entry_name": label,
                     "bound_record_root": str((root / label).resolve()), "status": "RESULT_PASS_RECORDED",
                     "result_status": "PASS", "execution_forbidden": True, "attempts_started": 1,
                     "result_history": [{"result_status": "PASS", "summary_sha256": summary["sha256"]}]}
    policy_copy(w).write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    return root


def run(label, action, vpn_label):
    w = folder(label)
    payloads = w / "payloads"
    payloads.mkdir(exist_ok=True)
    tag = action.upper()
    probe_root = synthetic_probe(w, "TESTPRB_" + tag)
    clock_root = synthetic_clock(w, "TESTCLK_" + tag)
    if action == "launch":  # the upload walk failed at SSH by design; the copy records the bundle as uploaded
        policy = json.loads(policy_copy(w).read_bytes())
        up = json.loads((w / "bindings/UPLOAD_FINAL.json").read_bytes())
        policy[c.BUNDLE] = {"status": "PASS", "completed_action": "upload", "remote_root": up["remote_root"],
                            "file_sha256": c.file_shas(up["payload"]["files"]), "execution_forbidden": True,
                            "TEST_WALK_SYNTHETIC": True}
        policy_copy(w).write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    def popen(argv, **kwargs):
        (payloads / (tag + "_argv.json")).write_text(json.dumps([str(a) for a in argv]))
        return subprocess.Popen([sys.executable, "-I", "-c", STUB, str(payloads / (tag + "_payload.bin"))], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        if str(ex.RUNNER) in [str(a) for a in argv]:
            import a4_action_runner_v24 as runner
            args = [str(a) for a in argv][[str(a) for a in argv].index(str(ex.RUNNER)) + 1:]
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = runner.main(args, popen=popen)
            return subprocess.CompletedProcess(argv, code, out.getvalue().encode(), err.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    import amended_state_v1 as amended
    manifest = json.loads((w / "bindings/MANIFEST.json").read_bytes())
    pinned = json.loads(Path(manifest["amended_state"]["path"]).read_bytes())
    amended.decide = lambda policy_path, record_root=None: pinned  # TEST: the real classifier needs the real readback
    review = w / "review" / "RESPONSE_TEXT.md"
    code = ex.main(action, str(review), "TESTPRB_" + tag, vpn_label, "TESTCLK_" + tag, policy_path=policy_copy(w),
                   process=process, out_root=w / "EXECUTION", bindings=w / "bindings", probe_root=probe_root,
                   vpn_root=ex.VPNS, clock_root=clock_root)
    print("executor exit", code)


def check(label):
    w = folder(label)
    policy = json.loads(policy_copy(w).read_bytes())
    view = {k: {f: v.get(f) for f in ("status", "remote_occupancy", "completed_action", "attempts_started")}
            for k, v in policy.items() if k.startswith("a4_dr_")}
    print(json.dumps(view, indent=1))
    for p in sorted((w / "payloads").glob("*_payload.bin")):
        raw = p.read_bytes()
        print(p.name, len(raw), {name: (name.encode() in raw) for name in
                                 ("a4_detached_remote_v16", "a4_detached_supervisor_v15", "diag_rerun", "a4_dr_bundle")})
    record_root = HERE / "test-evidence" / ("walk_" + label) / "bindings" / "A4_ACTIONS"
    r2 = json.loads((w / "bindings/READBACK_R2_FINAL.json").read_bytes())
    try:
        c.check_readback_sequence(policy, r2, "init", record_root)
        print("r2 init eligible: yes")
    except ValueError as exc:
        print("r2 init eligible: no:", exc)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "prepare":
        prepare(sys.argv[2])
    elif mode == "run":
        run(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        check(sys.argv[2])
