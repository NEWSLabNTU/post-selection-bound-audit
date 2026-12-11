# -*- coding: utf-8 -*-
"""Batch progression walk (test only; policy COPY; amendment v5.2, RERUN_BATCH_APPROVAL_DESIGN_V4 §4 progression 2
and 3; 241 site profile, run on the local host; no server contact: every SSH hop is injected).

Positive progression (item 1 -> item 2 under one unchanged batch approval):
1. On a policy copy, the real amended_state gives the first NEXT_ATTEMPT (lraw1002, 1). The real prepare builds the
   batch spec (window listing CL125 with the user's reply record), item 1's bindings, the batch request (finalized
   after a synthetic review) and item 1's member; the reply is the token.
2. Item 1 is registered terminal (released by its r1, outcome COMPLETE) and its classification is the declared test
   input TEST_PASS_FIXTURE = PASS. amended_state's decision is not mocked: it gives NEXT_ATTEMPT(lraw1003, 1).
3. With no new reply, the real prepare builds item 2's bindings and member. Its launch then goes through:
   - the batch-call wrapper for the probe and the clock (the real tools; their SSH runner is injected and returns a
     recorded 241 probe output / the local time as the server clock);
   - the real executor v14 (a real VPN check, made just before), the real gate child (init, open, close on the copy);
   - the real runner up to transport_once, whose injected Popen saves the exact argv and payload and exits 255
     ("TEST WALK: no SSH") -- the launch is never sent.
L-failure branch (progression 3): on a second copy item 1's class is DEFINITE_FAIL; amended_state gives the next
step, NEXT_ATTEMPT(qraw1001, 1), a conditional item [L out]; its member passes under the same approval.
Test-only inputs (disclosed, under test-evidence/wb_<label>/): the original batch's classification (not read back yet:
lraw1002 一, lraw1003 二, qraw1001 一, the rest PASS), the original readback COMPLETE / task RELEASED, the bundle
PASS, item 1's terminal registration and its PASS (or DEFINITE_FAIL) classification, the synthetic review, the
operator inspection of the probe, and the injected SSH hops. The negative case (a guard-stopped item 1 gives
STOPPED_EXHAUSTED, so no item 2) is the 241 walk k8 (real readbacks).
Code review round 1 regressions (test only, same fixtures):
- `deadline`: a still-valid batch whose fixed deadline (until_utc, prepare's optional minutes) is earlier than the
  action's expiry. Case E: the executor's own check refuses. Case R: the executor's batch bound is disabled
  in-process for the executor and the gate only (a declared test patch), so the runner's real validate_approval is
  the check that must refuse. Both for item 2's launch and, after a synthetic launch registration (as in
  walk_rerun_v3), for its readback 1; every case counts the action SSH calls (0 expected).
- `seq`: on a walk whose item 2 launch went through launch2 (active, LAUNCH_UNKNOWN), policy variants: r1 closed
  READBACK_FAILED with a non-transport failure (REPORT_USER) -> the wrapper's r2 probe and clock and the monitor make
  no SSH call; no r1 -> an r3 call is refused; r1 UNRESOLVED, RUNNING_BY_READBACK or a proven transport failure ->
  the r2 probe and the monitor are allowed.
usage: python -I -B walk_batch241_v1.py prepare <label> [<until minutes>]
       python -I -B walk_batch241_v1.py launch2 <label> <vpn_label>     (within 5 min of the real VPN check)
       python -I -B walk_batch241_v1.py lfail <label>
       python -I -B walk_batch241_v1.py reglaunch <label>                (synthetic launch of item 2, 21 h ago)
       python -I -B walk_batch241_v1.py deadline <label> <action> <vpn_label> <E|R>   (action: launch | readback1)
       python -I -B walk_batch241_v1.py seq <label>
       python -I -B walk_batch241_v1.py monclock <label>      (code review round 2: re-check before the monitor SSH)
"""
from __future__ import annotations

import contextlib
import io
import json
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
import batch_call_v1 as bc  # noqa: E402

c, coexist = ex.c, ex.coexist
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

SOURCE_PROBE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/w241k8r3p"  # a real 241 probe (k8 walk)
CL125 = "task_CL125_formal_s20261007"
CLASSES = {"lraw1002": "一", "lraw1003": "二", "qraw1001": "一"}  # TEST: the original batch is not read back yet
ITEM1, ITEM2, QITEM = ("lraw1002", 1), ("lraw1003", 1), ("qraw1001", 1)
STUB = r'''
import sys
open(sys.argv[1], "wb").write(sys.stdin.buffer.read())
sys.stderr.write("TEST WALK: no SSH (injected Popen)\n")
sys.exit(255)
'''


def folder(label):
    return HERE / "test-evidence" / ("wb_" + label)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else canonical(value))
    return {"path": str(path.resolve()), "sha256": digest(path.read_bytes())}


