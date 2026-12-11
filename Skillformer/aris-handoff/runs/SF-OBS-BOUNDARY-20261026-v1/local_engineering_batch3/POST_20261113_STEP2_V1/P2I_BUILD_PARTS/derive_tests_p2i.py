# -*- coding: utf-8 -*-
"""Derive the package-2i server tests (test only; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 3 items 3 and 5) from the
frozen package-2f tests (P2F_FROZEN_SHAS_20261116.txt) by asserted replacements:
- P2I/test_p2i_remote_v1.py (suite p2irem) from P2F/test_p2f_remote_v1.py: chain s2ei names; after the batch ends,
  the test also asserts that the watchdog published watchdog.json with status NOT_NEEDED and left no .pending
  (design 3 item 3);
- P2I/test_p2i_gate_v1.py (suite p2igate) from P2F/test_p2f_gate_v1.py: chain s2ei names, so its T4c runs the B1
  regression with finish_proven_withdraw_v1i (stop after the policy commit before any row and after 3 of 6 rows;
  idempotent second run); the legacy recovery tool path points at P2F (it stays there);
- P2I/p2i_fixture_v1.py from P2F/p2f_fixture_v1.py: chain s2ei names; test_bundle also writes the chain's supervisor
  v17i bytes into the TEST bundle (disclosed: the uploaded b1 bundle holds v17; remote v18i launches v17i).
Docstrings keep the predecessor text under a new header.
usage: python -I -B derive_tests_p2i.py <STEP2 folder>
"""
import hashlib
import re
import sys
from pathlib import Path

SRC = {
    "remote": ("P2F/test_p2f_remote_v1.py", "e28cd02a05499a1b5294ea67639af060952c9dc302d1b41dce33ecbe707e15fe",
               "P2I/test_p2i_remote_v1.py"),
    "gate": ("P2F/test_p2f_gate_v1.py", "c880a6ca7a52f567f95ca102e8f39b25a1fd3ff878e163198810997a08e1699c",
             "P2I/test_p2i_gate_v1.py"),
    "fixture": ("P2F/p2f_fixture_v1.py", "348dc51ade4be3949a20f39bad3d17331a392b36d55b234087f6228458293410",
                "P2I/p2i_fixture_v1.py"),
}
RENAME = {"a4_action_common_v26f": "a4_action_common_v26i", "a4_action_gate_v26f": "a4_action_gate_v26i",
          "a4_action_runner_v26f": "a4_action_runner_v26i", "bindings_s2_v2f": "bindings_s2_v2i",
          "a4_detached_remote_v18f": "a4_detached_remote_v18i", "a4_detached_supervisor_v17": "a4_detached_supervisor_v17i",
          "finish_proven_withdraw_v1": "finish_proven_withdraw_v1i", "CHAIN_S2EF": "CHAIN_S2EI",
          "p2f_fixture_v1": "p2i_fixture_v1"}
COUNTS = {
    "remote": {"a4_action_common_v26f": 1, "a4_action_runner_v26f": 1, "bindings_s2_v2f": 1, "a4_detached_remote_v18f": 1,
               "a4_detached_supervisor_v17": 1, "CHAIN_S2EF": 1, "p2f_fixture_v1": 1},
    "gate": {"a4_action_common_v26f": 2, "a4_action_gate_v26f": 1, "a4_action_runner_v26f": 1, "bindings_s2_v2f": 1,
             "a4_detached_remote_v18f": 1, "finish_proven_withdraw_v1": 1, "CHAIN_S2EF": 1, "p2f_fixture_v1": 1},
    "fixture": {"a4_action_common_v26f": 1},
}
EDITS = {
    "remote": [
        ('        self.assertEqual(left, [], "processes of ours still carry the marker")\n',
         '        self.assertEqual(left, [], "processes of ours still carry the marker")\n'
         '        watchdog = json.loads((root / "watchdog.json").read_bytes())  # p2i: the receipt was published\n'
         '        self.assertEqual(watchdog["status"], "NOT_NEEDED")\n'
         '        self.assertFalse((root / "watchdog.json.pending").exists(), "the watchdog proof stayed pending")\n'),
        ('"marker_processes_after": 0, "controls_written": controls}',
         '"marker_processes_after": 0, "controls_written": controls,\n'
         '                "watchdog_receipt": "watchdog.json NOT_NEEDED published, no .pending"}'),
        ('    spec = importlib.util.spec_from_file_location("a4_detached_remote_v18_frozen_t2f", str(path))\n',
         '    if str(STEP2 / "CHAIN_S2EF") not in sys.path:  # p2i: the frozen v18 imports supervisor v17 (the s2ef copy)\n'
         '        sys.path.append(str(STEP2 / "CHAIN_S2EF"))\n'
         '    spec = importlib.util.spec_from_file_location("a4_detached_remote_v18_frozen_t2f", str(path))\n'),
    ],
    "gate": [
        ('str(HERE / "recover_nonstart_v1.py")', 'str(STEP2 / "P2F" / "recover_nonstart_v1.py")'),
    ],
    "fixture": [
        ('    (dst / "a4_remote_stage_v20.py").write_bytes(SHIM.encode("utf-8"))\n',
         '    (dst / "a4_remote_stage_v20.py").write_bytes(SHIM.encode("utf-8"))\n'
         '    # p2i TEST (disclosed): the chain\'s supervisor v17i beside the uploaded b1 bundle\'s v17 (remote v18i launches v17i)\n'
         '    (dst / "a4_detached_supervisor_v17i.py").write_bytes((STEP2 / "CHAIN_S2EI" / "a4_detached_supervisor_v17i.py").read_bytes())\n'),
    ],
}
HEADER = ("{new} (package 2i test, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 3). Derived from the frozen "
          "{old} ({sha8}...) by P2I_BUILD_PARTS/derive_tests_p2i.py: chain s2ei names in the code body{extra}.\n"
          "Predecessor text follows.\n\n")
EXTRA = {"remote": "; the watchdog receipt assertion after the batch ends; CHAIN_S2EF appended to the path for the frozen v18 regression (it imports supervisor v17)",
         "gate": "; the legacy recovery tool path points at P2F",
         "fixture": "; test_bundle writes the chain's supervisor v17i into the TEST bundle (disclosed)"}
TOKEN = r"\b{}(?![0-9A-Za-z])"


def main(step2):
    step2 = Path(step2).resolve()
    for key, (src, expected, dst) in SRC.items():
        raw = (step2 / src).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == expected and b"\r" not in raw, src
        text = raw.decode("utf-8")
        start = text.index('"""')
        end = text.index('"""', start + 3) + 3
        pre, doc, body = text[:start], text[start:end], text[end:]
        for old, n in COUNTS[key].items():
            pattern = re.compile(TOKEN.format(re.escape(old)))
            assert len(pattern.findall(body)) == n, (key, old, len(pattern.findall(body)), n)
            body = pattern.sub(RENAME[old], body)
        for old in RENAME:
            assert old in COUNTS[key] or not re.search(TOKEN.format(re.escape(old)), body), (key, old)
        for old, new in EDITS[key]:
            assert body.count(old) == 1, (key, old[:80])
            body = body.replace(old, new)
        header = HEADER.format(new=Path(dst).stem, old=Path(src).stem, sha8=expected[:8], extra=EXTRA[key])
        out = step2 / dst
        with open(out, "xb") as handle:
            handle.write((pre + '"""' + header + doc[3:] + body).encode("utf-8"))
        print(dst, hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
