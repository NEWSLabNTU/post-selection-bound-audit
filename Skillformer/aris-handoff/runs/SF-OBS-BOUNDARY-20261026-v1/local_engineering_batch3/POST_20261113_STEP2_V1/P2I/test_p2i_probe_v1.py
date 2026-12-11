# -*- coding: utf-8 -*-
"""Package 2i executor v16i probe regression (server, CPU). Suite `p2iprobe`. Supplies the obligation that
PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 3 item 3 named as "p2gprobe through chain s2ei" and that the supplied
runs did not evidence (CODEX_REVIEW_ATTEMPT58 non-blocking item 4).

Executor v16i (chain s2ei) is derived from the frozen v16g by name swaps only. Its probe parsing must behave exactly
as v16g's on the same inputs. On every real probe fixture of package 2g (FIXTURES_P2G: e2r1_p, e2r1_p2, e2ub_p, e2la_p,
e2m_170622, e2m_170722, e2m_171322), with coexist on and off, with and without the b2 readback own_root, and on the
p2g adversarial edits of e2r1_p2 (a second full probe chain under another sshd, a missing head, a non-thsxw parent
sshd, another session's child naming our WORK root), v16i.parse_probe and v16g.parse_probe give the same result: the
same summary, or a refusal with the same message. The PROBE_CHAIN constants are equal.
Chain naming (found by the first run t241p2i3, disclosed): common's own-process patterns name the chain's supervisor
file, so v16i recognizes an s2ei tree (supervisor v17i) as own and an s2ef tree (v17, e.g. the real running b2 in
e2m_170622 / e2m_170722) as not own. The tree fixtures are therefore compared with the supervisor file renamed to
v17i for v16i (the summary compared after mapping the name back), and v16i on the ORIGINAL s2ef tree with own_root is
asserted to refuse ("could be ours"): an s2ei action is refused while an s2ef batch still runs.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
FIX = STEP2 / "FIXTURES_P2G"
sys.path.insert(0, str(STEP2 / "CHAIN_S2EF"))
import execute_delegated_action_v16g as g  # noqa: E402
sys.path.insert(0, str(STEP2 / "CHAIN_S2EI"))
import execute_delegated_action_v16i as i  # noqa: E402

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
    head = find(base, g.PROBE_CHAIN[0])
    gpu = base.index("===GPU")
    pids = [int(line.split()[0]) for line in base[1:gpu] if line.split(None, 6)[6:7] == ["sshd: thsxw@notty"]]
    head_ppid = int(base[head].split()[1])
    other = [p for p in pids if p != head_ppid][0]
    cases = {}
    chain = [base[find(base, args)] for args in g.PROBE_CHAIN]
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
    child = row(910000, other, 910000, "S", "00:00", "python", "python " + g.OWN_WORK + "x.py")
    cases["other_session_child_names_work"] = base[:gpu] + [child] + base[gpu:]
    return {k: "\n".join(v) for k, v in cases.items()}


class Probe(unittest.TestCase):
    def test_constants(self):
        self.assertEqual(g.PROBE_CHAIN, i.PROBE_CHAIN)
        self.assertEqual(g.OWN_WORK, i.OWN_WORK)
        RESULTS["constants"] = "PROBE_CHAIN and OWN_WORK equal"

    def test_fixtures_equal(self):
        own = {"identity": g.c.task_identity(B2), "spec_sha": B2_SPEC, "launch_sha": B2_LAUNCH}
        out = {}
        for label in LABELS:
            text = stdout(label)
            tree = V17 in text
            text_i = text.replace(V17, V17I)
            for coexist in (True, None):
                for own_root in (None, own):
                    a = outcome(g, text, coexist=coexist, own_root=own_root)
                    b = outcome(i, text_i, coexist=coexist, own_root=own_root)
                    self.assertEqual(a, (b[0], b[1].replace(V17I, V17)), (label, coexist, own_root is not None))
                    if tree and own_root is not None:
                        cross = outcome(i, text, coexist=coexist, own_root=own_root)
                        self.assertEqual(cross[0], "REFUSED", (label, coexist))
                        self.assertIn("could be ours", cross[1])
            out[label] = (outcome(i, text_i, coexist=True)[0] + " (v16i == v16g, 4 variants"
                          + ("; supervisor renamed v17i; v16i on the s2ef tree refuses" if tree else "") + ")")
        RESULTS["fixtures"] = out

    def test_adversarial_equal(self):
        out = {}
        for name, text in adversarial().items():
            a = outcome(g, text, coexist=True)
            b = outcome(i, text, coexist=True)
            self.assertEqual(a, b, name)
            out[name] = a[0] + ": " + a[1][:70] if a[0] == "REFUSED" else a[0]
        RESULTS["adversarial"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
