# -*- coding: utf-8 -*-
"""Executor v14 round 3: other-mainline descendants in the probe reading and the coverage checks (server; suite
`probedesc`; code review round 3, item 2).

The probe text is built from this folder's own executor constants (its probe chain and OTHER_MAINLINE_ROOT), so the
same test runs on 243 (RERUN_V1) and on 241 (RERUN_V1_241). Each case runs the executor's own sequence: P1
`parse_probe` (unrecognised same-account processes), then P2 `coexistence_evidence_v2.classify` on the same probe text
and `check_coverage` (waiter refusal, then GPU work needs a listed job), which the gate and runner repeat through
validate_approval. One attribution (`coexistence_evidence_v2.attribute`) decides both. The other mainline's job
`task_X_formal` is the listed job unless a case says otherwise.
Accepted: the job's nvidia-smi child and a grandchild; a descendant holding GPU memory when its job is listed.
Refused: a rootless waiter child (`python /tmp/wait.py`); a rootless pre-GPU training child of an unlisted job; a
descendant on the GPU of an unlisted job; a process with the same command line but another parent (P1); no
coexistence record (P1); a stray child of the probe's own sshd (P1).
Round 4 item 1 (membership and job identity are separate): an X parent with a Y child (the child names
`task_Y_formal`, with and without the other mainline's root in its command line) needs Y's own coverage; a child with
the environment root but no job key of its own inherits X.
usage: python -I -B test_probe_descendants_v1.py
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v14 as ex  # noqa: E402

coexist = ex.c.coexist
RESULTS = {}
JOB = "task_X_formal"
QUERY = "nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits"


def job_script(job, name):
    """A script path in this site's job-key form (243: under the other mainline's root; 241: its code tree)."""
    for script in ("%s/code/%s/%s" % (ex.OTHER_MAINLINE_ROOT, job, name),
                   "/home/thsxw/unitraj_formal/code/%s/%s" % (job, name)):
        if coexist.job_key("python " + script) == job:
            return script
    raise AssertionError("no job-key form for this site")


def job_args():
    return "%s/env/bin/python -B %s job.json" % (ex.OTHER_MAINLINE_ROOT, job_script(JOB, "supervise_local.py"))


def probe(extra_rows, apps=()):
    rows = ["    PID    PPID     SID STAT     ELAPSED COMMAND         COMMAND",
            "     10       9       9 S          00:00 sshd            sshd: thsxw@notty"]
    parent = 10
    for i, args in enumerate(ex.PROBE_CHAIN):
        pid = 11 + i
        rows.append("%7d %7d %7d S          00:00 %-15s %s" % (pid, parent, 11, args.split()[0].split("/")[-1][:15], args))
        parent = pid
    rows.append("     50       1      50 Ss      05:00:00 python          " + job_args())
    rows.extend(extra_rows)
    gpu = ["===GPU", "20, 32607, 0", "===APPS"] + ["%d, %d" % a for a in apps]
    return "\n".join(rows + gpu) + "\n"


def child(pid, ppid, comm, args):
    return "%7d %7d      50 S          00:00 %-15s %s" % (pid, ppid, comm, args)


HELPER = child(60, 50, "nvidia-smi", QUERY)
GRANDCHILD = child(70, 60, "sh", "sh -c true")
WAITER = child(61, 50, "python", "python /tmp/wait.py")
PRE_GPU = child(62, 50, "python", "python /home/user/train_entry.py --mode train")


def full(text, listed):
    """The executor's sequence: P1, then P2 (classification and coverage) on the same probe text."""
    summary = ex.parse_probe(text, coexist=True)
    processes = coexist.classify(*coexist.parse_rows(text))
    coexist.check_coverage(processes, listed, True)
    return summary, processes


Y = "task_Y_formal"


def y_child(with_root):
    head = ("%s/env/bin/python" % ex.OTHER_MAINLINE_ROOT) if with_root else "python"
    return child(63, 50, "python", "%s %s --mode train" % (head, job_script(Y, "train_entry.py")))


