# -*- coding: utf-8 -*-
"""Derive the package-2j regression suites (test only; PACKAGE2J_V64_CAP_DESIGN_V3.md section 4 item 3) from the frozen
package-2i tests (P2I_FROZEN_SHAS_20261117.txt) by asserted replacements:
- P2J/p2j_fixture_v1.py from P2I/p2i_fixture_v1.py: chain s2ej names (common v26j, CHAIN_S2EJ, prepare_step2_v2d);
  world_config defaults to the v2d config: seconds 64,800 and the `v64` key pinned to FIXTURES_P2J's byte copy of the
  confirmed amendment v6.4 V2 text (design V2 NB2); test_bundle writes CHAIN_S2EJ's supervisor v17i (a byte copy of
  s2ei's) into the TEST bundle;
- P2J/test_p2j_remote_v1.py (suite p2jrem) from P2I/test_p2i_remote_v1.py: chain s2ej names; the frozen v18 regression
  and its CHAIN_S2EF path stay; supervisor v17i and remote v18i keep their names (byte copies in CHAIN_S2EJ);
- P2J/test_p2j_gate_v1.py (suite p2jgate) from P2I/test_p2i_gate_v1.py: chain s2ej names, so T4c runs with
  finish_proven_withdraw_v1j; the legacy recovery tool path stays at P2F;
- P2J/test_p2j_receipt_v1.py (suite p2jreceipt) from P2I/test_p2i_receipt_v1.py: the v17i under test is CHAIN_S2EJ's
  byte copy, imported with common v26j's path; the v17 comparison stays the s2ef file.
The probe suite p2jprobe (v16j equals v16i) is written directly (P2J/test_p2j_probe_v1.py), not derived.
Docstrings keep the predecessor text under a new header.
usage: python -I -B derive_tests_p2j.py <STEP2 folder>
"""
import hashlib
import re
import sys
from pathlib import Path

SRC = {
    "fixture": ("P2I/p2i_fixture_v1.py", "411bf1db2d1b97e78e6ac349b801861f31ca8c1fb95bc8da7144f0bca6f42820",
                "P2J/p2j_fixture_v1.py"),
    "remote": ("P2I/test_p2i_remote_v1.py", "bf78cfb8c7787d1c6d95356a5b0253362043e8286a104aee306df77fe4a4167f",
               "P2J/test_p2j_remote_v1.py"),
    "gate": ("P2I/test_p2i_gate_v1.py", "358eef00be03cf90d27ad0e94f60d172d25c4cdc447a36e444d77a12d265099f",
             "P2J/test_p2j_gate_v1.py"),
    "receipt": ("P2I/test_p2i_receipt_v1.py", "438eede2903e2343759ea2c664f7bfa7847d45f14b446245cc4733ea3cc10d6b",
                "P2J/test_p2j_receipt_v1.py"),
}
RENAME = {"a4_action_common_v26i": "a4_action_common_v26j", "a4_action_gate_v26i": "a4_action_gate_v26j",
          "a4_action_runner_v26i": "a4_action_runner_v26j", "bindings_s2_v2i": "bindings_s2_v2j",
          "finish_proven_withdraw_v1i": "finish_proven_withdraw_v1j", "CHAIN_S2EI": "CHAIN_S2EJ",
          "prepare_step2_v2c": "prepare_step2_v2d", "p2i_fixture_v1": "p2j_fixture_v1"}
COUNTS = {
    "fixture": {"a4_action_common_v26i": 1, "CHAIN_S2EI": 1, "prepare_step2_v2c": 1},
    "remote": {"a4_action_common_v26i": 1, "a4_action_runner_v26i": 1, "bindings_s2_v2i": 1, "CHAIN_S2EI": 1,
               "prepare_step2_v2c": 1, "p2i_fixture_v1": 1},
    "gate": {"a4_action_common_v26i": 2, "a4_action_gate_v26i": 1, "a4_action_runner_v26i": 1, "bindings_s2_v2i": 1,
             "finish_proven_withdraw_v1i": 1, "CHAIN_S2EI": 1, "p2i_fixture_v1": 1},
    "receipt": {"a4_action_common_v26i": 1, "CHAIN_S2EI": 2},
}
EDITS = {
    "fixture": [
        ('FIX_F = STEP2 / "FIXTURES_P2F"\n',
         'FIX_F = STEP2 / "FIXTURES_P2F"\n'
         'V64_FILE = STEP2 / "FIXTURES_P2J" / "AMENDMENT_V64_E_RUNCAP_DRAFT_V2.md"  # p2j: amendment v6.4 V2 (byte copy)\n'),
        ('def world_config(world, c, b, segment, rows, *, seconds=36000, v63="default", max_parallel=1, joint=None,\n',
         'def world_config(world, c, b, segment, rows, *, seconds=64800, v64="default", max_parallel=1, joint=None,\n'),
        ('            "v63": fx.pin(fx.V63_FILE) if v63 == "default" else v63}\n',
         '            "v64": fx.pin(V64_FILE) if v64 == "default" else v64}  # p2j: the prepare v2d config\n'),
    ],
    "remote": [],
    "gate": [],
    "receipt": [],
}
HEADER = ("{new} (package 2j test, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 4 item 3). Derived from the frozen "
          "{old} ({sha8}...) by P2J_BUILD_PARTS/derive_tests_p2j.py: chain s2ej names in the code body{extra}.\n"
          "Predecessor text follows.\n\n")
EXTRA = {"fixture": "; world_config defaults to the prepare v2d config (64,800 s, `v64` pinned to the confirmed v6.4 V2 text)",
         "remote": "; supervisor v17i and remote v18i keep their names (byte copies in CHAIN_S2EJ); the frozen v18 regression is unchanged",
         "gate": "; T4c runs with finish_proven_withdraw_v1j; the legacy recovery tool stays at P2F",
         "receipt": "; the v17i under test is CHAIN_S2EJ's byte copy (the v17 comparison stays the s2ef file)"}
TOKEN = r"\b{}(?![0-9A-Za-z])"
LEGACY = ("v63", "V63_FILE", "36000")


def main(step2):
    step2 = Path(step2).resolve()
    outs = {key: step2 / dst for key, (_, _, dst) in SRC.items()}
    assert not any(p.exists() for p in outs.values()), "an output exists already"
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
        for old in LEGACY:
            assert not re.search(TOKEN.format(re.escape(old)), body), (key, old)
        header = HEADER.format(new=Path(dst).stem, old=Path(src).stem, sha8=expected[:8], extra=EXTRA[key])
        with open(outs[key], "xb") as handle:
            handle.write((pre + '"""' + header + doc[3:] + body).encode("utf-8"))
        print(dst, hashlib.sha256(outs[key].read_bytes()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