def save_policy(path, policy):
    path.write_bytes((json.dumps(policy, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def fixture_classify(extra):
    real = amended.classify.classify

    def classify(policy_path, entry):
        if entry == c.ORIGINAL_READBACK:
            return {"readback_summary_sha256": "0" * 64, "TEST_FIXTURE": "original batch not read back yet",
                    "runs": {r: {"class": CLASSES.get(r, "PASS"), "report_user": []} for r in c.LQ_RUN_IDS}}
        if entry in extra:
            return extra[entry]
        return real(policy_path, entry)
    return patch.object(amended.classify, "classify", classify)


def decide(policy_path, record_root, extra=None):
    with fixture_classify(extra or {}):
        return amended.decide(policy_path, record_root)


def register_item1_terminal(policy, w, klass):
    """TEST: item 1 released by its r1 with outcome COMPLETE; its classification is the declared fixture."""
    identity = c.rerun_identity(ITEM1[0], ITEM1[1], c.WORK)
    b = w / "item1"
    pin = lambda p: {"path": str(p.resolve()), "sha256": c.sha(p)}  # noqa: E731
    policy[identity["entry"]] = {
        "schema": c.ENTRY_SCHEMA, "entry": identity["entry"], "plan": pin(b / "LAUNCH_FINAL.json"),
        "status": "CLOSED", "attempts_started": 1, "execution_forbidden": True, "active_action": None,
        "completed_action": "task-launch", "remote_occupancy": "RELEASED",
        "task_marker": identity["entry"] + ":1:" + "f" * 32,
        "terminal_by_readback": {"readback_entry": identity["readbacks"][0], "outcome": "COMPLETE",
                                 "summary_sha256": "0" * 64},
        "TEST_WALK_SYNTHETIC": True}
    policy[identity["readbacks"][0]] = {
        "status": "READBACK_PASS", "execution_forbidden": True, "active_action": None,
        "completed_action": "task-readback", "plan": pin(b / "READBACK_R1_FINAL.json"),
        "readback_result": {"outcome": "COMPLETE"}, "TEST_WALK_SYNTHETIC": True}
    report = {"outcome": "COMPLETE", "TEST_PASS_FIXTURE": True,
              "runs": {ITEM1[0]: {"class": klass, "report_user": []}}}
    return {identity["readbacks"][0]: report}


def prepare(label, until_minutes=None):
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    policy, _ = c.read_policy(c.LIVE_POLICY)
    policy[c.ORIGINAL_READBACK] = {"status": "READBACK_PASS", "completed_action": "task-readback",
                                   "execution_forbidden": True, "readback_result": {"outcome": "COMPLETE"},
                                   "TEST_WALK_SYNTHETIC": True}
    policy[c.ORIGINAL_TASK] = dict(policy[c.ORIGINAL_TASK], remote_occupancy="RELEASED")
    files = prep.bundle_files()
    policy[c.BUNDLE] = {"status": "PASS", "completed_action": "upload", "remote_root": c.path_for(c.WORK, c.BUNDLE),
                        "file_sha256": c.file_shas(files), "execution_forbidden": True, "TEST_WALK_SYNTHETIC": True}
    policy_path = w / "policy.json"
    save_policy(policy_path, policy)
    out = {}
    state1 = decide(policy_path, w / "item1" / "A4_ACTIONS")
    out["state1"] = {k: state1.get(k) for k in ("outcome", "run_id", "k", "candidates")}
    c.require(state1["outcome"] == "NEXT_ATTEMPT" and [state1["run_id"], state1["k"]] == list(ITEM1),
              "the first output is not NEXT_ATTEMPT(lraw1002, 1): %s" % out["state1"])
    write(w / "state1.json", state1)
    # the batch: window listing CL125 with the user's reply record, spec, item 1, synthetic review, request, approval
    batch = w / "batch"
    reply_raw = (c.B3 / "POST_20261110_SITE241_V1" / "CL125_COEXISTENCE_USER_REPLY_V1.md").read_bytes()
    write(batch / ("COEXISTENCE_%s_REPLY.md" % CL125), reply_raw)
    write(batch / ("COEXISTENCE_%s_DECISION.json" % CL125), {
        "schema": coexist.RECORD_SCHEMA, "job_key": CL125, "other_mainline_reply_sha256": coexist.sha(reply_raw),
        "decided_by": "the user, answering for the other mainline (verbatim in the reply record)",
        "authorizes": "processes of job task_CL125_formal_s20261007 running and holding GPU memory on 241 (GPU1)"})
    write(batch / ex.WINDOW_FILE, {
        "schema": coexist.WINDOW_SCHEMA, "question_verbatim": coexist.window_question([CL125]),
        "user_answer_verbatim": "168小时", "minutes": 7 * 24 * 60,
        "window_start_utc": (now() - timedelta(minutes=1)).isoformat(), "listed_gpu_jobs": [CL125]})
    auth = (now() + timedelta(hours=30)).replace(microsecond=0).isoformat()  # covers a launch (16 h + guard + W)
    until = None if until_minutes is None else (now() + timedelta(minutes=int(until_minutes))).replace(
        microsecond=0).isoformat()  # TEST: a fixed batch deadline (code review round 1 regression)
    prep.batch_spec(w / "state1.json", 4, auth, batch, with_upload=True, until=until)
    spec_path = batch / prep.BATCH_SPEC
    spec_pin = {"path": str(spec_path.resolve()), "sha256": c.sha(spec_path)}
    prep.batch_item(spec_path, w / "state1.json", str(w / "item1"))
    prep.batch_draft(spec_path, w / "item1")
    first = prep.first_plans(w / "item1")
    review = w / "review"
    request = write(review / "REQUEST_RECORD.json", {
        "files": {spec_pin["path"]: spec_pin["sha256"], **{"first_" + k: v for k, v in first.items()}},
        "note": "TEST WALK synthetic batch review"})
    write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\n\nREVIEWED_REQUEST_SHA256: " + request["sha256"].encode()
          + b"\n\nTEST WALK synthetic review (not a real review).\n")
    prep.batch_finalize(batch, review)
    text = (batch / prep.BATCH_TEXT).read_text(encoding="utf-8")
    asked = now() - timedelta(minutes=2)
    approval = write(batch / "RERUN_BATCH_APPROVAL.json", {
        "schema": c.BATCH_APPROVAL_SCHEMA, "spec": spec_pin, "first_plan_sha256": first, "request_verbatim": text,
        "user_reply_verbatim": c.approval_token(c.approval_body(text)), "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=30)).isoformat(),
        "review_response": {"path": str((review / "RESPONSE_TEXT.md").resolve()),
                            "sha256": c.sha(review / "RESPONSE_TEXT.md")},
        "review_request": request, "reviewer": "TEST WALK synthetic"})
    prep.member(w / "item1", batch / "RERUN_BATCH_APPROVAL.json")
    # item 1 terminal with the declared PASS fixture; the real amended_state picks item 2
    extra = register_item1_terminal(policy, w, "PASS")
    save_policy(policy_path, policy)
    write(w / "EXTRA_REPORTS.json", extra)
    state2 = decide(policy_path, w / "item2" / "A4_ACTIONS", extra)
    out["state2"] = {k: state2.get(k) for k in ("outcome", "run_id", "k", "candidates", "reason")}
    out["state2_lraw1002"] = state2["runs"].get("lraw1002")
    c.require(state2["outcome"] == "NEXT_ATTEMPT" and [state2["run_id"], state2["k"]] == list(ITEM2),
              "after the PASS fixture the next step is not NEXT_ATTEMPT(lraw1003, 1): %s" % out["state2"])
    write(w / "state2.json", state2)
    prep.batch_item(spec_path, w / "state2.json", str(w / "item2"))
    prep.member(w / "item2", batch / "RERUN_BATCH_APPROVAL.json")  # no new reply
    out["approval"] = approval
    out["spec"] = spec_pin
    write(w / "PREPARE.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str)[:4000])


def launch2(label, vpn_label):
    """Item 2's launch: wrapper probe and clock, then the executor, gate and runner up to the injected SSH."""
    import readonly_server_probe_v2 as probe_tool
    import clock241_v1 as clock_tool
    import a4_action_runner_v24 as runner
    w = folder(label)
    b = w / "item2"
    ledger = w / "calls"
    extra = json.loads((w / "EXTRA_REPORTS.json").read_bytes())
    stamp = time.strftime("%H%M%S")
    probe_label, clock_label = "TESTWB_P%s" % stamp, "TESTWB_C%s" % stamp
    stdout = (SOURCE_PROBE / "stdout.txt").read_bytes()
    counts = {"probe_ssh": 0, "clock_ssh": 0, "action_ssh": 0}

    def probe_ssh(argv, **kwargs):
        counts["probe_ssh"] += 1
        return subprocess.CompletedProcess(argv, 0, stdout, b"")
    out = {}
    turn = {"policy_path": w / "policy.json", "record_root": b / "A4_ACTIONS"}
    probe = (lambda lab: probe_tool.main(lab, runner=probe_ssh), lambda lab: ex.PROBES / lab / "PROBE.json")
    with fixture_classify(extra):  # the turn check: not item Q's turn (amended_state gives lraw1003) -> no SSH
        try:
            bc.test_main("probe", w / "itemq", "launch", probe_label + "Q", root=ledger, tool=probe, **turn)
            out["turn_refusal"] = "ACCEPTED (unexpected)"
        except ValueError as exc:
            out["turn_refusal"] = str(exc)
        c.require(counts["probe_ssh"] == 0, "a probe was made for an item whose turn it is not")
        out["probe"] = bc.test_main("probe", b, "launch", probe_label, root=ledger, tool=probe, **turn)
    write(ex.PROBES / probe_label / "INSPECTION.json", {
        "probe_label": probe_label, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
        "inspected_by": "Claude Opus 5.5 (TEST WALK: recorded 241 probe w241k8r3p replayed through the wrapper)"})
    real_run = subprocess.run

    def clock_ssh(argv, **kwargs):
        if "date" not in " ".join(str(a) for a in argv):
            return real_run(argv, **kwargs)
        counts["clock_ssh"] += 1
        return subprocess.CompletedProcess(argv, 0, ("%.9f\n" % time.time()).encode(), b"")

    def clock_main(lab):
        with patch.object(clock_tool.subprocess, "run", clock_ssh):
            return clock_tool.main(lab)
    with fixture_classify(extra):
        out["clock"] = bc.test_main("clock", b, "launch", clock_label, root=ledger, tool=(
            clock_main, lambda lab: clock_tool.ROOT / lab / "CLOCK_RECORD.json"), **turn)
    payloads = w / "payloads"
    payloads.mkdir(exist_ok=True)

    def popen(argv, **kwargs):
        counts["action_ssh"] += 1
        (payloads / "LAUNCH2_argv.json").write_text(json.dumps([str(a) for a in argv]), encoding="utf-8")
        return subprocess.Popen([sys.executable, "-I", "-c", STUB, str(payloads / "LAUNCH2_payload.bin")], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        if str(ex.RUNNER) in [str(a) for a in argv]:
            args = [str(a) for a in argv][[str(a) for a in argv].index(str(ex.RUNNER)) + 1:]
            o, e = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
                code = runner.main(args, popen=popen)
            return subprocess.CompletedProcess(argv, code, o.getvalue().encode(), e.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)
    review = json.loads((w / "batch" / "RERUN_BATCH_APPROVAL.json").read_bytes())["review_response"]["path"]
    with fixture_classify(extra):  # the executor's launch precheck recomputes amended_state on the copy
        code = ex.main("launch", review, probe_label, vpn_label, clock_label, policy_path=w / "policy.json",
                       process=process, out_root=w / "EXECUTION", bindings=b, probe_root=ex.PROBES,
                       vpn_root=ex.VPNS, clock_root=clock_tool.ROOT, calls_root=ledger)
    policy = json.loads((w / "policy.json").read_bytes())
    entry = c.rerun_identity(ITEM2[0], ITEM2[1], c.WORK)["entry"]
    out["executor_exit"] = code
    out["counts"] = counts
    out["entry"] = {k: (policy.get(entry) or {}).get(k) for k in ("status", "remote_occupancy", "completed_action",
                                                                 "attempts_started", "execution_forbidden")}
    payload = payloads / "LAUNCH2_payload.bin"
    out["payload"] = {"bytes": payload.stat().st_size, "sha256": c.sha(payload)} if payload.exists() else None
    argv = json.loads((payloads / "LAUNCH2_argv.json").read_text(encoding="utf-8")) if counts["action_ssh"] else None
    out["argv_tail"] = argv[-1][:200] if argv else None
    out["plan_entry_in_payload"] = bool(payload.exists() and entry.encode() in payload.read_bytes())
    runs = sorted((w / "EXECUTION" / entry).glob("R*"))
    out["execution"] = str(runs[-1]) if runs else None
    write(w / "LAUNCH2.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))


def lfail(label):
    """Progression 3: item 1 DEFINITE_FAIL on a second copy -> NEXT_ATTEMPT(qraw1001, 1), a conditional item."""
    w = folder(label)
    policy = json.loads((w / "policy.json").read_bytes())
    item1 = c.rerun_identity(ITEM1[0], ITEM1[1], c.WORK)["entry"]
    keep = {k: v for k, v in policy.items() if not k.startswith(c.rerun_identity(ITEM2[0], 1, c.WORK)["entry"])}
    c.require(item1 in keep, "item 1's registration is missing")
    path = w / "policy_lfail.json"
    save_policy(path, keep)
    extra = {k: dict(v, runs={ITEM1[0]: {"class": "DEFINITE_FAIL", "report_user": []}})
             for k, v in json.loads((w / "EXTRA_REPORTS.json").read_bytes()).items()}
    state = decide(path, w / "itemq" / "A4_ACTIONS", extra)
    out = {"state": {k: state.get(k) for k in ("outcome", "run_id", "k", "candidates", "reason")}}
    c.require(state["outcome"] == "NEXT_ATTEMPT" and [state["run_id"], state["k"]] == list(QITEM),
              "after L's definite failure the next step is not NEXT_ATTEMPT(qraw1001, 1): %s" % out["state"])
    write(w / "state_q.json", state)
    spec_path = w / "batch" / prep.BATCH_SPEC
    spec = json.loads(spec_path.read_bytes())
    out["spec_item"] = next(i for i in spec["items"] if i[:2] == list(QITEM))
    prep.batch_item(spec_path, w / "state_q.json", str(w / "itemq"))
    prep.member(w / "itemq", w / "batch" / "RERUN_BATCH_APPROVAL.json")
    member = json.loads((w / "itemq" / ex.RERUN_APPROVAL).read_bytes())
    accepted = []
    for name in ("LAUNCH_FINAL.json", "READBACK_R1_FINAL.json"):
        p = w / "itemq" / name
        c.check_rerun_approval(member, c.load_plan({"path": str(p.resolve()), "sha256": c.sha(p)}), c.sha(p))
        accepted.append(name)
    out["accepted_under_same_approval"] = accepted
    write(w / "LFAIL.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))


def preapproval_record(batch, review):
    """Amendment v5.3: the batch approval resting on the user's pinned standing pre-approval. The request text is the
    finalized body; after the marker it states the pre-approval basis (no token reply was asked or given)."""
    finalized = (batch / prep.BATCH_TEXT).read_text(encoding="utf-8")
    body = finalized.split(c.APPROVAL_MARKER)[0]
    text = body + c.APPROVAL_MARKER + ("批准依据：用户 2026-11-12 约 00:15（台北时间）的预先批准，原话存于 %s（SHA %s）；"
                                       "本请求不要求口令回复（修订 v5.3）。\n" % (c.PREAPPROVAL_FILE, c.PREAPPROVAL_SHA))
    c.approval_body(text)
    approval = json.loads((batch / "RERUN_BATCH_APPROVAL.json").read_bytes())
    return {"schema": c.BATCH_PREAPPROVAL_SCHEMA, "spec": approval["spec"],
            "first_plan_sha256": approval["first_plan_sha256"], "request_verbatim": text,
            "user_reply_verbatim": c.PREAPPROVAL_VERBATIM, "requested_at_utc": now().isoformat(),
            "replied_at_utc": c.PREAPPROVAL_AT, "review_response": approval["review_response"],
            "review_request": approval["review_request"], "reviewer": approval["reviewer"],
            "preapproval": {"path": str((c.B3 / c.PREAPPROVAL_FILE).resolve()), "sha256": c.PREAPPROVAL_SHA}}


def prepare_pre(label):
    """Walk with the batch approval replaced by the pre-approval record (fable-5.2 review of v5.3, note 4): members of
    items 1 and 2 are rebuilt from it by prep.member, so launch2/seq/lfail exercise the chain with a v5.3 record."""
    prepare(label)
    w = folder(label)
    batch = w / "batch"
    write(batch / "RERUN_BATCH_APPROVAL_PRE.json", preapproval_record(batch, w / "review"))
    for item in ("item1", "item2"):
        (w / item / ex.RERUN_APPROVAL).unlink()
        prep.member(w / item, batch / "RERUN_BATCH_APPROVAL_PRE.json")
    (batch / "RERUN_BATCH_APPROVAL.json").rename(batch / "RERUN_BATCH_APPROVAL_TOKEN_UNUSED.json")
    (batch / "RERUN_BATCH_APPROVAL_PRE.json").rename(batch / "RERUN_BATCH_APPROVAL.json")
    print(json.dumps({"walk": str(w), "approval": "pre-approval (v5.3)"}))


# ------------------------------------------------------------------ live-copy walk (fable-5.2 review, BATCH_LIVE2)
LIVE_CLASSES = c.HERE.parent / "RERUN_V1" / "BATCH_CLASSIFY_ORIGINAL_20261112.json"  # the real certified classification
LIVE_SPEC_DIR = c.HERE / "BATCH_LIVE2" / "batch"


def live_classify():
    """The original classification = the real certified one (v23 record_path refuses policy copies outside
    test-evidence, so the original-site classifier cannot run on a copy); every other entry is classified for real."""
    real = amended.classify.classify
    report = json.loads(LIVE_CLASSES.read_bytes())

    def classify(policy_path, entry):
        return report if entry == c.ORIGINAL_READBACK else real(policy_path, entry)
    return patch.object(amended.classify, "classify", classify)


def live_prepare(label):
    """A copy of the live policy, unchanged (original readback UNRESOLVED + certified, original task LAUNCHED, no
    bundle entry); the window and job records of BATCH_LIVE2; a test spec, item-1 bindings item1 and item1r, a
    synthetic review and a token approval."""
    import shutil
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    policy, _ = c.read_policy(c.LIVE_POLICY)
    save_policy(w / "policy.json", policy)
    with live_classify():
        state = amended.decide(w / "policy.json", w / "item1" / "A4_ACTIONS")
    c.require(state["outcome"] == "NEXT_ATTEMPT" and [state["run_id"], state["k"]] == ["qraw1002", 1],
              "the live copy's first step differs: %s" % state.get("outcome"))
    write(w / "state1.json", state)
    batch = w / "batch"
    batch.mkdir()
    for f in LIVE_SPEC_DIR.iterdir():
        if f.name == "WINDOW_CONFIRMATION.json" or f.name.startswith("COEXISTENCE_"):
            shutil.copyfile(f, batch / f.name)
    auth = json.loads((LIVE_SPEC_DIR / prep.BATCH_SPEC).read_bytes())["auth_expires_at"]
    prep.batch_spec(w / "state1.json", 4, auth, batch, with_upload=True)
    spec_path = batch / prep.BATCH_SPEC
    spec_pin = {"path": str(spec_path.resolve()), "sha256": c.sha(spec_path)}
    for item in ("item1", "item1r"):
        prep.batch_item(spec_path, w / "state1.json", str(w / item))
    prep.batch_draft(spec_path, w / "item1")
    first = prep.first_plans(w / "item1")
    review = w / "review"
    request = write(review / "REQUEST_RECORD.json", {
        "files": {spec_pin["path"]: spec_pin["sha256"], **{"first_" + k: v for k, v in first.items()}},
        "note": "TEST WALK synthetic batch review (live copy)"})
    write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\n\nREVIEWED_REQUEST_SHA256: " + request["sha256"].encode()
          + b"\n\nTEST WALK synthetic review (not a real review).\n")
    prep.batch_finalize(batch, review)
    text = (batch / prep.BATCH_TEXT).read_text(encoding="utf-8")
    asked = now() - timedelta(minutes=2)
    write(batch / "RERUN_BATCH_APPROVAL.json", {
        "schema": c.BATCH_APPROVAL_SCHEMA, "spec": spec_pin, "first_plan_sha256": first, "request_verbatim": text,
        "user_reply_verbatim": c.approval_token(c.approval_body(text)), "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=30)).isoformat(),
        "review_response": {"path": str((review / "RESPONSE_TEXT.md").resolve()), "sha256": c.sha(review / "RESPONSE_TEXT.md")},
        "review_request": request, "reviewer": "TEST WALK synthetic"})
    prep.member(w / "item1", batch / "RERUN_BATCH_APPROVAL.json")
    print(json.dumps({"walk": str(w), "state": state["outcome"],
                      "original_task": policy[c.ORIGINAL_TASK].get("remote_occupancy")}))


def live_action(label, action, vpn_label, item="item1", policy_name="policy.json"):
    """One action on the live copy: wrapper probe and clock (real tools, injected SSH), the real executor, the real
    gate child, the runner in-process to an injected SSH Popen that saves the payload and exits 255."""
    import readonly_server_probe_v2 as probe_tool
    import clock241_v1 as clock_tool
    import a4_action_runner_v24 as runner
    w = folder(label)
    b = w / item
    ledger = w / ("calls_" + action + "_" + item)
    stamp = time.strftime("%H%M%S")
    pl, cl = "TESTLC_P%s_%s" % (action[:2], stamp), "TESTLC_C%s_%s" % (action[:2], stamp)
    stdout = (c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/q2up_p/stdout.txt").read_bytes()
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

    def clock_main(lab):
        with patch.object(clock_tool.subprocess, "run", clock_ssh):
            return clock_tool.main(lab)
    turn = {"policy_path": w / policy_name, "record_root": b / "A4_ACTIONS"}
    out = {"action": action, "item": item}
    with live_classify():
        out["probe"] = bc.test_main("probe", b, action, pl, root=ledger, tool=(
            lambda lab: probe_tool.main(lab, runner=probe_ssh), lambda lab: ex.PROBES / lab / "PROBE.json"), **turn)
        out["clock"] = bc.test_main("clock", b, action, cl, root=ledger, tool=(
            clock_main, lambda lab: clock_tool.ROOT / lab / "CLOCK_RECORD.json"), **turn)
    write(ex.PROBES / pl / "INSPECTION.json", {
        "probe_label": pl, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
        "inspected_by": "Claude Opus 5.5 (TEST WALK live copy: recorded 241 probe q2up_p replayed through the wrapper)"})
    payloads = w / "payloads"
    payloads.mkdir(exist_ok=True)

    def popen(argv, **kwargs):
        counts["action_ssh"] += 1
        return subprocess.Popen([sys.executable, "-I", "-c", STUB, str(payloads / (action + "_payload.bin"))], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        if str(ex.RUNNER) in [str(a) for a in argv]:
            args = [str(a) for a in argv][[str(a) for a in argv].index(str(ex.RUNNER)) + 1:]
            o, e = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
                code = runner.main(args, popen=popen)
            out["runner_stderr"] = e.getvalue()[-300:]
            return subprocess.CompletedProcess(argv, code, o.getvalue().encode(), e.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)
    review = json.loads((w / "batch" / "RERUN_BATCH_APPROVAL.json").read_bytes())["review_response"]["path"]
    with live_classify():
        code = ex.main(action, review, pl, vpn_label, cl, policy_path=w / policy_name, process=process,
                       out_root=w / ("EXECUTION_" + action + "_" + item), bindings=b, probe_root=ex.PROBES,
                       vpn_root=ex.VPNS, clock_root=clock_tool.ROOT, calls_root=ledger)
    steps = steps_all(w / ("EXECUTION_" + action + "_" + item))
    out.update(executor_exit=code, counts=counts, not_ok=[s for s in steps if s[1] != "OK"][-6:],
               reached=[s[0] for s in steps if s[0] in ("policy_precheck", "init", "open", "runner")])
    write(w / ("LIVE_%s_%s.json" % (action, item)), out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    c.require(counts["action_ssh"] == 1 and "runner" in out["reached"], "the action did not reach the injected SSH")


def live_setpass(label):
    """TEST: the upload's PASS written into the live copy (the injected SSH returned 255), as walk prepare does."""
    w = folder(label)
    policy = json.loads((w / "policy.json").read_bytes())
    files = prep.bundle_files()
    policy[c.BUNDLE] = dict(policy.get(c.BUNDLE) or {}, status="PASS", completed_action="upload",
                            remote_root=c.path_for(c.WORK, c.BUNDLE), file_sha256=c.file_shas(files),
                            execution_forbidden=True, TEST_WALK_SYNTHETIC_PASS=True)
    save_policy(w / "policy.json", policy)
    print("bundle PASS written (test)")


def live_r1prep(label):
    """A second copy (policy_r1.json) with item 1's launch registered LAUNCH_UNKNOWN 21 h ago from item1r (as
    reglaunch), so readback 1 may follow without a monitor call."""
    import a4_action_runner_v24 as runner
    import secrets
    w = folder(label)
    policy = json.loads((w / "policy.json").read_bytes())
    b = w / "item1"  # item 1's own (approved) bindings; this walk copy is used for readback 1 only
    entry = c.rerun_identity("qraw1002", 1, c.WORK)["entry"]
    launch_pin = {"path": str((b / "LAUNCH_FINAL.json").resolve()), "sha256": c.sha(b / "LAUNCH_FINAL.json")}
    launch = c.load_plan(launch_pin)
    marker = entry + ":1:" + secrets.token_hex(16)
    t0 = (now() - timedelta(hours=21)).isoformat()
    summary = write(b / "A4_ACTIONS" / entry / "ATTEMPT1" / "SUMMARY.json", {
        "schema": c.SUMMARY_SCHEMA, "entry": entry, "plan_sha256": launch_pin["sha256"],
        "runner_sha256": c.sha(runner.__file__), "marker": marker, "status": "LAUNCH_UNKNOWN", "ssh_exit": None,
        "error": "TEST WALK: synthetic launch registration", "verified": {}, "stdout_sha256": None,
        "local_started_at": t0, "local_finished_at": t0, "server_started_at": None, "server_finished_at": None,
        "transport_errors": None, "streams": {n: {"captured": False, "bytes": None, "sha256": None}
                                              for n in ("stdout", "stderr")},
        "hold_released": False, "TEST_WALK_SYNTHETIC": True})
    policy[entry] = {
        "schema": c.ENTRY_SCHEMA, "entry": entry, "plan": launch_pin,
        "request": {"path": str((b / "LAUNCH_REQUEST.md").resolve()), "sha256": c.sha(b / "LAUNCH_REQUEST.md")},
        "chain_sha256": launch["chain_sha256"], "status": "LAUNCH_UNKNOWN", "attempts_started": 1,
        "remote_root": launch["remote_root"], "execution_forbidden": True, "active_action": None,
        "active_approval": None, "planned_action": "task-launch", **{k: False for k in c.ALL_AUTH},
        "task_marker": marker, "remote_occupancy": "LAUNCH_UNKNOWN", "result_summary_sha256": summary["sha256"],
        "completed_action": "task-launch", "hold_released_by_gate": False, "TEST_WALK_SYNTHETIC": True}
    save_policy(w / "policy_r1.json", policy)
    print("policy_r1 written")


def live_neg(label):
    """Negative: with the certification record hidden, conflict and the executor's precheck refuse (no subprocess)."""
    import original_certification_v1 as certification
    w = folder(label)
    policy = json.loads((w / "policy.json").read_bytes())
    lp = w / "item1" / "LAUNCH_FINAL.json"
    launch = c.load_plan({"path": str(lp.resolve()), "sha256": c.sha(lp)})
    out = {}
    c.conflict(policy, launch)
    out["conflict_with_certification"] = "accepted"
    procs = []
    review = json.loads((w / "batch" / "RERUN_BATCH_APPROVAL.json").read_bytes())["review_response"]["path"]
    with patch.object(certification, "RECORD", w / "NO_CERTIFICATION.json"):
        try:
            c.conflict(policy, launch)
            out["conflict_without_certification"] = "ACCEPTED (unexpected)"
        except ValueError as exc:
            out["conflict_without_certification"] = "refused: " + str(exc)[:100]
        with live_classify():
            code = ex.main("launch", review, "NOPROBE", "NOVPN", "NOCLOCK", policy_path=w / "policy.json",
                           process=lambda *a, **k: procs.append(a), out_root=w / "EXECUTION_neg",
                           bindings=w / "item1", probe_root=w / "noprobes", vpn_root=w / "novpn",
                           clock_root=w / "noclock", calls_root=w / "calls_neg")
    out["executor_without_certification"] = {"exit": code, "subprocesses": len(procs),
                                             "not_ok": [s for s in steps_all(w / "EXECUTION_neg") if s[1] != "OK"]}
    write(w / "LIVE_NEG.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    c.require(out["conflict_without_certification"].startswith("refused") and code != 0 and not procs,
              "negative case differs")


def reglaunch(label):
    """TEST (as walk_rerun_v3): item 2's launch registered LAUNCH_UNKNOWN 21 h ago (beyond its launch window), so
    readback 1 may follow without a monitor call. No executor, no SSH."""
    import a4_action_runner_v24 as runner
    import secrets
    w = folder(label)
    b = w / "item2"
    policy = json.loads((w / "policy.json").read_bytes())
    identity = c.rerun_identity(ITEM2[0], ITEM2[1], c.WORK)
    entry = identity["entry"]
    launch_pin = {"path": str((b / "LAUNCH_FINAL.json").resolve()), "sha256": c.sha(b / "LAUNCH_FINAL.json")}
    launch = c.load_plan(launch_pin)
    marker = entry + ":1:" + secrets.token_hex(16)
    t = (now() - timedelta(hours=21)).isoformat()
    summary = write(b / "A4_ACTIONS" / entry / "ATTEMPT1" / "SUMMARY.json", {
        "schema": c.SUMMARY_SCHEMA, "entry": entry, "plan_sha256": launch_pin["sha256"],
        "runner_sha256": c.sha(runner.__file__), "marker": marker, "status": "LAUNCH_UNKNOWN", "ssh_exit": None,
        "error": "TEST WALK: synthetic launch registration", "verified": {}, "stdout_sha256": None,
        "local_started_at": t, "local_finished_at": t, "server_started_at": None, "server_finished_at": None,
        "transport_errors": None, "streams": {n: {"captured": False, "bytes": None, "sha256": None}
                                              for n in ("stdout", "stderr")},
        "hold_released": False, "TEST_WALK_SYNTHETIC": True})
    policy[entry] = {
        "schema": c.ENTRY_SCHEMA, "entry": entry, "plan": launch_pin,
        "request": {"path": str((b / "LAUNCH_REQUEST.md").resolve()), "sha256": c.sha(b / "LAUNCH_REQUEST.md")},
        "chain_sha256": launch["chain_sha256"], "status": "LAUNCH_UNKNOWN", "attempts_started": 1,
        "remote_root": launch["remote_root"], "execution_forbidden": True, "active_action": None,
        "active_approval": None, "planned_action": "task-launch", **{k: False for k in c.ALL_AUTH},
        "task_marker": marker, "remote_occupancy": "LAUNCH_UNKNOWN", "result_summary_sha256": summary["sha256"],
        "completed_action": "task-launch", "hold_released_by_gate": False, "TEST_WALK_SYNTHETIC": True}
    save_policy(w / "policy.json", policy)
    print(json.dumps({"entry": entry, "marker": marker}))


def deadline(label, action, vpn_label, mode):
    """Code review round 1, item 1: the batch's fixed deadline bounds the action's expiry."""
    import readonly_server_probe_v2 as probe_tool
    import clock241_v1 as clock_tool
    import a4_action_runner_v24 as runner
    import a4_action_gate_v24 as gate
    w = folder(label)
    b = w / "item2"
    tag = "%s_%s" % ({"launch": "L", "readback1": "R1"}[action], mode)
    ledger = w / ("calls_" + tag)
    extra = json.loads((w / "EXTRA_REPORTS.json").read_bytes())
    stamp = time.strftime("%H%M%S")
    probe_label, clock_label = "TESTWD_P%s_%s" % (tag, stamp), "TESTWD_C%s_%s" % (tag, stamp)
    stdout = (SOURCE_PROBE / "stdout.txt").read_bytes()
    counts = {"action_ssh": 0}
    turn = {"policy_path": w / "policy.json", "record_root": b / "A4_ACTIONS"}
    real_run = subprocess.run

    def clock_ssh(argv, **kwargs):
        if "date" not in " ".join(str(a) for a in argv):
            return real_run(argv, **kwargs)
        return subprocess.CompletedProcess(argv, 0, ("%.9f\n" % time.time()).encode(), b"")

    def clock_main(lab):
        with patch.object(clock_tool.subprocess, "run", clock_ssh):
            return clock_tool.main(lab)
    out = {"case": tag}
    with fixture_classify(extra):
        out["probe"] = bc.test_main("probe", b, action, probe_label, root=ledger, tool=(
            lambda lab: probe_tool.main(lab, runner=lambda argv, **k: subprocess.CompletedProcess(argv, 0, stdout, b"")),
            lambda lab: ex.PROBES / lab / "PROBE.json"), **turn)
        out["clock"] = bc.test_main("clock", b, action, clock_label, root=ledger, tool=(
            clock_main, lambda lab: clock_tool.ROOT / lab / "CLOCK_RECORD.json"), **turn)
    write(ex.PROBES / probe_label / "INSPECTION.json", {
        "probe_label": probe_label, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
        "inspected_by": "Claude Opus 5.5 (TEST WALK: recorded 241 probe w241k8r3p replayed through the wrapper)"})
    real_valid = c.batch_valid_until
    fake = {"on": mode == "R"}

    def valid_until(spec, approval):  # TEST patch (mode R): the batch bound lifted for the executor and gate only
        base = real_valid(spec, approval)
        return base + timedelta(days=3) if fake["on"] else base

    def popen(argv, **kwargs):
        counts["action_ssh"] += 1
        raise OSError("TEST WALK: no SSH")

    def process(argv, capture_output=True, timeout=None, shell=False):
        argv = [str(a) for a in argv]
        o, e = io.StringIO(), io.StringIO()
        if str(ex.RUNNER) in argv:
            fake["on"] = False  # the runner checks with the real derived validity
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
                code = runner.main(argv[argv.index(str(ex.RUNNER)) + 1:], popen=popen)
            out["runner_stderr"] = e.getvalue()[-400:]
            return subprocess.CompletedProcess(argv, code, o.getvalue().encode(), e.getvalue().encode())
        if str(ex.GATE) in argv and mode == "R":  # in-process, so the test patch reaches it
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
                code = gate.main(argv[argv.index(str(ex.GATE)) + 1:])
            return subprocess.CompletedProcess(argv, code, o.getvalue().encode(), e.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)
    review = json.loads((w / "batch" / "RERUN_BATCH_APPROVAL.json").read_bytes())["review_response"]["path"]
    with fixture_classify(extra), patch.object(c, "batch_valid_until", valid_until):
        code = ex.main(action, review, probe_label, vpn_label, clock_label, policy_path=w / "policy.json",
                       process=process, out_root=w / ("EXECUTION_" + tag), bindings=b, probe_root=ex.PROBES,
                       vpn_root=ex.VPNS, clock_root=clock_tool.ROOT, calls_root=ledger)
    steps = []
    for f in (w / ("EXECUTION_" + tag)).rglob("STEPS.json"):
        steps = [(s.get("step"), s.get("outcome")) for s in json.loads(f.read_text(encoding="utf-8"))]
    texts = " ".join(f.read_text(encoding="utf-8", errors="replace")
                     for f in (w / ("EXECUTION_" + tag)).rglob("*") if f.is_file())
    out.update(executor_exit=code, counts=counts, steps=steps[-6:],
               refused_for_batch_validity=("batch validity" in texts) or ("batch validity" in out.get("runner_stderr", "")))
    c.require(counts["action_ssh"] == 0, "an action SSH call was made")
    # code review round 2 note: the refusal must be the intended one, at the intended stage
    if mode == "E":
        c.require(steps and steps[-1] == ("batch_validity", "REFUSED"), "case E: not refused at batch_validity")
    else:
        c.require("approval expiry is after the batch validity" in out.get("runner_stderr", "")
                  and ("runner", "EXITED") in [tuple(s) for s in steps_all(w / ("EXECUTION_" + tag))],
                  "case R: not refused by the runner's validate_approval for the batch validity")
    write(w / ("DEADLINE_%s.json" % tag), out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))


def steps_all(root):
    rows = []
    for f in Path(root).rglob("STEPS.json"):
        rows += [(s.get("step"), s.get("outcome")) for s in json.loads(f.read_text(encoding="utf-8"))]
    return rows


def monclock(label, run_tag="a"):
    """Code review round 2: the monitor re-checks the batch validity immediately before SSH, after its (possibly long)
    ledger verification. A controlled clock: amended_state's decision is the real one, but the clock read after it
    lies past the validity, or within the 120 s reserve, or well inside it."""
    import monitor_rerun_v1 as monitor
    w = folder(label)
    b = w / "item2"
    extra = json.loads((w / "EXTRA_REPORTS.json").read_bytes())
    base = json.loads((w / "policy.json").read_bytes())
    entry = c.rerun_identity(ITEM2[0], ITEM2[1], c.WORK)["entry"]
    r1_pin = {"path": str((b / "READBACK_R1_FINAL.json").resolve()), "sha256": c.sha(b / "READBACK_R1_FINAL.json")}
    policy = dict(base, **{entry + "_r1": {
        "status": "READBACK_PASS", "execution_forbidden": True, "active_action": None,
        "completed_action": "task-readback", "plan": r1_pin, "readback_result": {"outcome": "UNRESOLVED"},
        "TEST_WALK_SYNTHETIC": True}})
    approval = json.loads((w / "batch" / "RERUN_BATCH_APPROVAL.json").read_bytes())
    spec = json.loads((w / "batch" / prep.BATCH_SPEC).read_bytes())
    valid = c.batch_valid_until(spec, approval)
    out = {"batch_valid_until_utc": valid.isoformat()}
    # (case, clock at entry, clock after decide, Popen expected); the clock only moves forward (code review round 3)
    for name, start, after, popen_expected in (
            ("past_validity", timedelta(seconds=-125), timedelta(seconds=5), 0),
            ("inside_reserve", timedelta(seconds=-125), timedelta(seconds=-60), 0),
            ("enough_time", timedelta(seconds=-3600), timedelta(seconds=-3500), 1)):
        cw = w / ("monclock_%s_%s" % (run_tag, name))
        cw.mkdir(exist_ok=False)
        save_policy(cw / "policy.json", policy)
        clock = {"t": valid + start}  # the entry sample passes the 120 s reserve
        real_decide = amended.decide
        calls = {"popen": 0, "decide": 0}

        def decide(policy_path, record_root, after=after):  # the real decision; time "passes" during it
            calls["decide"] += 1
            state = real_decide(policy_path, record_root)
            clock["t"] = valid + after
            return state

        def mpopen(argv, **kwargs):
            calls["popen"] += 1
            return subprocess.Popen([sys.executable, "-I", "-c", "print('{}')"], **kwargs)
        res = {}
        try:
            with fixture_classify(extra), patch.object(amended, "decide", decide), \
                    patch.object(monitor, "utcnow", lambda: clock["t"]):
                res["exit"] = monitor.test_main(b, "MC" + name.replace("_", ""), policy_path=cw / "policy.json",
                                                root=cw / "monitors", popen=mpopen)
        except ValueError as exc:
            res["refused"] = str(exc)[:120]
        refusal = list((cw / "monitors").rglob("REFUSED_BEFORE_SSH.json"))
        res.update(calls=dict(calls), refusal_record=bool(refusal),
                   as_expected=(calls["popen"] == popen_expected and calls["decide"] == 1
                                and bool(refusal) == (popen_expected == 0)))
        if popen_expected:
            record = json.loads(next((cw / "monitors").rglob("MONITOR.json")).read_bytes())
            res["times"] = {k: record.get(k) for k in ("started_at_utc", "call_started_at_utc", "finished_at_utc")}
            order = [c.instant(record[k]) for k in ("started_at_utc", "call_started_at_utc", "finished_at_utc")]
            res["ordered"] = order[0] <= order[1] <= order[2]
            res["as_expected"] = res["as_expected"] and res["ordered"]
        out[name] = res
    write(w / "MONCLOCK.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    c.require(all(v["as_expected"] for k, v in out.items() if isinstance(v, dict)), "a monitor clock case differs")


def seq(label):
    """Code review round 1, item 2: REPORT_USER ends the batch's preparatory calls and monitoring."""
    import monitor_rerun_v1 as monitor
    w = folder(label)
    b = w / "item2"
    base = json.loads((w / "policy.json").read_bytes())
    extra = json.loads((w / "EXTRA_REPORTS.json").read_bytes())
    identity = c.rerun_identity(ITEM2[0], ITEM2[1], c.WORK)
    entry = identity["entry"]
    marker = base[entry]["task_marker"]
    r1_pin = {"path": str((b / "READBACK_R1_FINAL.json").resolve()), "sha256": c.sha(b / "READBACK_R1_FINAL.json")}

    def passed(outcome):
        return {"status": "READBACK_PASS", "execution_forbidden": True, "active_action": None,
                "completed_action": "task-readback", "plan": r1_pin, "readback_result": {"outcome": outcome},
                "TEST_WALK_SYNTHETIC": True}

    def failed(stderr, tag):
        rec = w / ("seq_" + tag) / "item2_records" / (entry + "_r1") / "ATTEMPT1"
        rec.mkdir(parents=True)
        (rec / "stdout.bin").write_bytes(b"")
        (rec / "stderr.bin").write_bytes(stderr)
        streams = {n: {"captured": True, "bytes": len(x), "sha256": c.digest(x)} for n, x in
                   (("stdout", b""), ("stderr", stderr))}
        raw = json.dumps({"ssh_exit": 255, "transport_errors": [], "marker": marker, "streams": streams}).encode()
        (rec / "SUMMARY.json").write_bytes(raw)
        return dict(passed(None), status="READBACK_FAILED", readback_result=None, result_summary_sha256=c.digest(raw))
    connect = ("ssh: connect to host %s port 22: Connection timed out\n" % c.SSH_ENDPOINT).encode()
    cases = {"r1_failed_other": ("readback2", failed(b"Traceback (most recent call last):\nValueError: TEST\n", "o"),
                                 False),
             "r3_before_r1": ("readback3", None, False),
             "r1_unresolved": ("readback2", passed("UNRESOLVED"), True),
             "r1_running": ("readback2", passed("RUNNING_BY_READBACK"), True),
             "r1_transport_connect": ("readback2", failed(connect, "t"), True)}
    out = {}
    for name, (key, r1, allowed) in cases.items():
        cw = w / ("seq_" + name)
        cw.mkdir(exist_ok=True)
        policy = dict(base)
        if r1 is not None:
            policy[entry + "_r1"] = r1
        save_policy(cw / "policy.json", policy)
        # the failed-readback record must be where the chain looks (the item's A4_ACTIONS)
        src = w / ("seq_" + {"r1_failed_other": "o", "r1_transport_connect": "t"}.get(name, "-")) / "item2_records"
        dst = b / "A4_ACTIONS" / (entry + "_r1")
        if dst.exists():
            import shutil
            shutil.rmtree(dst)
        if src.exists():
            import shutil
            shutil.copytree(src / (entry + "_r1"), dst)
        calls = {"probe": 0, "clock": 0, "monitor": 0}

        def tool(kind):
            def main(lab):
                calls[kind] += 1
                (cw / "records" / lab).mkdir(parents=True)
                (cw / "records" / lab / "RECORD.json").write_text("{}")
                return 0
            return main, (lambda lab: cw / "records" / lab / "RECORD.json")
        res = {}
        with fixture_classify(extra):
            state = amended.decide(cw / "policy.json", b / "A4_ACTIONS")
            res["amended_state"] = {k: state.get(k) for k in ("outcome", "entry", "readback_index", "reason")}
            for kind in ("probe", "clock"):
                try:
                    res[kind] = bc.test_main(kind, b, key, "SEQ%s_%s" % (kind[0].upper(), name.replace("_", "")),
                                             root=cw / "calls", tool=tool(kind), policy_path=cw / "policy.json",
                                             record_root=b / "A4_ACTIONS")
                except (ValueError, OSError) as exc:
                    res[kind] = "refused: " + str(exc)[:120]

            def mpopen(argv, **kwargs):
                calls["monitor"] += 1
                return subprocess.Popen([sys.executable, "-I", "-c", "print('{}')"], **kwargs)
            try:
                with patch.object(monitor, "utcnow", now):
                    res["monitor"] = monitor.test_main(b, "SEQM" + name.replace("_", ""), policy_path=cw / "policy.json",
                                                       root=cw / "monitors", popen=mpopen)
            except (ValueError, OSError) as exc:
                res["monitor"] = "refused: " + str(exc)[:120]
        res["calls"] = dict(calls)
        expect = 1 if allowed else 0
        res["as_expected"] = (calls["probe"] == expect and calls["clock"] == expect
                              and (calls["monitor"] == expect or key == "readback3"))
        out[name] = res
        if dst.exists():
            import shutil
            shutil.rmtree(dst)
    write(w / "SEQ.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    c.require(all(r["as_expected"] for r in out.values()), "a sequence case differs from the expectation")


if __name__ == "__main__":
    mode = sys.argv[1]
    {"prepare": lambda: prepare(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None),
     "launch2": lambda: launch2(sys.argv[2], sys.argv[3]), "reglaunch": lambda: reglaunch(sys.argv[2]),
     "deadline": lambda: deadline(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]),
     "seq": lambda: seq(sys.argv[2]), "monclock": lambda: monclock(sys.argv[2], *sys.argv[3:4]),
     "prepare_pre": lambda: prepare_pre(sys.argv[2]),
     "live_prepare": lambda: live_prepare(sys.argv[2]), "live_setpass": lambda: live_setpass(sys.argv[2]),
     "live_action": lambda: live_action(sys.argv[2], sys.argv[3], sys.argv[4], *sys.argv[5:7]),
     "live_r1prep": lambda: live_r1prep(sys.argv[2]), "live_neg": lambda: live_neg(sys.argv[2]),
     "lfail": lambda: lfail(sys.argv[2])}[mode]()
