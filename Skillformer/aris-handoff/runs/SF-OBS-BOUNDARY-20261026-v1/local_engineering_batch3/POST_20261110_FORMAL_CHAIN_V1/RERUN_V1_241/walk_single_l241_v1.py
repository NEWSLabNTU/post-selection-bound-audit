# -*- coding: utf-8 -*-
"""Single-approval LAUNCH walk for qout1003 k=1 (TEST ONLY; policy COPY; 241 site profile; no server contact).

Context (2026-11-13T08:17Z): amended_state gave NEXT_ATTEMPT(qout1003, 1) and the member B_qout1003 was registered
under BATCH_LIVE5. Its launch probe through the batch wrapper (slot BATCH_CALLS/a4_dr_qout1003/a1_probe, q10l_p)
completed but showed an unattributed same-account process (2623702 `sh /home/thsxw/cl131/.../run.sh`, the parent of
an other-mainline CPU job), which the executor's parse_probe P1 rule refuses. The slot is never released or retried,
so by RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7 the launch does not run under the batch; the user decides. The user wants the
launch as soon as the CL131 job ends; the route is the per-rerun user approval (RERUN_APPROVAL_SCHEMA), as for the
qout1001 readbacks (walk_single_rb241_v1, CODEX_REVIEW_ATTEMPT2 PASS), now for the launch and its readbacks r1-r3.

`build`: a copy of the live policy; single bindings from BATCH_LIVE5/B_qout1003 by build_single (every file except the
member record, the spec reference and any request text; the launch scope note appended to the draft); a synthetic
review (TEST) covering the executor's required files and every plan; the real finalize; a synthetic token reply (TEST).
`run`: the real probe tool replaying the real 241 probe q9r1_p output (08:11Z: no process of ours, CL129 only); the
real clock tool with an injected `date`; a real VPN record (argument); the real executor v14 for the launch; the real
gate child (init, open) on the copy; the real runner in-process up to an injected SSH Popen that exits 255.
Declared test patch (as in walk_single_rb241_v1): amended_state is decided on the LIVE policy and record root
(read-only), the exact call the real run makes.
usage: python -I -B walk_single_l241_v1.py build <label>
       python -I -B walk_single_l241_v1.py run <label> <vpn_label>     (within 3 min of the real VPN record)
"""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v14 as ex  # noqa: E402
import prepare_rerun_v1 as prep  # noqa: E402
import amended_state_v1 as amended  # noqa: E402
import walk_single_rb241_v1 as rb  # noqa: E402  (write, required_files, STUB: unchanged)

c = ex.c
from a4_action_wire_v3 import digest, now  # noqa: E402

SOURCE = HERE / "BATCH_LIVE5" / "B_qout1003"
ENTRY = "a4_dr_qout1003"
PROBE_SOURCE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/q9r1_p/stdout.txt"  # real, 08:11Z
SKIP = {"RERUN_APPROVAL.json", "BATCH_SPEC_REF.json", "APPROVAL_REQUEST_TEXT.md"}
SCOPE_NOTE = (
    "\n\n本次请求的范围（2026-11-13，用户要求尽快启动 qout1003）：amended_state 在 qout1002 readback 后给出 "
    "NEXT_ATTEMPT(qout1003, 1)，成员 B_qout1003 已在 BATCH_LIVE5 下登记。它的启动探测（批次槽位 "
    "BATCH_CALLS/%s/a1_probe，q10l_p）显示另一主线 CL131 的父进程 sh（未归属），执行器 P1 规则拒绝；槽位不释放、"
    "不重试，按 RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7，该启动不在批次下运行。本批准用于这个 run 的 launch 和 "
    "readback r1–r3，计划与批次成员 B_qout1003 中的计划逐字节相同（SHA 不变）；批次的时钟槽位未调用，批次下不再对 "
    "该项做任何调用。启动使用新的单次探测、VPN 记录和时钟，探测必须不含未识别的同账号进程。" % ENTRY)


