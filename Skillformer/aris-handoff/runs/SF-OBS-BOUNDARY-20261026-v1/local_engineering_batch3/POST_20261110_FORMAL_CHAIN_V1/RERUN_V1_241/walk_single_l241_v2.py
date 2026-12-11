# -*- coding: utf-8 -*-
"""Single-approval LAUNCH walk for qout1003 k=1, v2 (TEST ONLY; policy COPY; 241 site profile; no server contact).

v1 (walk_single_l241_v1, CODEX_REVIEW_ATTEMPT3: BLOCK) copied the member's bindings into a new folder. The copied
readback plans kept payload.target_plan.path = BATCH_LIVE5/B_qout1003/LAUNCH_FINAL.json, while a launch from the new
folder registers that folder's LAUNCH_FINAL.json in the policy entry; readback_target and check_readback_sequence
compare the whole pin (path and SHA), so the approved readbacks would fail after the launch.

v2 fixes the cause, not the symptom: the bindings are GENERATED (not copied) into the folder that will launch, by the
same code and spec values that built the member (prepare_rerun_v1.batch_item with BATCH_LIVE5's spec and the same
amended_state output). Every pin inside the plans then names that folder: the launch plan's manifest and task files,
and each readback's target_plan. No member record is ever made for this folder (BATCH_SPEC_REF.json exists only because
batch_item writes it; only `member` reads it). The scope note is appended to the draft.

required_files (review coverage) also covers every LOCAL file pinned at any depth in the four plans' payloads under the
exact pinned path string, with its bytes checked, and each pinned manifest's amended_state with its bytes checked; a
pin is remote only if it is a POSIX absolute path (server side); a Windows path whose file is missing raises.

`build <label>`: policy copy; bindings generated into test-evidence/wl_<label>/single; synthetic review and token
(TEST); the real finalize.
`run <label> <vpn_label>`: the launch as in v1 (real probe tool replaying the real q9r1_p bytes, real clock tool with an
injected date, real VPN record, real executor v14, real gate init/open on the copy, real runner up to an injected SSH
Popen exiting 255), THEN the readback binding checks on the copy's launch entry produced by this same walk, unpatched:
check_rerun_approval (r1-r3, the walk's single record), readback_target (r1-r3) and check_readback_sequence (r1, phase
init), each expected to pass; negative controls expected to refuse: the member's readback plans
(BATCH_LIVE5/B_qout1003) and v1's copied readback plans (BATCH_LIVE5/B_qout1003s).
Declared patch (as in v1): amended_state for the launch is decided on the LIVE policy (read-only), the call the real
run makes. The readback checks are pure functions of the copy policy and the plans; nothing is patched there.
usage: python -I -B walk_single_l241_v2.py build <label>
       python -I -B walk_single_l241_v2.py run <label> <vpn_label>     (within 3 min of the real VPN record)
"""
from __future__ import annotations

import contextlib
import io
import json
import re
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

SPEC = HERE / "BATCH_LIVE5" / "batch" / "RERUN_BATCH_SPEC.json"
STATE = HERE / "BATCH_LIVE5" / "STATE3.json"  # amended_state after a4_dr_qout1002_r1: NEXT_ATTEMPT(qout1003, 1)
MEMBER = HERE / "BATCH_LIVE5" / "B_qout1003"
V1_COPY = HERE / "BATCH_LIVE5" / "B_qout1003s"
ENTRY = "a4_dr_qout1003"
PROBE_SOURCE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/q9r1_p/stdout.txt"  # real, 08:11Z
PLANS = ("LAUNCH_FINAL.json", "READBACK_R1_FINAL.json", "READBACK_R2_FINAL.json", "READBACK_R3_FINAL.json")
WINDOWS_PATH = re.compile(r"^[A-Za-z]:[\\/]")
SCOPE_NOTE = (
    "\n\n本次请求的范围（2026-11-13，用户要求尽快启动 qout1003）：amended_state 在 qout1002 readback 后给出 "
    "NEXT_ATTEMPT(qout1003, 1)，成员 B_qout1003 已在 BATCH_LIVE5 下登记。它的启动探测（批次槽位 "
    "BATCH_CALLS/%s/a1_probe，q10l_p）显示另一主线 CL131 的父进程 sh（未归属），执行器 P1 规则拒绝；槽位不释放、"
    "不重试，按 RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7，该启动不在批次下运行。本批准用于这个 run 的 launch 和 "
    "readback r1–r3，绑定由生成成员的同一代码和同一规格参数（prepare_rerun_v1 batch-item）直接生成在本文件夹，"
    "因此计划内的所有钉住路径（manifest、任务文件、各 readback 的 target_plan）都指向本文件夹；本文件夹不生成成员"
    "记录（BATCH_SPEC_REF.json 仅因 batch-item 写入而存在）。批次的时钟槽位未调用，批次下不再对该项做任何调用。"
    "启动使用新的单次探测、VPN 记录和时钟，探测必须不含未识别的同账号进程。" % ENTRY)


