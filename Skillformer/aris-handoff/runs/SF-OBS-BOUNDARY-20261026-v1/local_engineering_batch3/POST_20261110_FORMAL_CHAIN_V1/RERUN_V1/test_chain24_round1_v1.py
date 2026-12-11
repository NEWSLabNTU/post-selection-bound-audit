# -*- coding: utf-8 -*-
"""Chain v24 rules added for code review round 1 (server; temp dirs only). Suite `chain24r1`.

Item 1: the single approval validator (refusal reply, token of another manifest, swapped plan, readback of another
launch, run/reservation/manifest binding, missing token or scope in the request, reply before request, conflicting
review, review not covering every plan) and the strict review parser.
Item 2: job-bound coexistence records (a CL107-shaped pair under another key, a decision for another job, a changed
reply, the real CL107 pair when present), the window in force (future start, too short), the probe row parser.
Item 3: the reviewed replacement constants (changed bytes, changed constant) and the live codec-1 acceptance
(missing producer, changed request SHA, changed evidence SHA).
Item 4: the policy-pinned stream pins (stderr replaced after an exit-255 failure, uncaptured stream, uncaptured
but present file, another marker, whitespace stderr with a timeout).
Item 5: the monitor record check (exact command, freshness, order, status, canonical bytes, output SHA).
usage: python -I -B test_chain24_round1_v1.py
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
for extra in (HERE, B3 / "POST_20261108_DIAG_BATCH_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
              B3 / "POST_20261108_RAW_STAB_DIAG_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1",
              B3 / "POST_20261106_DETACHED_LAUNCH_V1", B3 / "POST_20261106_SHARED_GPU_V1"):
    sys.path.append(str(extra))
import a4_action_common_v24 as c  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402

RESULTS = {}
MARK = "a4_dr_lraw1001:1:" + "a" * 32


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw if isinstance(raw, bytes) else c.canonical(raw))
    return {"path": str(path), "sha256": c.digest(path.read_bytes())}


class Temp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()


class Approval(Temp):
    """Round 1 item 1 and round 2 item 3: the reply token is derived from the whole request body (plans, manifest,
    scopes, review request and response SHAs); the review request record is the pinned one named in that body."""
    def review(self, name, request_files, response=b"VERDICT: PASS\n\nreviewed\n", names=None):
        req = put(self.root / name / "REQUEST_RECORD.json", {"files": request_files})
        # round 3 item 3: the reviewer names the request record it reviewed (default: this one)
        named = (names or req)["sha256"].encode()
        resp = put(self.root / name / "RESPONSE_TEXT.md", response + b"\nREVIEWED_REQUEST_SHA256: " + named + b"\n")
        return req, resp

    def make(self, shas, manifest, req, resp, *, scopes=None, extra_tail="", reply=None, run="lraw1001", k=1):
        scopes = scopes if scopes is not None else [c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, c.PROC_SCOPE,
                                                    c.RERUN_EVIDENCE_SCOPE, c.MONITOR_SCOPE]
        body = "\n".join([*sorted(shas.values()), manifest, *scopes, "review %s %s" % (req["sha256"], resp["sha256"])])
        token = c.approval_token(body)
        text = body + c.APPROVAL_MARKER + "reply only: `%s`%s\n" % (token, extra_tail)
        asked = c.now() - timedelta(minutes=5)
        return {"schema": c.RERUN_APPROVAL_SCHEMA, "run_id": run, "k": k, "manifest_sha256": manifest,
                "plan_sha256": shas, "request_verbatim": text, "user_reply_verbatim": token if reply is None else reply,
                "requested_at_utc": asked.isoformat(), "replied_at_utc": (asked + timedelta(minutes=1)).isoformat(),
                "review_response": resp, "review_request": req, "reviewer": "test"}

    def fixture(self):
        manifest = "ab" * 32
        launch = {"action": "task-launch", "entry": "a4_dr_lraw1001",
                  "payload": {"manifest": {"path": "/m.json", "sha256": manifest}}}
        launch_pin = put(self.root / "LAUNCH_FINAL.json", launch)
        shas = {"launch": launch_pin["sha256"], "readback1": "2" * 64, "readback2": "3" * 64, "readback3": "4" * 64}
        req, resp = self.review("review", {"p%d" % i: v for i, v in enumerate(shas.values())})
        readback = {"action": "task-readback", "entry": "a4_dr_lraw1001_r1",
                    "payload": {"target_plan": launch_pin, "target_plan_sha256": launch_pin["sha256"]}}
        return manifest, launch, readback, shas, req, resp

    def refuses(self, record, plan, sha, name, refused):
        try:
            c.check_rerun_approval(record, plan, sha)
        except (ValueError, KeyError, TypeError, IndexError) as exc:
            refused[name] = str(exc)[:90]
            return
        self.fail("accepted: " + name)

    def test_validator(self):
        manifest, launch, readback, shas, req, resp = self.fixture()
        record = self.make(shas, manifest, req, resp)
        c.check_rerun_approval(record, launch, shas["launch"])
        c.check_rerun_approval(record, readback, shas["readback1"])
        token = record["user_reply_verbatim"]
        refused = {}
        for name, change in (("refusal", {"user_reply_verbatim": "不批准"}),
                             ("token_plus_condition", {"user_reply_verbatim": token + "，但先别跑"}),
                             ("other_run", {"run_id": "lraw1002"}), ("other_k", {"k": 2}),
                             ("reply_before_request", {"replied_at_utc": record["requested_at_utc"]}),
                             ("future_reply", {"replied_at_utc": (c.now() + timedelta(hours=1)).isoformat()})):
            self.refuses(dict(record, **change), launch, shas["launch"], name, refused)
        self.refuses(record, launch, "5" * 64, "swapped_plan", refused)
        other = dict(readback, payload=dict(readback["payload"], target_plan_sha256="6" * 64))
        self.refuses(record, other, shas["readback1"], "readback_of_other_launch", refused)
        # a readback plan changed, the request regenerated with the same manifest, the old reply kept
        changed = dict(shas, readback2="7" * 64)
        self.refuses(self.make(changed, manifest, req, resp, reply=token), launch, shas["launch"],
                     "changed_plan_same_manifest_same_reply", refused)
        no_token = dict(record, request_verbatim=record["request_verbatim"].replace(token, "x"))
        self.refuses(no_token, launch, shas["launch"], "request_without_token", refused)
        self.refuses(dict(record, request_verbatim=record["request_verbatim"] + c.APPROVAL_MARKER + "again"),
                     launch, shas["launch"], "two_reply_instructions", refused)
        self.refuses(self.make(shas, manifest, req, resp, scopes=[c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, c.PROC_SCOPE,
                                                                 c.RERUN_EVIDENCE_SCOPE]),
                     launch, shas["launch"], "request_without_monitor_scope", refused)
        other_manifest = dict(launch, payload={"manifest": {"path": "/m.json", "sha256": "cd" * 32}})
        pin = put(self.root / "LAUNCH_OTHER.json", other_manifest)
        self.refuses(self.make(dict(shas, launch=pin["sha256"]), manifest, req, resp), other_manifest, pin["sha256"],
                     "plan_with_other_manifest", refused)
        req2, resp2 = self.review("conflicting", {"p": v for v in shas.values()} | {"q%d" % i: v for i, v in
                                                                                    enumerate(shas.values())},
                                  b"VERDICT: PASS\n\n...\n\nVERDICT: BLOCK\n")
        self.refuses(self.make(shas, manifest, req2, resp2), launch, shas["launch"], "conflicting_review", refused)
        req3, resp3 = self.review("narrow", {"p": shas["launch"]})
        self.refuses(self.make(shas, manifest, req3, resp3), launch, shas["launch"], "review_not_covering_readbacks",
                     refused)
        # the review request swapped for another record not named in the approved body
        self.refuses(dict(record, review_request=req3), launch, shas["launch"], "review_request_swapped", refused)
        # round 3 item 3: a regenerated request record (changed files) with the unchanged passing response, and a
        # freshly generated user approval naming both: the response names the old record, so it is refused
        req4 = put(self.root / "regenerated" / "REQUEST_RECORD.json",
                   {"files": dict({"p%d" % i: v for i, v in enumerate(shas.values())}, changed="9" * 64)})
        self.refuses(self.make(shas, manifest, req4, resp), launch, shas["launch"], "changed_request_unchanged_response",
                     refused)
        # and a passing response that names no request record at all
        req5, _ = self.review("unnamed", {"p%d" % i: v for i, v in enumerate(shas.values())})
        bare = put(self.root / "unnamed" / "RESPONSE_BARE.md", b"VERDICT: PASS\n\nreviewed\n")
        self.refuses(self.make(shas, manifest, req5, bare), launch, shas["launch"], "response_names_no_request", refused)
        RESULTS["approval_refusals"] = sorted(refused)
        self.assertEqual(len(refused), 18)

    def test_review_parser(self):
        cases = {b"VERDICT: PASS\n": True, b"**VERDICT: PASS**\n\nok\n": True, b"\n\nVERDICT: PASS\nfine\n": True,
                 b"VERDICT: BLOCK\n": False, b"intro\nVERDICT: PASS\n": False,
                 b"VERDICT: PASS\n...\n**Verdict:** BLOCK\n": False, b"VERDICT: PASS\n> verdict: block\n": False,
                 b"": False}
        for raw, want in cases.items():
            self.assertIs(c.review_passes(raw), want, raw)
        RESULTS["review_parser"] = len(cases)


class Coexistence(Temp):
    def test_job_binding(self):
        reply = "其他主线的回复（测试）".encode("utf-8")
        decision = {"schema": coexist.RECORD_SCHEMA, "other_mainline_reply_sha256": coexist.sha(reply),
                    "job_key": "task_CL110_x"}
        raw = c.canonical(decision)
        coexist.check_record("task_CL110_x", raw, reply)
        refused = []
        for name, job, d, r in (("another_job", "task_CL111_y", raw, reply),
                                ("cl107_shaped_without_key", "task_CL110_x",
                                 c.canonical({k: v for k, v in decision.items() if k != "job_key"}), reply),
                                ("other_pair_under_cl107", coexist.CL107_JOB, raw, reply),
                                ("changed_reply", "task_CL110_x", raw, reply + b"!")):
            with self.assertRaises(ValueError, msg=name):
                coexist.check_record(job, d, r)
            refused.append(name)
        real = B3 / "POST_20261108_CL107_COEXISTENCE"
        pair = None
        if real.is_dir():
            files = {coexist.sha(p.read_bytes()): p for p in real.iterdir() if p.is_file()}
            if coexist.CL107_DECISION_SHA in files and coexist.CL107_REPLY_SHA in files:
                pair = files[coexist.CL107_DECISION_SHA].read_bytes(), files[coexist.CL107_REPLY_SHA].read_bytes()
        if pair is not None:
            coexist.check_record(coexist.CL107_JOB, *pair)
            with self.assertRaises(ValueError):
                coexist.check_record("task_CL110_x", *pair)
            refused.append("real_cl107_pair_under_cl110")
        RESULTS["coexistence_refusals"] = refused
        RESULTS["real_cl107_pair"] = "checked" if pair is not None else "absent on this host (synthetic cases only)"

    def window(self, start, minutes, answer=None, jobs=(), question=None):
        jobs = list(jobs)
        return {"schema": coexist.WINDOW_SCHEMA, "question_verbatim": question or coexist.window_question(jobs),
                "user_answer_verbatim": answer if answer is not None else "%d分钟" % minutes, "minutes": minutes,
                "window_start_utc": start.isoformat(), "listed_gpu_jobs": jobs}

    def test_window_in_force(self):
        t = c.now()
        self.assertGreater(coexist.check_window(self.window(t - timedelta(minutes=1), 120), 3600, t), 3600)
        self.assertGreater(coexist.check_window(self.window(t - timedelta(minutes=1), 2880, "48小时。",
                                                            [coexist.CL107_JOB]), 3600, t), 3600)
        refused = []
        for name, w in (("future_start", self.window(t + timedelta(minutes=1), 600)),
                        ("too_short", self.window(t - timedelta(minutes=1), 30)),
                        ("refusal_reply", self.window(t - timedelta(minutes=1), 2880, "不同意")),
                        ("ok_reply", self.window(t - timedelta(minutes=1), 2880, "好的")),
                        ("minutes_not_from_reply", self.window(t - timedelta(minutes=1), 2880, "2小时")),
                        ("reply_with_condition", self.window(t - timedelta(minutes=1), 2880, "48小时，但 CL110 会上卡")),
                        ("question_about_other_jobs", self.window(t - timedelta(minutes=1), 2880, "48小时",
                                                                  [coexist.CL107_JOB],
                                                                  question=coexist.window_question([])))):
            with self.assertRaises(ValueError, msg=name):
                coexist.check_window(w, 3600, t)
            refused.append(name)
        RESULTS["window_refusals"] = refused

    def test_probe_rows(self):
        stdout = ("PID PPID UID ETIME STAT COMMAND ARGS\n"
                  "  101     1 1000 01:00 S python /usr/bin/python3 /mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/train_entry.py --mode train\n"
                  "===GPU\nx\n===APPS\n101, 10228\n")
        rows, apps = coexist.parse_rows(stdout)
        self.assertEqual((rows[0]["pid"], rows[0]["ppid"], apps), (101, 1, [{"pid": 101, "used_mib": 10228}]))
        procs = coexist.classify(rows, apps)
        self.assertEqual((procs[0]["job"], procs[0]["gpu_work"]), ("task_CL107_formal_v3", True))
        RESULTS["probe_rows"] = "ok"


class Launch(Temp):
    def test_replacement_constants(self):
        names = {"f%02d.py" % i for i in range(41)} | set(c.REPLACED)
        upload = {"payload": {"files": {n: {"path": "/p/" + n, "sha256": "0" * 64} for n in names}}}
        with patch.object(c, "original", lambda: (None, upload)):
            shas = c.expected_bundle_shas()
            self.assertEqual({k: shas[k] for k in c.REVIEWED_REPLACEMENTS}, c.REVIEWED_REPLACEMENTS)
            for new in c.REPLACED.values():
                shutil.copyfile(HERE / new, self.root / new)
            changed = self.root / "a4_remote_stage_v17r.py"
            changed.write_bytes(changed.read_bytes() + b"\n# changed\n")
            with patch.object(c, "HERE", self.root), self.assertRaises(ValueError):
                c.expected_bundle_shas()
            wrong = dict(c.REVIEWED_REPLACEMENTS, **{"a4_detached_supervisor_v15.py": "9" * 64})
            with patch.object(c, "REVIEWED_REPLACEMENTS", wrong), self.assertRaises(ValueError):
                c.expected_bundle_shas()
        RESULTS["replacements"] = "changed bytes and changed constant refused"

    def test_codec_dependency(self):
        spec = {"runs": [{"run_id": "qout1001"}], "predecessor": {"codec_plan": {"sha256": "c" * 64}}}
        codec = {"producer_request_sha256": "d" * 64, "sha256": "e" * 64, "completion_sha256": "f" * 64,
                 "provenance_sha256": "9" * 64}
        plan = {"action": "task-launch", "entry": "a4_dr_qout1001",
                "payload": {"bundle": {"entry": c.BUNDLE, "root": "/r/b", "files": {"x.py": {"path": "p", "sha256": "0" * 64}}},
                            "codec_task": {"entry": "codec_e", "root": "/r/c", "bundle_root": "/r/cb"}, "role_stores": {}}}
        producer = {"status": "PASS", "completed_action": "task", "stage": "codec-1", "remote_root": "/r/c",
                    "bundle_root": "/r/cb", "phase_plan_sha256": "c" * 64, "request_sha256": "d" * 64,
                    "training_evidence_sha256": {"checkpoint.pt": "e" * 64, "completion.json": "f" * 64,
                                                 "provenance.json": "9" * 64}}
        policy = {c.BUNDLE: {"status": "PASS", "completed_action": "upload", "remote_root": "/r/b",
                             "file_sha256": {"x.py": "0" * 64}},
                  c.ORIGINAL_READBACK: {"status": "READBACK_PASS", "readback_result": {"outcome": "COMPLETE"}},
                  c.ORIGINAL_TASK: {"remote_occupancy": "RELEASED"}, "codec_e": producer}
        with patch.object(c, "task_config", lambda p, ready=True: (spec, {"qout1001": {"codec": codec}}, {})), \
                patch.object(c, "v23_policy_roles", lambda p, t: None):
            c.dependencies(policy, plan)
            for name, entry in (("missing", None), ("request_sha", dict(producer, request_sha256="1" * 64)),
                                ("evidence_sha", dict(producer, training_evidence_sha256=dict(
                                    producer["training_evidence_sha256"], **{"completion.json": "2" * 64}))),
                                ("not_codec_stage", dict(producer, stage="codec-2"))):
                bad = dict(policy)
                if entry is None:
                    del bad["codec_e"]
                else:
                    bad["codec_e"] = entry
                with self.assertRaises(ValueError, msg=name):
                    c.dependencies(bad, plan)
        RESULTS["codec_dependency"] = "missing, request, evidence and stage refused"


class Streams(Temp):
    def record(self, entry, summary, stdout=b"", stderr=b"", captured=(True, True), marker=MARK):
        rec = self.root / entry / "ATTEMPT1"
        rec.mkdir(parents=True)
        streams = {}
        for name, body, ok in (("stdout", stdout, captured[0]), ("stderr", stderr, captured[1])):
            if ok:
                (rec / (name + ".bin")).write_bytes(body)
                streams[name] = {"captured": True, "bytes": len(body), "sha256": c.digest(body)}
            else:
                streams[name] = {"captured": False, "bytes": None, "sha256": None}
        raw = json.dumps(dict(summary, marker=marker, streams=streams)).encode()
        (rec / "SUMMARY.json").write_bytes(raw)
        return rec, {"result_summary_sha256": c.digest(raw)}

    def test_pins(self):
        connect = ("ssh: connect to host %s port 22: Connection timed out\n" % c.SSH_ENDPOINT).encode()  # this site
        rec, row = self.record("a", {"ssh_exit": 255, "transport_errors": []}, stderr=b"")
        self.assertEqual(c.predecessor_phase(row, rec, MARK), "other")  # exit 255 with empty stderr
        (rec / "stderr.bin").write_bytes(connect)  # replaced after registration
        with self.assertRaises(ValueError):
            c.predecessor_phase(row, rec, MARK)
        rec, row = self.record("b", {"ssh_exit": 255, "transport_errors": []}, stderr=connect)
        self.assertEqual(c.predecessor_phase(row, rec, MARK), "transport_connect")
        with self.assertRaises(ValueError):
            c.predecessor_phase(row, rec, "a4_dr_lraw1001:1:" + "b" * 32)  # another marker
        rec, row = self.record("c", {"ssh_exit": None, "transport_errors": ["process timeout; no retry"]},
                               captured=(True, False))
        self.assertEqual(c.predecessor_phase(row, rec, MARK), "other")  # an uncaptured stream proves nothing
        (rec / "stderr.bin").write_bytes(b"")
        with self.assertRaises(ValueError):
            c.predecessor_phase(row, rec, MARK)  # recorded as uncaptured, now present
        rec, row = self.record("d", {"ssh_exit": None, "transport_errors": ["process timeout; no retry"]}, stderr=b"\n")
        self.assertEqual(c.predecessor_phase(row, rec, MARK), "other")  # timeout needs exactly zero stderr bytes
        rec, row = self.record("e", {"ssh_exit": None, "transport_errors": ["process timeout; no retry"]})
        self.assertEqual(c.predecessor_phase(row, rec, MARK), "transport_timeout")
        RESULTS["stream_pins"] = "ok"


class Monitor(Temp):
    MARK1 = "a4_dr_lraw1001:1:" + "c" * 32

    def write(self, name, *, command=None, argv=None, started=None, finished=None, status="RUNNING",
              marker=None, entry="a4_dr_lraw1001", truncated=False, canonical=True, sha=None):
        identity = c.task_entry_identity("a4_dr_lraw1001")
        folder = self.root / name
        folder.mkdir()
        state = {"schema": "x", "entry": entry, "marker": marker or self.MARK1, "attempt": 1, "status": status}
        stdout = json.dumps(state).encode() + b'\n{"runs": {}}\n'
        (folder / "stdout.txt").write_bytes(stdout)
        t = finished or c.now()
        record = {"schema": c.MONITOR_SCHEMA, "label": name, "task_entry": identity["entry"],
                  "remote_command": command or c.monitor_command(identity), "argv": argv or c.monitor_argv(identity),
                  "read_only": True, "connections": 1, "retry": False, "outcome": "COMPLETED", "exit_code": 0,
                  "stdout_truncated": truncated, "stderr_truncated": False,
                  "started_at_utc": (started or t - timedelta(seconds=2)).isoformat(), "finished_at_utc": t.isoformat(),
                  "stdout_bytes": len(stdout), "stdout_sha256": sha or c.digest(stdout)}
        raw = c.canonical(record) if canonical else json.dumps(record, indent=1).encode()
        (folder / "MONITOR.json").write_bytes(raw)
        return folder, identity

    def test_check(self):
        t = c.now()
        folder, identity = self.write("ok")
        self.assertEqual(c.check_monitor(folder, identity, t - timedelta(hours=1), c.now(), self.MARK1), "RUNNING")
        refused = []
        for name, kw, before in (("other_command", {"command": "/bin/cat /etc/passwd"}, t - timedelta(hours=1)),
                                 ("other_argv", {"argv": ["ssh", "elsewhere"]}, t - timedelta(hours=1)),
                                 ("truncated", {"truncated": True}, t - timedelta(hours=1)),
                                 ("stale", {"finished": t - timedelta(hours=7)}, t - timedelta(hours=8)),
                                 ("before_previous_action", {}, t + timedelta(minutes=5)),
                                 ("started_before_previous_action", {"started": t - timedelta(minutes=10)},
                                  t - timedelta(minutes=5)),
                                 ("pending_state", {"status": "STARTING"}, t - timedelta(hours=1)),
                                 ("other_marker", {"marker": "a4_dr_lraw1001:1:" + "d" * 32}, t - timedelta(hours=1)),
                                 ("other_entry_state", {"entry": "a4_dr_lraw1002"}, t - timedelta(hours=1)),
                                 ("non_canonical", {"canonical": False}, t - timedelta(hours=1)),
                                 ("output_sha", {"sha": "0" * 64}, t - timedelta(hours=1))):
            folder, identity = self.write(name, **kw)
            with self.assertRaises(ValueError, msg=name):
                c.check_monitor(folder, identity, before, c.now(), self.MARK1)
            refused.append(name)
        RESULTS["monitor_refusals"] = refused


class Timing(Temp):
    """Round 2 item 6: readback timing from policy-bound evidence."""
    def setup_policy(self, launch_started, index):
        identity = c.task_entry_identity("a4_dr_lraw1001")
        launch = {"action": "task-launch", "entry": identity["entry"],
                  "limits": {"action_seconds": 3600, "gate_overhead_seconds": 60, "output_bytes": 1, "return_bytes": 1}}
        lpin = put(self.root / "LAUNCH_FINAL.json", launch)
        summaries = {}
        names = [identity["entry"]] + identity["readbacks"][:index - 1]
        for i, name in enumerate(names):
            start = launch_started + timedelta(minutes=10 * i)
            raw = json.dumps({"local_started_at": start.isoformat(),
                              "local_finished_at": (start + timedelta(minutes=1)).isoformat()}).encode()
            put(self.root / name / "ATTEMPT1" / "SUMMARY.json", raw)
            summaries[name] = c.digest(raw)
        policy = {name: {"result_summary_sha256": sha} for name, sha in summaries.items()}
        policy[identity["entry"]].update(plan=lpin, task_marker=Monitor.MARK1)
        plan = {"action": "task-readback", "entry": identity["readbacks"][index - 1],
                "payload": {"target_plan": lpin}}
        return policy, plan, identity

    def test_routes(self):
        t = c.now()
        old = t - timedelta(hours=3)
        policy, plan, identity = self.setup_policy(old, 1)
        self.assertEqual(c.readback_timing(policy, plan, {"monitor": None, "monitor_not_before": None}, self.root, t),
                         "window_end")  # launch window (1 h + overhead) ended
        refused = []
        recent, rplan, _ = self.setup_policy(t - timedelta(minutes=5), 1)
        with self.assertRaises(ValueError):
            c.readback_timing(recent, rplan, {"monitor": None, "monitor_not_before": None}, self.root, t)
        refused.append("r1_no_monitor_inside_window")
        policy2, plan2, _ = self.setup_policy(old, 2)
        with self.assertRaises(ValueError):
            c.readback_timing(policy2, plan2, {"monitor": None, "monitor_not_before": None}, self.root, t)
        refused.append("r2_without_monitor")
        holder = Monitor.__new__(Monitor)
        holder.root = self.root / "mon"
        holder.root.mkdir()
        folder, _ = Monitor.write(holder, "m1")
        prev = json.loads((self.root / identity["readbacks"][0] / "ATTEMPT1" / "SUMMARY.json").read_bytes())
        ok = {"monitor": put(folder / "MONITOR.json", (folder / "MONITOR.json").read_bytes()),
              "monitor_not_before": prev["local_finished_at"]}
        self.assertEqual(c.readback_timing(policy2, plan2, ok, self.root, c.now()), "monitor")
        with self.assertRaises(ValueError):
            c.readback_timing(policy2, plan2, dict(ok, monitor_not_before=(old - timedelta(days=1)).isoformat()),
                              self.root, c.now())
        refused.append("approval_supplied_lower_bound")
        (self.root / identity["readbacks"][0] / "ATTEMPT1" / "SUMMARY.json").write_bytes(b'{"local_finished_at": "x"}')
        with self.assertRaises(ValueError):
            c.readback_timing(policy2, plan2, ok, self.root, c.now())
        refused.append("predecessor_summary_changed")
        RESULTS["timing"] = {"accepted": ["r1_window_end", "r2_monitor"], "refused": refused}


class ProbeEvidence(Temp):
    """Round 2 item 4: the gate re-validates the executor's registered probe."""
    def probe(self, name, *, entry="a4_dr_lraw1001_r1", age=60, verdict="CLEAR", argv=None):
        import readonly_server_probe_v2 as probe_tool
        folder = self.root / name
        stdout = b"PID PPID SID STAT ELAPSED COMMAND COMMAND\n===GPU\n1, 2, 3\n===APPS\n"
        sp = put(folder / "stdout.txt", stdout)
        rp = put(folder / "PROBE.json", {"label": name, "outcome": "COMPLETED", "exit_code": 0, "read_only": True,
                                         "connections": 1, "retry": False,
                                         "argv": argv or [str(x) for x in probe_tool.transport.ssh_argv(probe_tool.REMOTE)],
                                         "stdout_sha256": c.digest(stdout),
                                         "finished_at_utc": (c.now() - timedelta(seconds=age)).isoformat()})
        ip = put(folder / "INSPECTION.json", {"probe_label": name, "stdout_sha256": c.digest(stdout), "verdict": verdict,
                                              "inspected_by": "test"})
        up = put(folder / "USED_BY.json", {"entry": entry})
        return {"record": rp, "stdout": sp, "inspection": ip, "used_by": up}

    def test_gate_probe(self):
        c.check_probe_evidence(self.probe("ok"), "a4_dr_lraw1001_r1", c.now())
        refused = []
        for name, kw in (("claimed_by_other_action", {"entry": "a4_dr_lraw1001_r2"}), ("stale", {"age": 3600}),
                         ("not_clear", {"verdict": "BLOCK"}), ("other_command", {"argv": ["ssh", "x", "ps"]})):
            with self.assertRaises(ValueError, msg=name):
                c.check_probe_evidence(self.probe(name, **kw), "a4_dr_lraw1001_r1", c.now())
            refused.append(name)
        good = self.probe("swap")
        other = self.probe("other_stdout")
        with self.assertRaises(ValueError):
            c.check_probe_evidence(dict(good, stdout=other["stdout"]), "a4_dr_lraw1001_r1", c.now())
        refused.append("stdout_from_another_folder")
        RESULTS["probe_evidence_refusals"] = refused