def build_single(src, dst):
    """Single-approval bindings from a batch member's bindings: the same plan files (byte-identical), window,
    coexistence records, manifest, state and task controls; no member record; the launch scope note on the draft."""
    src, dst = Path(src), Path(dst)
    dst.mkdir(parents=True, exist_ok=False)
    for path in sorted(src.iterdir()):
        if path.name in SKIP:
            continue
        if path.is_dir():
            shutil.copytree(path, dst / path.name)
        else:
            (dst / path.name).write_bytes(path.read_bytes())
    draft = (dst / "APPROVAL_REQUEST_DRAFT.md").read_text(encoding="utf-8")
    (dst / "APPROVAL_REQUEST_DRAFT.md").write_bytes((draft + SCOPE_NOTE).encode("utf-8"))
    return dst


PLANS = ("LAUNCH_FINAL.json", "READBACK_R1_FINAL.json", "READBACK_R2_FINAL.json", "READBACK_R3_FINAL.json")


def pins_in(value):
    """Every {path, sha256} pin inside a plan payload, at any depth."""
    if isinstance(value, dict):
        if isinstance(value.get("path"), str) and isinstance(value.get("sha256"), str):
            yield value
        for item in value.values():
            yield from pins_in(item)
    elif isinstance(value, list):
        for item in value:
            yield from pins_in(item)


def required_files(b):
    """walk_single_rb241_v1.required_files plus every local file pinned inside the four plans' payloads, keyed by the
    path string exactly as pinned (the executor's launch check requires the launch plan's manifest pin and that
    manifest's amended_state under their pinned paths, which name the member's folder). A pin whose local file is
    missing or differs is reported, never silently dropped."""
    req = rb.required_files(b)
    remote = []
    for name in PLANS:
        plan = json.loads((Path(b) / name).read_bytes())
        for p in pins_in(plan.get("payload", {})):
            path = Path(p["path"])
            if not path.is_file():
                remote.append(p["path"])
                continue
            c.require(c.sha(path) == p["sha256"], "a plan pin differs from its file: %s" % p["path"])
            req[p["path"]] = p["sha256"]
            if path.name == "MANIFEST.json":
                state = json.loads(path.read_bytes())["amended_state"]
                req[state["path"]] = state["sha256"]
    return req, sorted(set(remote))


def folder(label):
    return HERE / "test-evidence" / ("wl_" + label)


def build(label):
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    (w / "policy.json").write_bytes(c.LIVE_POLICY.read_bytes())
    b = build_single(SOURCE, w / "single")
    review = w / "review"
    files, remote = required_files(b)
    print(json.dumps({"required_files": len(files), "pins_not_local": remote}, indent=1))
    rb.write(review / "REQUEST_RECORD.json", {"files": files, "note": "TEST WALK synthetic review"})
    review_pin = rb.write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\nREVIEWED_REQUEST_SHA256: "
                          + c.sha(review / "REQUEST_RECORD.json").encode() + b"\n\nTEST WALK synthetic review.\n")
    request_pin = {"path": str((review / "REQUEST_RECORD.json").resolve()), "sha256": c.sha(review / "REQUEST_RECORD.json")}
    prep.finalize(b, review)
    text = (b / "APPROVAL_REQUEST_TEXT.md").read_text(encoding="utf-8")
    shas = {k: c.sha(b / f) for k, f in (("launch", "LAUNCH_FINAL.json"), ("readback1", "READBACK_R1_FINAL.json"),
                                         ("readback2", "READBACK_R2_FINAL.json"), ("readback3", "READBACK_R3_FINAL.json"))}
    asked = now() - timedelta(minutes=2)
    manifest = json.loads((b / "MANIFEST.json").read_bytes())
    rb.write(b / ex.RERUN_APPROVAL, {
        "schema": c.RERUN_APPROVAL_SCHEMA, "run_id": manifest["run_id"], "k": manifest["k"],
        "manifest_sha256": c.sha(b / "MANIFEST.json"), "plan_sha256": shas, "request_verbatim": text,
        "user_reply_verbatim": c.approval_token(c.approval_body(text)), "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=30)).isoformat(), "review_response": review_pin,
        "review_request": request_pin, "reviewer": "TEST WALK synthetic"})
    same = {f: c.sha(SOURCE / f) == c.sha(b / f) for f in ("LAUNCH_FINAL.json", "READBACK_R1_FINAL.json",
                                                         "READBACK_R2_FINAL.json", "READBACK_R3_FINAL.json",
                                                         "MANIFEST.json", "WINDOW_CONFIRMATION.json")}
    print(json.dumps({"walk": str(w), "plans": shas, "byte_identical_to_member": same}, indent=1))


