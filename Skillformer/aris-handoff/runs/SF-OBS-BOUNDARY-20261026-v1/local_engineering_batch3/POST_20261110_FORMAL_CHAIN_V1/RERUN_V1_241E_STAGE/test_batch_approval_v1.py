# -*- coding: utf-8 -*-
"""Amendment v5.2: one approval for the ordered first extra attempts (RERUN_BATCH_APPROVAL_DESIGN_V4 §4; v3/v4:
the validity rule in the spec and the delayed reply [R2-1], the independent rebuild [R2-nb-2], the 241-only rule).
The Batch class runs in the 241 profile only (in the 243 profile batch approvals are refused: test_batch_calls_v1).
Suite `batch`, run on the local host: the generator (prepare_rerun_v1) builds plans from the original batch's plans,
which pin local files. The test is light (JSON and SHA work only; no server, no training).

Fixture: synthetic amended_state NEXT_ATTEMPT outputs (runs table and candidates as amended_state writes them); the
real prepare_rerun_v1 batch commands build the spec, item 1's plans, the request and its finalized text, and the
member records; the user's reply is the token. Every check goes through the one validator check_rerun_approval.
Each refusal is built so that only its target rule fails: when the target is not the body, the body and the token are
rebuilt for the variant.
usage: python -I -B test_batch_approval_v1.py
"""
from __future__ import annotations

import copy
import json
import shutil
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402
import prepare_rerun_v1 as prep  # noqa: E402

RESULTS = {}
SITE = c.SSH_ENDPOINT in c.BATCH_SITES


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else c.canonical(value))
    return {"path": str(path.resolve()), "sha256": c.digest(path.read_bytes())}


def state_for(run, k, *, pending, cand, view="ab" * 32, others="pass"):
    runs = {r: {"state": others} for r in c.LQ_RUN_IDS}
    for r in pending:
        runs[r] = {"state": "pending", "next_k": 1}
    return {"schema": "skillformer_rerun_amended_state_v1", "outcome": "NEXT_ATTEMPT", "run_id": run, "k": k,
            "view_sha256": view, "runs": runs, "report": [], "candidates": cand}


class Roster(unittest.TestCase):
    """[R1-1] the roster rule."""
    def test_cases(self):
        found = {}
        # both pending: L items, then Q items conditional on L out
        s = state_for("lraw1002", 1, pending=["lraw1002", "lout1001", "qraw1001"], cand={"L": "pending", "Q": "pending"})
        items, excluded = c.batch_roster(s)
        self.assertEqual(items, [["lraw1002", 1, ""], ["lout1001", 1, ""], ["qraw1001", 1, "L out"]])
        found["both_pending"] = items
        # L out (lraw1001 definite fail) with Q pending: L's pending runs excluded "L out", Q items unconditional
        s = state_for("qraw1001", 1, pending=["lraw1002", "qraw1001", "qout1001"], cand={"L": "out", "Q": "pending"})
        s["runs"]["lraw1001"] = {"state": "definite_fail"}
        items, excluded = c.batch_roster(s)
        self.assertEqual(items, [["qraw1001", 1, ""], ["qout1001", 1, ""]])
        self.assertEqual((excluded["lraw1002"], excluded["lraw1001"]), ("L out", "definite_fail"))
        found["L_out_Q_pending"] = items
        # L pending with Q out: Q's pending runs excluded "Q out"
        s = state_for("lraw1002", 1, pending=["lraw1002", "qraw1002"], cand={"L": "pending", "Q": "out"})
        s["runs"]["qraw1001"] = {"state": "definite_fail"}
        items, excluded = c.batch_roster(s)
        self.assertEqual(items, [["lraw1002", 1, ""]])
        self.assertEqual(excluded["qraw1002"], "Q out")
        found["L_pending_Q_out"] = items
        self.assertEqual(set(excluded) | {r for r, _, _ in items}, set(c.LQ_RUN_IDS))
        RESULTS["roster"] = found