class Identity(unittest.TestCase):
    """Round 4 item 1: an explicit job key is never replaced by an ancestor's; only a keyless member inherits."""
    def test_explicit_child_job_needs_its_own_coverage(self):
        found = {}
        for with_root in (False, True):
            text = probe([y_child(with_root)])
            jobs = coexist.attribute(coexist.parse_rows(text)[0])
            self.assertEqual(jobs[63], Y)
            with self.assertRaises(ValueError) as caught:
                full(text, {JOB})  # Y is not listed: X's reply never covers it
            self.assertIn("63", str(caught.exception))
            full(text, {JOB, Y})  # Y listed: covered
            found["root_in_child" if with_root else "no_root_in_child"] = "refused under X alone, covered with Y"
        RESULTS["explicit_child_job"] = found

    def test_keyless_environment_child_inherits(self):
        keyless = child(64, 50, "python", "%s/env/bin/python /tmp/x.py --mode train" % ex.OTHER_MAINLINE_ROOT)
        text = probe([keyless], apps=[(64, 500)])
        self.assertEqual(coexist.attribute(coexist.parse_rows(text)[0])[64], JOB)
        full(text, {JOB})
        with self.assertRaises(ValueError):
            full(text, set())
        orphan = child(65, 1, "python", "%s/env/bin/python /tmp/x.py --mode train" % ex.OTHER_MAINLINE_ROOT)
        text = probe([orphan], apps=[(65, 500)])
        self.assertIsNone(coexist.attribute(coexist.parse_rows(text)[0])[65])  # no keyed ancestor: no job
        with self.assertRaises(ValueError):
            full(text, {JOB})
        RESULTS["keyless_child"] = "inherits X; a keyless member without a keyed ancestor has no job (GPU work refused)"


class Descendants(unittest.TestCase):
    def test_accepted(self):
        summary, processes = full(probe([HELPER, GRANDCHILD]), {JOB})
        self.assertEqual(summary["coexist_rows"], 3)
        self.assertEqual({p["pid"] for p in processes}, {50, 60, 70})
        self.assertEqual({p["job"] for p in processes}, {JOB})  # descendants inherit the job of their ancestor
        job = JOB
        summary, processes = full(probe([PRE_GPU], apps=[(62, 900)]), {job})  # GPU descendant of a listed job
        self.assertTrue([p for p in processes if p["pid"] == 62][0]["gpu_work"])
        RESULTS["accepted"] = {"helper_and_grandchild": 3, "gpu_descendant_of_listed_job": True, "job": job}

    def test_refusals(self):
        job = JOB
        # the job process itself (supervise_local.py) shows no waiter and no GPU work, so each refusal below is
        # caused by the named descendant; the message must name that pid
        cases = {
            "rootless_waiter_child": (probe([WAITER]), {job}, "61"),
            "rootless_pre_gpu_child_unlisted_job": (probe([PRE_GPU]), set(), "62"),
            "gpu_descendant_unlisted_job": (probe([HELPER], apps=[(60, 100)]), set(), "60"),
            "not_a_descendant": (probe([child(60, 1, "nvidia-smi", QUERY)]), {job}, "60"),
            "child_of_own_sshd": (probe([child(80, 10, "sh", "sh -c true")]), {job}, "80"),
        }
        full(probe([]), set())  # the job process alone is covered by the window confirmation
        refused = {}
        for name, (text, listed, pid) in cases.items():
            with self.assertRaises(ValueError, msg=name) as caught:
                full(text, listed)
            self.assertIn(pid, str(caught.exception), name)
            refused[name] = str(caught.exception)[:90]
        with self.assertRaises(ValueError) as caught:
            ex.parse_probe(probe([HELPER]), coexist=None)
        refused["no_coexistence_record"] = str(caught.exception)[:70]
        RESULTS["refused"] = refused


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
