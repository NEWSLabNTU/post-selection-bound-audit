# -*- coding: utf-8 -*-
"""Package 2g executor v16g probe parsing (server, CPU). Suite `p2gprobe`. PACKAGE2G_PROBE_SSHD_DESIGN_V1.md section 4
(design PASS CODEX_REVIEW_ATTEMPT46; its non-blocking items 1-2).

Real probe outputs (FIXTURES_P2G, byte copies of SERVER_PROBES/<label>/{PROBE.json, stdout.txt}):
1  e2r1_p, e2r1_p2 (3 same-account sshd): frozen v16f refuses ("exactly one same-account sshd"), v16g accepts with
   recorded_other_sessions 2; e2m_171322 (2 sshd) likewise with 1.
2  e2ub_p, e2la_p (1 sshd): v16f and v16g summaries are equal apart from recorded_other_sessions 0 (coexist on and off).
3  e2m_170722 (3 sshd and the running b2 tree): with the b2 readback own_root (task_identity, spec SHA, launch SHA) v16g
   accepts and the tree is own; without own_root the b2 rows refuse ("could be ours"); e2m_170622 (1 sshd + tree) gives
   the same under v16f and v16g.
4  adversarial edits of e2r1_p2: a second full probe chain under another sshd; a missing head; a head whose parent is a
   bash row; a head whose parent is a non-thsxw sshd; a duplicated inner chain link; another session's child naming our
   WORK root -> refuse; another session's child with an other-mainline command line -> accepted, recorded; a GPU
   threshold above free memory -> refuse.
5  check_probe end to end on copied probe folders: accepted with a CLEAR inspection of the exact bytes; refused for an
   inspection of other bytes, a non-CLEAR inspection, a record whose stdout SHA differs, and a record whose argv differs.
6  the derive script reproduces v16g byte for byte from the frozen v16f, and the code-body difference is limited to
   parse_probe's sshd selection and the summary field.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
CHAIN = STEP2 / "CHAIN_S2EF"
FIX = STEP2 / "FIXTURES_P2G"
sys.path.insert(0, str(CHAIN))
import execute_delegated_action_v16f as old  # noqa: E402
import execute_delegated_action_v16g as new  # noqa: E402

c = new.c
RESULTS = {}
B2 = "a4_s2e_b99548f5_b2"
B2_SPEC = "38fbc12b40a67a234d0e69b673cbeb8876cf5cd5af084528aca375065f4b68e6"
B2_LAUNCH = "e89861f3393c5442f3efb5f7daaebc93060858810279a90803724e2332a6c2b7"


def stdout(label):
    return (FIX / label / "stdout.txt").read_bytes().decode("utf-8")


def strip(summary):
    return {k: v for k, v in summary.items() if k != "recorded_other_sessions"}


def rows_of(text):
    return text.split("\n")


def find(lines, args):
    hits = [i for i, l in enumerate(lines) if l.split(None, 6)[6:7] == [args]]
    assert len(hits) == 1, (args[:60], len(hits))
    return hits[0]


def row(pid, ppid, sid, stat, etime, comm, args):
    return "%7d %7d %7d %-4s %11s %-15s %s" % (pid, ppid, sid, stat, etime, comm, args)


def insert_before_gpu(lines, new_rows):
    g = lines.index("===GPU")
    return lines[:g] + new_rows + lines[g:]


def other_sshd_pid(lines):
    head_ppid = int(lines[find(lines, new.PROBE_CHAIN[0])].split()[1])
    pids = [int(l.split()[0]) for l in lines[1:lines.index("===GPU")] if l.split(None, 6)[6:7] == ["sshd: thsxw@notty"]]
    others = [p for p in pids if p != head_ppid]
    assert others
    return others[0]


class Probe(unittest.TestCase):
    def test_1_multi_session(self):
        out = {}
        for label, extra in (("e2r1_p", 2), ("e2r1_p2", 2), ("e2m_171322", 1)):
            text = stdout(label)
            with self.assertRaisesRegex(ValueError, "exactly one same-account sshd"):
                old.parse_probe(text, coexist=True)
            s = new.parse_probe(text, coexist=True)
            self.assertEqual(s["recorded_other_sessions"], extra)
            out[label] = {"v16f": "refused", "v16g_other_sessions": extra}
        RESULTS["1_multi_session"] = out

    def test_2_single_session_equal(self):
        out = {}
        for label in ("e2ub_p", "e2la_p"):
            for coexist in (True, None):
                a = old.parse_probe(stdout(label), coexist=coexist)
                b = new.parse_probe(stdout(label), coexist=coexist)
                self.assertEqual(b["recorded_other_sessions"], 0)
                self.assertEqual(strip(b), a)
            out[label] = "v16f == v16g (coexist on/off)"
        RESULTS["2_single_session_equal"] = out

    def own_root(self):
        return {"identity": c.task_identity(B2), "spec_sha": B2_SPEC, "launch_sha": B2_LAUNCH}

    def test_3_target_tree(self):
        out = {}
        s = new.parse_probe(stdout("e2m_170722"), coexist=True, own_root=self.own_root())
        self.assertEqual(s["recorded_other_sessions"], 2)
        self.assertFalse(any(B2 in r for r in s["recorded_others"]))
        out["e2m_170722_with_target"] = "accepted; b2 tree own; 2 other sessions recorded"
        with self.assertRaisesRegex(ValueError, "could be ours"):
            new.parse_probe(stdout("e2m_170722"), coexist=True)
        out["e2m_170722_without_target"] = "refused (could be ours)"
        a = old.parse_probe(stdout("e2m_170622"), coexist=True, own_root=self.own_root())
        b = new.parse_probe(stdout("e2m_170622"), coexist=True, own_root=self.own_root())
        self.assertEqual(strip(b), a)
        out["e2m_170622_equal"] = True
        RESULTS["3_target_tree"] = out

    def test_4_adversarial(self):
        out = {}
        base = rows_of(stdout("e2r1_p2"))
        h = find(base, new.PROBE_CHAIN[0])
        chain = [base[find(base, args)] for args in new.PROBE_CHAIN]
        osshd = other_sshd_pid(base)

        def refuses(name, lines, pattern):
            with self.assertRaisesRegex(ValueError, pattern, msg=name):
                new.parse_probe("\n".join(lines), coexist=True)
            out[name] = "refused"

        dup = []
        prev = osshd
        for i, line in enumerate(chain):  # a second full chain under another sshd
            p = line.split(None, 6)
            dup.append(row(9000001 + i, prev, 9000001, p[3], p[4], p[5], p[6]))
            prev = 9000001 + i
        refuses("second_chain", insert_before_gpu(base, dup), "exactly one probe chain head")
        refuses("missing_head", base[:h] + base[h + 1:], "exactly one probe chain head")
        p = base[h].split(None, 6)
        bash = [l for l in base[1:base.index("===GPU")] if l.split(None, 6)[6:7] == ["bash --noprofile --norc -s"]][0]
        bad = list(base)
        bad[h] = row(int(p[0]), int(bash.split()[0]), int(p[2]), p[3], p[4], p[5], p[6])
        refuses("head_parent_bash", bad, "parent is not one same-account sshd")
        own_sshd = int(p[1])
        bad = [l if not (l.split(None, 1)[:1] == [str(own_sshd)]) else
               row(own_sshd, int(l.split()[1]), int(l.split()[2]), l.split()[3], l.split()[4], "sshd", "sshd: other@notty")
               for l in base]
        refuses("head_parent_foreign_sshd", bad, "parent is not one same-account sshd")
        q = chain[2].split(None, 6)
        refuses("duplicate_inner_link", insert_before_gpu(base, [row(9100001, int(q[1]), int(q[2]), q[3], q[4], q[5], q[6])]),
                "chain differs")
        ours = row(9200001, osshd, osshd, "S", "00:10", "python", "python " + c.WORK + "/a4_x/thing.py")
        refuses("other_session_child_names_our_work", insert_before_gpu(base, [ours]), "could be ours")
        mainline = row(9300001, osshd, osshd, "S", "00:10", "python",
                       "python -B " + new.OTHER_MAINLINE_ROOT + "/env/x/bin/python job.py")
        s = new.parse_probe("\n".join(insert_before_gpu(base, [mainline])), coexist=True)
        self.assertEqual(s["recorded_other_sessions"], 2)
        out["other_session_child_other_mainline"] = "accepted, attributed/recorded"
        free = new.parse_probe("\n".join(base), coexist=True)["gpu_free_mib"]
        with self.assertRaisesRegex(ValueError, "GPU free"):
            new.parse_probe("\n".join(base), coexist=True, gpu_needed_mib=free + 1)
        out["gpu_threshold"] = "refused above free %d MiB" % free
        RESULTS["4_adversarial"] = out

    def test_5_check_probe(self):
        out = {}
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)

        def folder(name, *, record_edit=None, inspection=None):
            d = tmp / name / "e2r1_p2"
            shutil.copytree(FIX / "e2r1_p2", d)
            raw = (d / "stdout.txt").read_bytes()
            record = json.loads((d / "PROBE.json").read_bytes())
            if record_edit:
                record.update(record_edit)
                (d / "PROBE.json").write_bytes(json.dumps(record).encode())
            ins = {"probe_label": "e2r1_p2", "stdout_sha256": hashlib.sha256(raw).hexdigest(), "verdict": "CLEAR",
                   "inspected_by": "TEST p2gprobe"}
            ins.update(inspection or {})
            (d / "INSPECTION.json").write_bytes(json.dumps(ins).encode())
            return d

        record, finished, summary, pin = new.check_probe(folder("ok"), "e2r1_p2", None, True, None)
        self.assertEqual(summary["recorded_other_sessions"], 2)
        out["accepted"] = "CLEAR inspection of the exact bytes"
        for name, kw, pattern in (
                ("inspection_other_bytes", {"inspection": {"stdout_sha256": "0" * 64}}, "inspection"),
                ("inspection_not_clear", {"inspection": {"verdict": "WAIT"}}, "inspection"),
                ("record_stdout_sha", {"record_edit": {"stdout_sha256": "0" * 64}}, "probe record"),
                ("record_argv", {"record_edit": {"argv": ["ssh", "x"]}}, "probe record")):
            with self.assertRaisesRegex(ValueError, pattern, msg=name):
                new.check_probe(folder(name, **kw), "e2r1_p2", None, True, None)
            out[name] = "refused"
        RESULTS["5_check_probe"] = out

    def test_6_derive(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        proc = subprocess.run([sys.executable, "-I", "-B", str(STEP2 / "P2G_BUILD_PARTS" / "derive_executor_v16g.py"),
                               str(CHAIN / "execute_delegated_action_v16f.py"), str(tmp / "v16g.py")],
                              capture_output=True, timeout=300)
        self.assertEqual(proc.returncode, 0, proc.stderr[-1500:])
        self.assertEqual((tmp / "v16g.py").read_bytes(), (CHAIN / "execute_delegated_action_v16g.py").read_bytes())
        a = (CHAIN / "execute_delegated_action_v16f.py").read_text(encoding="utf-8")
        b = (CHAIN / "execute_delegated_action_v16g.py").read_text(encoding="utf-8")
        body = lambda t: t[t.index('"""', t.index('"""') + 3) + 3:]
        import difflib
        changed = [l for l in difflib.unified_diff(body(a).splitlines(), body(b).splitlines(), lineterm="", n=0)
                   if l[:1] in "+-" and not l.startswith(("+++", "---"))]
        self.assertTrue(all(re.search(r"sshd|head|other_sessions|v16g|parent", l) for l in changed), changed)
        RESULTS["6_derive"] = {"reproduced": True, "changed_lines": len(changed)}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