def build_bindings(dst):
    """Single-approval bindings generated into `dst` by prepare_rerun_v1.batch_item (BATCH_LIVE5 spec, the same
    amended_state output), then the scope note appended to the draft. Returns dst."""
    dst = Path(dst)
    c.require(not dst.exists(), "the bindings folder must be new")
    prep.batch_item(str(SPEC), str(STATE), str(dst))
    draft = (dst / "APPROVAL_REQUEST_DRAFT.md").read_text(encoding="utf-8")
    (dst / "APPROVAL_REQUEST_DRAFT.md").write_bytes((draft + SCOPE_NOTE).encode("utf-8"))
    return dst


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


def local_pin(path_text, sha):
    """A local (Windows) pin must name an existing file with these bytes."""
    path = Path(path_text)
    c.require(path.is_file(), "a local plan pin names a missing file: %s" % path_text)
    c.require(c.sha(path) == sha, "a local plan pin differs from its file: %s" % path_text)


def required_files(b):
    """walk_single_rb241_v1.required_files plus every local file pinned in the four plans' payloads, keyed by the
    exact pinned path string, bytes checked; each pinned manifest's amended_state, bytes checked. Returns (files,
    remote pins). A pin is remote only if it is a POSIX absolute path; any other non-Windows path raises."""
    req = rb.required_files(b)
    remote = []
    for name in PLANS:
        plan = json.loads((Path(b) / name).read_bytes())
        for p in pins_in(plan.get("payload", {})):
            if p["path"].startswith("/"):
                remote.append(p["path"])
                continue
            c.require(WINDOWS_PATH.match(p["path"]) is not None, "a plan pin is neither local nor remote: %s" % p["path"])
            local_pin(p["path"], p["sha256"])
            req[p["path"]] = p["sha256"]
            if Path(p["path"]).name == "MANIFEST.json":
                state = json.loads(Path(p["path"]).read_bytes())["amended_state"]
                local_pin(state["path"], state["sha256"])
                req[state["path"]] = state["sha256"]
    return req, sorted(set(remote))


def pin_paths_inside(b):
    """Every local pin path inside the four plans, and whether it lies under the bindings folder."""
    root = str(Path(b).resolve())
    out = {}
    for name in PLANS:
        plan = json.loads((Path(b) / name).read_bytes())
        out[name] = sorted({(p["path"], p["path"].startswith(root)) for p in pins_in(plan.get("payload", {}))
                            if not p["path"].startswith("/")})
    return out


def folder(label):
    return HERE / "test-evidence" / ("wl_" + label)


def build(label):
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    (w / "policy.json").write_bytes(c.LIVE_POLICY.read_bytes())
    b = build_bindings(w / "single")
    review = w / "review"
    files, remote = required_files(b)
    rb.write(review / "REQUEST_RECORD.json", {"files": files, "note": "TEST WALK synthetic review"})
    review_pin = rb.write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\nREVIEWED_REQUEST_SHA256: "
                          + c.sha(review / "REQUEST_RECORD.json").encode() + b"\n\nTEST WALK synthetic review.\n")
    request_pin = {"path": str((review / "REQUEST_RECORD.json").resolve()), "sha256": c.sha(review / "REQUEST_RECORD.json")}
    prep.finalize(b, review)
    text = (b / "APPROVAL_REQUEST_TEXT.md").read_text(encoding="utf-8")
    shas = {k: c.sha(b / f) for k, f in zip(("launch", "readback1", "readback2", "readback3"), PLANS)}
    asked = now() - timedelta(minutes=2)
    manifest = json.loads((b / "MANIFEST.json").read_bytes())
    rb.write(b / ex.RERUN_APPROVAL, {
        "schema": c.RERUN_APPROVAL_SCHEMA, "run_id": manifest["run_id"], "k": manifest["k"],
        "manifest_sha256": c.sha(b / "MANIFEST.json"), "plan_sha256": shas, "request_verbatim": text,
        "user_reply_verbatim": c.approval_token(c.approval_body(text)), "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=30)).isoformat(), "review_response": review_pin,
        "review_request": request_pin, "reviewer": "TEST WALK synthetic"})
    inside = pin_paths_inside(b)
    print(json.dumps({"walk": str(w), "plans": shas, "required_files": len(files), "pins_remote": remote,
                      "all_local_pins_inside_bindings": all(ok for v in inside.values() for _, ok in v)}, indent=1))