class TargetTree(Temp):
    """Round 2 item 4: the readback probe exempts only the target's own tree, identified by exact command lines,
    parentage and session; a path mention exempts nothing."""
    def rows(self):
        identity = c.task_entry_identity("a4_dr_lraw1001")
        py, b, r = c.WORK + "/env/sf_server_cu128/bin/python", c.path_for(c.WORK, c.BUNDLE), identity["task_root"]
        spec, launch = "5" * 64, "6" * 64
        return identity, spec, launch, [
            {"pid": 10, "ppid": 1, "sid": 10, "args": "%s -I -B %s/a4_detached_supervisor_v15.py watchdog %s %s" % (py, b, r, launch)},
            {"pid": 11, "ppid": 10, "sid": 10, "args": "%s -I -B %s/a4_detached_supervisor_v15.py supervise %s %s 4" % (py, b, r, launch)},
            {"pid": 12, "ppid": 11, "sid": 10, "args": "%s -I -B %s/a4_remote_stage_v17r.py batch --spec %s/task_spec.json "
                                                       "--spec-sha256 %s --supervised-deadline 1234.5 --supervised-deadline-utc "
                                                       "2026-11-11T00:00:00+00:00" % (py, b, r, spec)},
            {"pid": 13, "ppid": 12, "sid": 10, "args": "%s -I -B %s/a4_remote_stage_v17r.py run-one --spec %s/task_spec.json "
                                                       "--spec-sha256 %s --index 0 --admission 1 --admitted-monotonic 1.5 "
                                                       "--supervised-deadline-monotonic 9.5 --auth-deadline-monotonic 8.5 "
                                                       "--auth-expires-at 2026-11-12T00:00:00+00:00" % (py, b, r, spec)},
            {"pid": 14, "ppid": 13, "sid": 10, "args": "%s -B -I -c from multiprocessing.resource_tracker import main;main(5)" % py},
            {"pid": 20, "ppid": 1, "sid": 20, "args": "/bin/sh -c sleep 100 # %s/state.json" % r},  # mentions the root
            {"pid": 21, "ppid": 20, "sid": 20, "args": "/usr/bin/python3 evil.py"},
            {"pid": 15, "ppid": 13, "sid": 99, "args": "%s -B -I -c from multiprocessing.resource_tracker import main;main(6)" % py}]

    def test_tree(self):
        identity, spec, launch, rows = self.rows()
        self.assertEqual(c.target_tree(rows, identity, spec, launch), {10, 11, 12, 13, 14})
        self.assertEqual(c.target_tree(rows, identity, spec, None), {10, 11, 12, 13, 14})
        self.assertEqual(c.target_tree(rows, identity, "7" * 64, launch), {10, 11})  # another spec: stage not ours
        self.assertEqual(c.target_tree(rows, identity, spec, "8" * 64), set())  # another launch receipt
        other = c.task_entry_identity("a4_dr_lraw1002")
        self.assertEqual(c.target_tree(rows, other, spec, launch), set())
        RESULTS["target_tree"] = "exact tree only; path mention, other session, other spec/launch/task excluded"


