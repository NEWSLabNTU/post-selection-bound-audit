# -*- coding: utf-8 -*-
"""Package 2j executor v16j probe regression (server, CPU). Suite `p2jprobe`. PACKAGE2J_V64_CAP_DESIGN_V3.md section 4
item 3 ("p2jprobe: v16j equals v16i").

Executor v16j (chain s2ej) is derived from the frozen v16i by name swaps only, and both chains name the same supervisor
file (a4_detached_supervisor_v17i.py: s2ej holds a byte copy). So v16j.parse_probe must equal v16i.parse_probe on the
same input, without any name mapping. Inputs: every real probe fixture of package 2g (FIXTURES_P2G: e2r1_p, e2r1_p2,
e2ub_p, e2la_p, e2m_170622, e2m_170722, e2m_171322), each as recorded and with the supervisor file renamed v17 -> v17i
(the tree as an s2ei or s2ej batch shows it), with coexist on and off and with and without the b2 readback own_root;
and the p2g adversarial edits of e2r1_p2 (built here as in test_p2i_probe_v1). Equal means the same summary, or a
refusal with the same message. PROBE_CHAIN and OWN_WORK are equal.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
FIX = STEP2 / "FIXTURES_P2G"
sys.path.insert(0, str(STEP2 / "CHAIN_S2EI"))
import execute_delegated_action_v16i as i  # noqa: E402
sys.path.insert(0, str(STEP2 / "CHAIN_S2EJ"))
import execute_delegated_action_v16j as j  # noqa: E402

RESULTS = {}
V17, V17I = "a4_detached_supervisor_v17.py", "a4_detached_supervisor_v17i.py"
LABELS = ("e2r1_p", "e2r1_p2", "e2ub_p", "e2la_p", "e2m_170622", "e2m_170722", "e2m_171322")
B2 = "a4_s2e_b99548f5_b2"
B2_SPEC = "38fbc12b40a67a234d0e69b673cbeb8876cf5cd5af084528aca375065f4b68e6"
B2_LAUNCH = "e89861f3393c5442f3efb5f7daaebc93060858810279a90803724e2332a6c2b7"


def outcome(module, text, **kw):
    try:
        return ("OK", json.dumps(module.parse_probe(text, **kw), sort_keys=True, default=str))
    except ValueError as exc:
        return ("REFUSED", str(exc))


def stdout(label):
    return (FIX / label / "stdout.txt").read_bytes().decode("utf-8")


def find(lines, args):
    hits = [n for n, line in enumerate(lines) if line.split(None, 6)[6:7] == [args]]
    assert len(hits) == 1, (args[:60], len(hits))
    return hits[0]


def row(pid, ppid, sid, stat, etime, comm, args):
    return "%7d %7d %7d %-4s %11s %-15s %s" % (pid, ppid, sid, stat, etime, comm, args)


def adversarial():
    base = stdout("e2r1_p2").split("\n")
    head = find(base, i.PROBE_CHAIN[0])
    gpu = base.index("===GPU")
    pids = [int(line.split()[0]) for line in base[1:gpu] if line.split(None, 6)[6:7] == ["sshd: thsxw@notty"]]
    head_ppid = int(base[head].split()[1])
    other = [p for p in pids if p != head_ppid][0]
    cases = {}
    chain = [base[find(base, args)] for args in i.PROBE_CHAIN]
    second = [row(900000 + n, other if n == 0 else 900000 + n - 1, 900000, "S", "00:00",
                  "x", line.split(None, 6)[6]) for n, line in enumerate(chain)]
    cases["second_chain_other_sshd"] = base[:gpu] + second + base[gpu:]
    cases["missing_head"] = base[:head] + base[head + 1:]
    swapped = list(base)
    parent = [n for n, line in enumerate(base) if line.split()[0:1] == [str(head_ppid)]][0]
    fields = swapped[parent].split(None, 6)
    swapped[parent] = row(int(fields[0]), int(fields[1]), int(fields[2]), fields[3], fields[4], fields[5],
                          "sshd: other@notty")
    cases["non_thsxw_parent_sshd"] = swapped
    child = row(910000, other, 910000, "S", "00:00", "python", "python " + i.OWN_WORK + "x.py")
    cases["other_session_child_names_work"] = base[:gpu] + [child] + base[gpu:]
    return {k: "\n".join(v) for k, v in cases.items()}


class Probe(unittest.TestCase):
    def test_constants(self):
        self.assertEqual(i.PROBE_CHAIN, j.PROBE_CHAIN)
        self.assertEqual(i.OWN_WORK, j.OWN_WORK)
        self.assertNotEqual(i.__file__, j.__file__)
        self.assertEqual(Path(j.c.__file__).name, "a4_action_common_v26j.py")
        RESULTS["constants"] = "PROBE_CHAIN and OWN_WORK equal; v16j runs on common v26j"

    def test_fixtures_equal(self):
        own = {"identity": i.c.task_identity(B2), "spec_sha": B2_SPEC, "launch_sha": B2_LAUNCH}
        self.assertEqual(own["identity"], j.c.task_identity(B2))
        out = {}
        for label in LABELS:
            recorded = stdout(label)
            variants = {"recorded": recorded}
            if V17 in recorded:
                variants["renamed_v17i"] = recorded.replace(V17, V17I)
            seen = []
            for vname, text in variants.items():
                for coexist in (True, None):
                    for own_root in (None, own):
                        a = outcome(i, text, coexist=coexist, own_root=own_root)
                        b = outcome(j, text, coexist=coexist, own_root=own_root)
                        self.assertEqual(a, b, (label, vname, coexist, own_root is not None))
                        seen.append("%s/%s/%s:%s" % (vname, "co" if coexist else "noco", "own" if own_root else "-",
                                                     a[0]))
            out[label] = "v16j == v16i on %d inputs: %s" % (len(seen), ", ".join(seen))
        RESULTS["fixtures"] = out

    def test_adversarial_equal(self):
        out = {}
        for name, text in adversarial().items():
            a = outcome(i, text, coexist=True)
            b = outcome(j, text, coexist=True)
            self.assertEqual(a, b, name)
            out[name] = a[0] + ": " + a[1][:70] if a[0] == "REFUSED" else a[0]
        RESULTS["adversarial"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