def readback_checks(policy, b, record, record_root):
    """The readback binding checks on the copy's launch entry, unpatched. Returns rows (case, expected, outcome)."""
    rows = []

    def case(name, expected, call):
        try:
            call()
            got = "PASS"
        except (ValueError, KeyError, TypeError) as exc:
            got = "REFUSED: " + str(exc)[:160]
        rows.append({"case": name, "expected": expected, "got": got, "ok": got.startswith(expected)})

    for i, name in enumerate(PLANS[1:], 1):
        plan_pin = {"path": str((b / name).resolve()), "sha256": c.sha(b / name)}
        plan = c.load_plan(plan_pin)
        case("approval r%d (own)" % i, "PASS", lambda p=plan, s=plan_pin["sha256"]: c.check_rerun_approval(record, p, s))
        case("readback_target r%d (own)" % i, "PASS", lambda p=plan: c.readback_target(policy, p))
    r1 = c.load_plan({"path": str((b / PLANS[1]).resolve()), "sha256": c.sha(b / PLANS[1])})
    case("readback_sequence r1 init (own)", "PASS", lambda: c.check_readback_sequence(policy, r1, "init", record_root))
    for label, other in (("member B_qout1003", MEMBER), ("v1 copy B_qout1003s", V1_COPY)):
        o = json.loads((other / PLANS[1]).read_bytes())
        case("readback_target r1 (%s)" % label, "REFUSED", lambda p=o: c.readback_target(policy, p))
        case("readback_sequence r1 init (%s)" % label, "REFUSED",
             lambda p=o: c.check_readback_sequence(policy, p, "init", record_root))
    return rows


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
    record = json.loads((b / ex.RERUN_APPROVAL).read_bytes())
    with patch.object(amended, "decide", live_decide):
        code = ex.main("launch", record["review_response"]["path"], pl, vpn_label, cl, policy_path=w / "policy.json",
                       process=process, out_root=w / "EXECUTION", bindings=b, probe_root=ex.PROBES,
                       vpn_root=ex.VPNS, clock_root=clock_tool.ROOT, monitor_root=HERE / "MONITORS",
                       calls_root=w / "calls")
    steps = []
    for f in sorted((w / "EXECUTION").rglob("STEPS.json")):
        steps += [(s["step"], s["outcome"], s.get("error")) for s in json.loads(f.read_bytes())]
    out.update(executor_exit=code, counts=counts, steps=[s[:2] for s in steps],
               not_ok=[s for s in steps if s[1] != "OK"][-6:],
               reached=[s[0] for s in steps if s[0] in ("approval_precheck", "init", "open", "runner")])
    policy = json.loads((w / "policy.json").read_bytes())
    entry = policy.get(ENTRY) or {}
    out["copy_policy_entry"] = {k: entry.get(k) for k in ("status", "completed_action", "remote_occupancy", "plan")}
    out["launch_entry_plan_is_own"] = entry.get("plan") == {"path": str((b / PLANS[0]).resolve()),
                                                            "sha256": c.sha(b / PLANS[0])}
    out["readback_checks"] = readback_checks(policy, b, record, w / "EXECUTION")
    out["readback_checks_all_as_expected"] = all(r["ok"] for r in out["readback_checks"])
    rb.write(w / "WALK_RESULT.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    c.require(counts["action_ssh"] == 1 and "runner" in out["reached"], "the launch did not reach the injected SSH")
    c.require(out["launch_entry_plan_is_own"] and out["readback_checks_all_as_expected"],
              "the readback binding checks did not behave as expected")


if __name__ == "__main__":
    if sys.argv[1:2] == ["build"]:
        build(sys.argv[2])
    elif sys.argv[1:2] == ["run"]:
        run(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