class MonitorCli(Temp):
    """Round 2 item 5: monitor_rerun_v1 refuses before SSH without authorization or an active locked target, claims
    the per-task interval exclusively, and bounds output while reading."""
    def setup_case(self):
        import monitor_rerun_v1 as monitor
        approval = Approval.__new__(Approval)
        approval.root = self.root
        manifest, launch, _, shas, req, resp = Approval.fixture(approval)
        record = Approval.make(approval, shas, manifest, req, resp)
        bindings = self.root
        put(bindings / "RERUN_APPROVAL.json", record)
        lpin = {"path": str((bindings / "LAUNCH_FINAL.json").resolve()), "sha256": shas["launch"]}
        marker = "a4_dr_lraw1001:1:" + "e" * 32
        policy = {"a4_dr_lraw1001": {"completed_action": "task-launch", "remote_occupancy": "LAUNCHED",
                                     "execution_forbidden": True, "active_action": None, "plan": lpin,
                                     "task_marker": marker}}
        put(self.root / "policy.json", json.dumps(policy).encode())
        return monitor, bindings, policy

    def fake_popen(self, payload):
        class P:
            def __init__(self, argv, **kw):
                import io
                self.stdout, self.stderr, self.returncode = io.BytesIO(payload), io.BytesIO(b""), None
            def poll(self):
                self.returncode = 0
                return 0
            def kill(self):
                self.returncode = -9
            def wait(self):
                return self.returncode
        return P

    def test_cli(self):
        monitor, bindings, policy = self.setup_case()
        root = self.root / "MON"
        with patch.object(c, "load_plan", c.json_pin):
            ok = monitor.test_main(bindings, "m1", policy_path=self.root / "policy.json", root=root,
                              popen=self.fake_popen(b'{"status": "RUNNING"}\n'))
            self.assertEqual(ok, 0)
            refused = []
            with self.assertRaises(ValueError):  # cadence: another call within 30 minutes
                monitor.test_main(bindings, "m2", policy_path=self.root / "policy.json", root=root,
                             popen=self.fake_popen(b"{}"))
            refused.append("cadence")
            (root / "a4_dr_lraw1001" / ".claim.lock").write_bytes(b"")
            with self.assertRaises(OSError):  # a concurrent invocation holds the lock
                monitor.test_main(bindings, "m3", policy_path=self.root / "policy.json", root=self.root / "MON",
                             popen=self.fake_popen(b"{}"))
            refused.append("concurrent_lock")
            for name, change in (("not_active", {"remote_occupancy": "RELEASED"}), ("open", {"active_action": "x"}),
                                 ("other_plan", {"plan": {"path": "/x", "sha256": "0" * 64}})):
                put(self.root / "policy_bad.json", json.dumps({"a4_dr_lraw1001": dict(policy["a4_dr_lraw1001"],
                                                                                      **change)}).encode())
                with self.assertRaises(ValueError, msg=name):
                    monitor.test_main(bindings, "x_" + name, policy_path=self.root / "policy_bad.json",
                                 root=self.root / ("MON_" + name), popen=self.fake_popen(b"{}"))
                refused.append(name)
            approval = json.loads((bindings / "RERUN_APPROVAL.json").read_bytes())
            put(bindings / "RERUN_APPROVAL.json", dict(approval, user_reply_verbatim="不批准"))
            with self.assertRaises(ValueError):
                monitor.test_main(bindings, "x_refusal", policy_path=self.root / "policy.json", root=self.root / "MON_r",
                             popen=self.fake_popen(b"{}"))
            refused.append("refused_approval")
            put(bindings / "RERUN_APPROVAL.json", approval)
            code = monitor.test_main(bindings, "big", policy_path=self.root / "policy.json", root=self.root / "MON_big",
                                popen=self.fake_popen(b"x" * (c.MONITOR_CAP + 10)))
            record = json.loads((self.root / "MON_big" / "a4_dr_lraw1001" / "big" / "MONITOR.json").read_bytes())
            self.assertEqual((code, record["outcome"], record["stdout_truncated"], record["stdout_bytes"]),
                             (2, "TRUNCATED", True, c.MONITOR_CAP))
            # round 3 item 4: monitoring ends with the final authorized readback (r3 attempted, occupancy unresolved)
            for status in ("READBACK_PASS", "CLOSED_PENDING_RESULT"):
                put(self.root / "policy_r3.json", json.dumps(dict(policy, a4_dr_lraw1001_r3={
                    "status": status, "execution_forbidden": True})).encode())
                with self.assertRaises(ValueError, msg=status):
                    monitor.test_main(bindings, "x_r3_" + status.lower(), policy_path=self.root / "policy_r3.json",
                                      root=self.root / ("MON_r3_" + status), popen=self.fake_popen(b"{}"))
                refused.append("after_final_readback_" + status.lower())
        RESULTS["monitor_cli"] = {"refused": refused, "bounded": "TRUNCATED at 1 MiB"}

    def test_production_and_test_authority(self):
        """Round 3 item 4 and round 4 item 2: production has no policy/ledger options, and test_main refuses the real
        transport outright, whatever the copy says (`capture` is a tripwire: SSH is never reached)."""
        import inspect
        monitor, bindings, policy = self.setup_case()
        self.assertEqual(list(inspect.signature(monitor.main).parameters), ["bindings", "label"])
        src = Path(monitor.__file__).read_text(encoding="utf-8")
        self.assertNotIn('add_argument("--policy")', src)
        self.assertNotIn('add_argument("--root")', src)
        live = self.root / "live_policy.json"
        released = {"a4_dr_lraw1001": dict(policy["a4_dr_lraw1001"], remote_occupancy="RELEASED")}
        put(live, json.dumps(released).encode())
        stale = dict(policy, a4_dr_lraw1001=dict(policy["a4_dr_lraw1001"], TEST_WALK_SYNTHETIC=True))
        stale_path = self.root / "copy_stale_active.json"
        put(stale_path, json.dumps(stale).encode())  # active in the copy, released live, no final readback in it
        refused = {}

        def tripwire(*a, **k):
            raise AssertionError("SSH reached")
        cases = {"stale_active_copy_live_released": (stale_path, self.root / "MON_a", monitor.REAL_POPEN),
                 "final_readback_omitted_from_copy": (stale_path, self.root / "MON_b", monitor.REAL_POPEN),
                 "second_ledger_same_target": (stale_path, self.root / "MON_c", monitor.REAL_POPEN),
                 "plain_subprocess_popen": (stale_path, self.root / "MON_d", __import__("subprocess").Popen),
                 "production_ledger_injected": (stale_path, monitor.ROOT / "x", self.fake_popen(b"{}"))}
        with patch.object(c, "load_plan", c.json_pin), patch.object(monitor, "capture", tripwire), \
                patch.object(c, "LIVE_POLICY", live):
            for name, (path, root, popen) in cases.items():
                with self.assertRaises(ValueError, msg=name) as caught:
                    monitor.test_main(bindings, "t_" + name, policy_path=path, root=root, popen=popen)
                refused[name] = str(caught.exception)[:80]
            self.assertFalse(any((self.root / r).exists() for r in ("MON_a", "MON_b", "MON_c", "MON_d")))
        # an injected transport with a copy and its own ledger works (no network)
        with patch.object(c, "load_plan", c.json_pin):
            code = monitor.test_main(bindings, "t_injected", policy_path=self.root / "policy.json",
                                     root=self.root / "MON_inj", popen=self.fake_popen(b'{"status": "RUNNING"}\n'))
        self.assertEqual(code, 0)
        RESULTS["monitor_authority"] = {"refused_before_transport": refused, "injected_transport": "works"}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True,
                     ensure_ascii=False))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