@unittest.skipUnless(SITE, "241 profile only")
class Batch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (HERE / "test-evidence").mkdir(exist_ok=True)  # plan controls must be project files (verify_files)
        cls.tmp = t = Path(tempfile.mkdtemp(prefix="bt_", dir=str(HERE / "test-evidence")))
        start = c.now() - timedelta(minutes=5)
        cls.window = {"schema": coexist.WINDOW_SCHEMA, "question_verbatim": coexist.window_question([]),
                      "user_answer_verbatim": "96小时", "minutes": 96 * 60, "window_start_utc": start.isoformat(),
                      "listed_gpu_jobs": []}
        put(t / "batch" / "WINDOW_CONFIRMATION.json", cls.window)
        cls.pending = ["lraw1002", "lraw1003", "lout1001"]
        put(t / "state1.json", state_for("lraw1002", 1, pending=cls.pending, cand={"L": "pending", "Q": "pass"}))
        cls.auth = (c.now() + timedelta(days=5)).replace(microsecond=0).isoformat()
        prep.batch_spec(t / "state1.json", 6, cls.auth, t / "batch", with_upload=True)
        cls.spec_path = t / "batch" / prep.BATCH_SPEC
        cls.spec_pin = {"path": str(cls.spec_path.resolve()), "sha256": c.sha(cls.spec_path)}
        prep.batch_item(cls.spec_path, t / "state1.json", str(t / "item1"))
        prep.batch_draft(cls.spec_path, t / "item1")
        cls.first = prep.first_plans(t / "item1")
        cls.request, cls.response = cls.review("review", {cls.spec_pin["path"]: cls.spec_pin["sha256"],
                                                          **{"first_" + k: v for k, v in cls.first.items()}})
        shutil.copytree(t / "review", t / "review_final")
        prep.batch_finalize(t / "batch", t / "review")
        cls.approval = cls.signed((t / "batch" / prep.BATCH_TEXT).read_text(encoding="utf-8"))
        put(t / "batch" / "RERUN_BATCH_APPROVAL.json", cls.approval)
        prep.member(t / "item1", t / "batch" / "RERUN_BATCH_APPROVAL.json")
        put(t / "state2.json", state_for("lraw1003", 1, pending=cls.pending[1:], cand={"L": "pending", "Q": "pass"},
                                         view="cd" * 32))
        prep.batch_item(cls.spec_path, t / "state2.json", str(t / "item2"))
        prep.member(t / "item2", t / "batch" / "RERUN_BATCH_APPROVAL.json")

    @classmethod
    def review(cls, name, files):
        req = put(cls.tmp / name / "REQUEST_RECORD.json", {"files": files})
        resp = put(cls.tmp / name / "RESPONSE_TEXT.md", b"VERDICT: PASS\n\nREVIEWED_REQUEST_SHA256: "
                   + req["sha256"].encode() + b"\n\nbatch review (test)\n")
        return req, resp

    @classmethod
    def signed(cls, text, *, request=None, response=None, spec=None, first=None):
        asked = c.now() - timedelta(minutes=3)
        return {"schema": c.BATCH_APPROVAL_SCHEMA, "spec": spec or cls.spec_pin, "first_plan_sha256": first or cls.first,
                "request_verbatim": text, "user_reply_verbatim": c.approval_token(c.approval_body(text)),
                "requested_at_utc": asked.isoformat(), "replied_at_utc": (asked + timedelta(minutes=1)).isoformat(),
                "review_response": response or cls.response, "review_request": request or cls.request,
                "reviewer": "test"}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def plan(self, item, name):
        path = self.tmp / item / name
        return c.load_plan({"path": str(path.resolve()), "sha256": c.sha(path)}), c.sha(path)

    def member(self, item):
        return json.loads((self.tmp / item / "RERUN_APPROVAL.json").read_bytes())

    def text_for(self, spec_pin, spec, request, response, first=None):
        """A correctly rebuilt request text for a variant (so only the target rule can fail)."""
        draft = prep.batch_body(spec_pin, spec, first or self.first, c.rerun_storage_scope(c.batch_output_bytes()))
        body = draft + "\n\n审查：请求记录 `%s`；审查回复 `%s`（VERDICT: PASS）。" % (request["sha256"], response["sha256"])
        return body + c.APPROVAL_MARKER + "仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`%s`。" % \
            c.approval_token(body)

    def with_batch(self, name, record):
        pin_ = put(self.tmp / "variants" / (name + ".json"), record)
        return dict(self.member("item1"), batch_approval=pin_, spec=record["spec"])

    def refuse(self, name, record, plan, sha, refused, expect):
        with self.assertRaises((ValueError, KeyError, TypeError), msg=name) as caught:
            c.check_rerun_approval(record, plan, sha)
        self.assertIn(expect, str(caught.exception), name)
        refused[name] = str(caught.exception)[:90]

    def test_accepted(self):
        seen = []
        for item, names in (("item1", ("LAUNCH_FINAL.json", "READBACK_R1_FINAL.json", "READBACK_R3_FINAL.json",
                                       "UPLOAD_FINAL.json")),
                            ("item2", ("LAUNCH_FINAL.json", "READBACK_R2_FINAL.json"))):
            for name in names:
                plan, sha = self.plan(item, name)
                view = c.check_rerun_approval(self.member(item), plan, sha)
                self.assertEqual(view["user_reply_verbatim"], self.approval["user_reply_verbatim"])
                seen.append("%s/%s" % (item, name))
        self.assertFalse((self.tmp / "item2" / "UPLOAD_FINAL.json").exists())
        RESULTS["accepted"] = seen

    def test_batch_refusals(self):
        plan, sha = self.plan("item1", "LAUNCH_FINAL.json")
        spec = json.loads(self.spec_path.read_bytes())
        refused = {}
        self.refuse("reply_not_token", self.with_batch("reply", dict(self.approval, user_reply_verbatim="同意")),
                    plan, sha, refused, "affirmative token")
        body_missing = self.approval["request_verbatim"].replace("lout1001 k=1", "lout1001")
        self.refuse("item_missing_from_body", self.with_batch("body", self.signed(body_missing)), plan, sha, refused,
                    "does not name")
        req2, resp2 = self.review("review2", {self.spec_pin["path"]: self.spec_pin["sha256"], "note": "1" * 64,
                                              **{"first_" + k: v for k, v in self.first.items()}})
        self.assertNotEqual(req2["sha256"], self.request["sha256"])  # a different request record
        resp_other = put(self.tmp / "review2" / "RESPONSE_OTHER.md", b"VERDICT: PASS\n\nREVIEWED_REQUEST_SHA256: "
                         + self.request["sha256"].encode() + b"\n")
        self.refuse("review_names_another_request", self.with_batch("req", self.signed(
            self.text_for(self.spec_pin, spec, req2, resp_other), request=req2, response=resp_other)),
                    plan, sha, refused, "names another request record")
        req3, resp3 = self.review("review3", {"first_" + k: v for k, v in self.first.items()})
        self.refuse("review_not_covering_spec", self.with_batch("narrow", self.signed(
            self.text_for(self.spec_pin, spec, req3, resp3), request=req3, response=resp3)),
                    plan, sha, refused, "does not cover the spec")
        for name, change, expect in (
                ("spec_items_not_roster", lambda s: s.update(items=s["items"][:1]), "differ from the roster"),
                ("spec_missing_exclusion", lambda s: s["excluded"].pop("qout1003"), "differ from the roster"),
                ("spec_other_limits", lambda s: s["limits"]["readback"].update(action_seconds=3600),
                 "limits differ"),
                ("spec_other_code", lambda s: s["code"].update({"prepare_rerun_v1.py": "0" * 64}),
                 "code differs"),
                ("spec_other_chain", lambda s: s["chain_sha256"].update({next(iter(s["chain_sha256"])): "0" * 64}),
                 "another chain"),
                ("spec_other_records", lambda s: s["records"].update(x={"decision": "1" * 64, "reply": "1" * 64}),
                 "job records differ"),
                ("spec_other_reply_days", lambda s: s["validity"].update(reply_days=8), "validity rule differs"),
                ("spec_valid_until_field", lambda s: s.update(valid_until_utc=c.now().isoformat()), "batch spec")):
            bad = copy.deepcopy(spec)
            change(bad)
            bad_pin = put(self.tmp / "variants" / ("spec_%s.json" % name), bad)
            self.refuse(name, self.with_batch(name, self.signed(self.approval["request_verbatim"], spec=bad_pin)),
                        plan, sha, refused, expect)
        no_rule = self.approval["request_verbatim"].replace(c.validity_text(spec), "批次有效期：窗口结束")
        self.refuse("body_lacks_validity_rule", self.with_batch("norule", self.signed(no_rule)), plan, sha, refused,
                    "does not name")
        valid = c.batch_valid_until(spec, self.approval)
        with self.assertRaises(ValueError) as caught:
            c.check_rerun_approval(self.member("item1"), plan, sha, at=valid + timedelta(seconds=1))
        self.assertIn("past its validity", str(caught.exception))
        refused["after_batch_validity"] = str(caught.exception)[:90]
        RESULTS["batch_refusals"] = refused

    def test_delayed_reply(self):
        """[R2-1] A window longer than 7 days; the same spec, review and body approved at two reply times one day
        apart: spec SHA, review association and token unchanged; validity = reply + 7 days; a fixed earlier deadline
        wins; a check after the derived validity refuses."""
        t = self.tmp
        now = c.now()
        window = dict(self.window, minutes=10 * 24 * 60, window_start_utc=(now - timedelta(days=3)).isoformat())
        out = {}
        for name, until in (("long", None), ("long_until", (now + timedelta(days=2)).replace(microsecond=0).isoformat())):
            d = t / ("batch_" + name)
            put(d / "WINDOW_CONFIRMATION.json", window)
            prep.batch_spec(t / "state1.json", 6, self.auth, d, with_upload=True, until=until)
            spec_pin = {"path": str((d / prep.BATCH_SPEC).resolve()), "sha256": c.sha(d / prep.BATCH_SPEC)}
            spec = c.check_batch_spec(spec_pin)
            request, response = self.review("review_" + name, {spec_pin["path"]: spec_pin["sha256"],
                                                               **{"first_" + k: v for k, v in self.first.items()}})
            text = self.text_for(spec_pin, spec, request, response)
            records = []
            for days_ago in (2, 1):
                replied = now - timedelta(days=days_ago)
                record = dict(self.signed(text, request=request, response=response, spec=spec_pin),
                              requested_at_utc=(replied - timedelta(minutes=1)).isoformat(),
                              replied_at_utc=replied.isoformat())
                c.check_batch_approval(record)
                records.append(record)
            a, b = records
            self.assertEqual(c.sha(d / prep.BATCH_SPEC), spec_pin["sha256"])  # the approved bytes never change
            self.assertEqual((a["spec"], a["review_request"], a["review_response"], a["user_reply_verbatim"]),
                             (b["spec"], b["review_request"], b["review_response"], b["user_reply_verbatim"]))
            va, vb = c.batch_valid_until(spec, a), c.batch_valid_until(spec, b)
            if until is None:
                self.assertEqual((va, vb), (c.instant(a["replied_at_utc"]) + timedelta(days=7),
                                            c.instant(b["replied_at_utc"]) + timedelta(days=7)))
                self.assertEqual(vb - va, timedelta(days=1))
                self.assertLess(vb, coexist.window_end(window))
            else:
                self.assertEqual((va, vb), (c.instant(until), c.instant(until)))
            with self.assertRaises(ValueError) as caught:
                c.check_batch_approval(a, at=va + timedelta(seconds=1))
            self.assertIn("past its validity", str(caught.exception))
            out[name] = {"spec_sha256": spec_pin["sha256"][:16], "valid_a": va.isoformat(), "valid_b": vb.isoformat(),
                         "token": a["user_reply_verbatim"][:24]}
        RESULTS["delayed_reply"] = out

    def test_preapproval(self):
        """Amendment v5.3: the batch approval rests on the user's pinned standing pre-approval (no token reply). Fixed
        clock (fable-5.2 review notes 1-3): the request 1 h after the pre-approval, every check at a fixed time."""
        t0 = c.instant(c.PREAPPROVAL_AT)
        at = t0 + timedelta(hours=25)
        pin_ = {"path": str((c.HERE.parent.parent / c.PREAPPROVAL_FILE).resolve()), "sha256": c.PREAPPROVAL_SHA}
        base = dict(self.approval, schema=c.BATCH_PREAPPROVAL_SCHEMA, preapproval=pin_,
                    user_reply_verbatim=c.PREAPPROVAL_VERBATIM, replied_at_utc=c.PREAPPROVAL_AT,
                    requested_at_utc=(t0 + timedelta(hours=1)).isoformat())
        plan, sha = self.plan("item1", "LAUNCH_FINAL.json")
        with patch.object(c, "batch_valid_until", lambda spec, approval: at + timedelta(days=1)):
            view = c.check_rerun_approval(self.with_batch("pre_ok", base), plan, sha, at=at)
            self.assertEqual((view["user_reply_verbatim"], view["replied_at_utc"]),
                             (c.PREAPPROVAL_VERBATIM, c.PREAPPROVAL_AT))
            exactly = dict(base, requested_at_utc=(t0 + timedelta(hours=24)).isoformat())
            c.check_rerun_approval(self.with_batch("pre_24h", exactly), plan, sha, at=at)  # exactly 24 h: accepted
            refused = {}
            for name, change, expect in (
                    ("other_file", lambda r: r.update(preapproval=dict(pin_, sha256="0" * 64)), "pinned message"),
                    ("other_text", lambda r: r.update(user_reply_verbatim="同意"), "text or time"),
                    ("other_time", lambda r: r.update(replied_at_utc=(t0 + timedelta(minutes=5)).isoformat()),
                     "text or time"),
                    ("request_before", lambda r: r.update(requested_at_utc=(t0 - timedelta(minutes=1)).isoformat()),
                     "period"),
                    ("request_after_24h", lambda r: r.update(
                        requested_at_utc=(t0 + timedelta(hours=24, minutes=1)).isoformat()), "period"),
                    ("token_schema_without_reply", lambda r: (r.update(schema=c.BATCH_APPROVAL_SCHEMA),
                                                              r.pop("preapproval")), "affirmative token")):
                bad = copy.deepcopy(base)
                change(bad)
                with self.assertRaises((ValueError, KeyError, TypeError), msg=name) as caught:
                    c.check_rerun_approval(self.with_batch("pre_" + name, bad), plan, sha, at=at)
                self.assertIn(expect, str(caught.exception), name)
                refused[name] = str(caught.exception)[:80]
        RESULTS["preapproval"] = refused

    def changed_plan(self, item, name, change, key):
        plan, _ = self.plan(item, name)
        bad = copy.deepcopy(plan)
        change(bad)
        pin_ = put(self.tmp / "variants" / ("%s_%s" % (item, name)), bad)
        member = self.member(item)
        member = dict(member, plan_sha256=dict(member["plan_sha256"], **{key: pin_["sha256"]}))
        return member, bad, pin_["sha256"]

    def test_member_refusals(self):
        refused = {}
        plan1, sha1 = self.plan("item1", "LAUNCH_FINAL.json")
        plan2, sha2 = self.plan("item2", "LAUNCH_FINAL.json")
        m1, m2 = self.member("item1"), self.member("item2")
        self.refuse("item_outside_spec", dict(m2, run_id="qout1003"), plan2, sha2, refused, "not an item")
        self.refuse("item1_other_plans", dict(m1, plan_sha256=dict(m1["plan_sha256"], readback1="1" * 64)),
                    plan1, sha1, refused, "first plans")
        self.refuse("member_names_other_spec", dict(m2, spec={"path": "x", "sha256": "2" * 64}), plan2, sha2, refused,
                    "another batch spec")
        self.refuse("member_plan_differs", m2, plan1, sha1, refused, "another plan")
        up, upsha = self.plan("item1", "UPLOAD_FINAL.json")
        self.refuse("upload_outside_item1", dict(m2, plan_sha256=dict(m2["plan_sha256"], upload=upsha)), up, upsha,
                    refused, "action set")
        for name, item, file, key, change, expect in (
                ("readback_3600s", "item2", "READBACK_R1_FINAL.json", "readback1",
                 lambda p: p["limits"].update(action_seconds=3600), "pinned generator"),
                ("launch_other_return_cap", "item2", "LAUNCH_FINAL.json", "launch",
                 lambda p: p["limits"].update(return_bytes=p["limits"]["return_bytes"] - 1), "pinned generator"),
                # v3: validate_plan runs first and already refuses this one
                ("launch_other_field", "item2", "LAUNCH_FINAL.json", "launch",
                 lambda p: p["payload"].update(codec_task=None), "original batch"),
                ("readback_other_proc_scope", "item2", "READBACK_R2_FINAL.json", "readback2",
                 lambda p: p["payload"].update(proc_scope="other"), "scope or caps differ")):  # validate_plan
            member, bad, badsha = self.changed_plan(item, file, change, key)
            self.refuse(name, member, bad, badsha, refused, expect)
        t = self.tmp
        prep.main([str(t / "state2.json"), "8", self.auth, "--out=" + str(t / "item2_w8")])
        planw, shaw = self.plan("item2_w8", "LAUNCH_FINAL.json")
        self.refuse("launch_other_W", dict(m2, manifest_sha256=c.sha(t / "item2_w8" / "MANIFEST.json"),
                                           plan_sha256=dict(m2["plan_sha256"], launch=shaw)), planw, shaw, refused,
                    "pinned generator")
        later = (c.instant(self.auth) + timedelta(days=1)).isoformat()
        prep.main([str(t / "state2.json"), "6", later, "--out=" + str(t / "item2_auth")])
        plana, shaa = self.plan("item2_auth", "LAUNCH_FINAL.json")
        self.refuse("launch_other_auth_expiry", dict(m2, manifest_sha256=c.sha(t / "item2_auth" / "MANIFEST.json"),
                                                     plan_sha256=dict(m2["plan_sha256"], launch=shaa)), plana, shaa,
                    refused, "authorization expiry")
        real = c.code_closure()
        for name in ("prepare_rerun_v1.py", "amended_state_v1.py", "execute_delegated_action_v14.py",
                     "batch_call_v1.py"):
            key = next(k for k in real if k.endswith("/" + name))
            with patch.object(c, "code_closure", lambda key=key: dict(real, **{key: "0" * 64})):
                self.refuse("changed_code_" + name, m2, plan2, sha2, refused, "code differs")
        # [R2-nb-2] fixed fields are rebuilt from the member's (run, k), not copied from the plan
        for name, file, key, change in (
                ("launch_other_root", "LAUNCH_FINAL.json", "launch",
                 lambda p: p.update(remote_root=p["remote_root"] + "x")),
                ("readback_other_target_entry", "READBACK_R1_FINAL.json", "readback1",
                 lambda p: p["payload"].update(target_entry="a4_dr_lout1001")),
                ("readback_other_entry", "READBACK_R2_FINAL.json", "readback2",
                 lambda p: p.update(entry="a4_dr_lout1001_r2"))):
            member, bad, badsha = self.changed_plan("item2", file, change, key)
            with self.assertRaises((ValueError, KeyError, TypeError), msg=name) as caught:
                c.check_rerun_approval(member, bad, badsha)
            refused[name] = str(caught.exception)[:90]
        # a valid launch plan of another run (item 1's), self-consistently named by item 2's member: validate_plan
        # accepts it; the rebuild from the member's (run, k) refuses it
        m2x = dict(m2, plan_sha256=dict(m2["plan_sha256"], launch=sha1))
        self.refuse("launch_of_another_run", m2x, plan1, sha1, refused, "pinned generator")
        RESULTS["member_refusals"] = refused

    def test_window_binding(self):
        spec = json.loads(self.spec_path.read_bytes())
        c.check_batch_window(spec, spec["window"]["sha256"], {})
        refused = {}
        for name, window_sha, records in (("substituted_window", "3" * 64, {}),
                                          ("substituted_records", spec["window"]["sha256"],
                                           {"task_X": {"decision": {"sha256": "4" * 64}, "reply": {"sha256": "5" * 64}}})):
            with self.assertRaises(ValueError) as caught:
                c.check_batch_window(spec, window_sha, records)
            refused[name] = str(caught.exception)[:80]
        RESULTS["window_binding"] = refused


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True,
                     ensure_ascii=False))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