def run(label, vpn_label):
    import readonly_server_probe_v2 as probe_tool
    import clock241_v1 as clock_tool
    import a4_action_runner_v24 as runner
    w = folder(label)
    b = w / "single"
    stamp = time.strftime("%H%M%S")
    pl, cl = "TESTWL_P%s" % stamp, "TESTWL_C%s" % stamp
    stdout = PROBE_SOURCE.read_bytes()
    counts = {"probe_ssh": 0, "clock_ssh": 0, "action_ssh": 0}
    real_run = subprocess.run

    def probe_ssh(argv, **kwargs):
        counts["probe_ssh"] += 1
        return subprocess.CompletedProcess(argv, 0, stdout, b"")

    def clock_ssh(argv, **kwargs):
        if "date" not in " ".join(str(a) for a in argv):
            return real_run(argv, **kwargs)
        counts["clock_ssh"] += 1
        return subprocess.CompletedProcess(argv, 0, ("%.9f\n" % time.time()).encode(), b"")

    probe_tool.main(pl, runner=probe_ssh)
    rb.write(ex.PROBES / pl / "INSPECTION.json", {
        "probe_label": pl, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
        "inspected_by": "Claude Opus 5.5 (TEST WALK: real 241 probe q9r1_p output replayed through the probe tool)"})
    with patch.object(clock_tool.subprocess, "run", clock_ssh):
        clock_tool.main(cl)
    payloads = w / "payloads"
    payloads.mkdir(exist_ok=True)
    out = {"action": "launch", "probe": pl, "clock": cl, "vpn": vpn_label}

    def popen(argv, **kwargs):
        counts["action_ssh"] += 1
        return subprocess.Popen([sys.executable, "-I", "-c", rb.STUB, str(payloads / "launch_payload.bin")], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        if str(ex.RUNNER) in [str(a) for a in argv]:
            args = [str(a) for a in argv][[str(a) for a in argv].index(str(ex.RUNNER)) + 1:]
            o, e = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
                code = runner.main(args, popen=popen)
            out["runner_stderr"] = e.getvalue()[-300:]
            return subprocess.CompletedProcess(argv, code, o.getvalue().encode(), e.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    real_decide = amended.decide
    live_decide = lambda policy_path, record_root: real_decide(c.LIVE_POLICY, HERE / "A4_ACTIONS")  # declared patch
    review = json.loads((b / ex.RERUN_APPROVAL).read_bytes())["review_response"]["path"]
    with patch.object(amended, "decide", live_decide):
        code = ex.main("launch", review, pl, vpn_label, cl, policy_path=w / "policy.json", process=process,
                       out_root=w / "EXECUTION", bindings=b, probe_root=ex.PROBES, vpn_root=ex.VPNS,
                       clock_root=clock_tool.ROOT, monitor_root=HERE / "MONITORS", calls_root=w / "calls")
    steps = []
    for f in sorted((w / "EXECUTION").rglob("STEPS.json")):
        steps += [(s["step"], s["outcome"], s.get("error")) for s in json.loads(f.read_bytes())]
    out.update(executor_exit=code, counts=counts, steps=[s[:2] for s in steps],
               not_ok=[s for s in steps if s[1] != "OK"][-6:],
               reached=[s[0] for s in steps if s[0] in ("approval_precheck", "init", "open", "runner")])
    policy = json.loads((w / "policy.json").read_bytes())
    out["copy_policy_entry"] = {k: (policy.get(ENTRY) or {}).get(k) for k in ("status", "completed_action",
                                                                             "remote_occupancy")}
    rb.write(w / "WALK_RESULT.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    c.require(counts["action_ssh"] == 1 and "runner" in out["reached"], "the launch did not reach the injected SSH")


if __name__ == "__main__":
    if sys.argv[1:2] == ["build"]:
        build(sys.argv[2])
    elif sys.argv[1:2] == ["run"]:
        run(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
