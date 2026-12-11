"""Derive e_attempt_schema_v2.py and eng_gates_v3.py from the frozen e_attempt_schema_v1.py and eng_gates_v2.py by
asserted import swaps and a header (PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7: roster/schema/gates import roster v2;
their rules are unchanged). The record schema names (skillformer_e_attempt_evidence_v1 / _history_v1) are unchanged:
the record format does not change; the identity's plan_schema (skillformer_e_plan_v3) and roster v2 bind it to E v3.
usage: python -I -B derive_schema_v2_gates_v3.py <frozen folder> <out folder>
"""
import hashlib
import sys
from pathlib import Path

SRC = {"e_attempt_schema_v1.py": "e4515a419048df6065f6743ec714325a2b8ed953f42f8939612d80a295f42e01",
       "eng_gates_v2.py": "ec5d9944a9d061d098704bdf9c4a07e7b947ec8f61fd0a639857353da14f7e55"}
src, out = Path(sys.argv[1]), Path(sys.argv[2])


def load(name):
    raw = (src / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC[name], "not the frozen " + name
    text = raw.decode("utf-8")
    assert "\r\n" not in text
    return text


def swap(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:100])
    return text.replace(old, new)


HEAD = '''# -*- coding: utf-8 -*-
"""%s (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen %s (%s...) by P2B_BUILD_PARTS/derive_schema_v2_gates_v3.py: the only change is %s.
Rules, record shapes and every other byte are unchanged. The frozen predecessor stays in use by the 2a chain.

Predecessor text follows.

'''

s = load("e_attempt_schema_v1.py")
s = swap(s, '# -*- coding: utf-8 -*-\n"""', HEAD % ("e_attempt_schema_v2", "e_attempt_schema_v1", SRC["e_attempt_schema_v1.py"][:8],
                                                 "the import of e_roster_v2 (plan schema skillformer_e_plan_v3, segment Q1c)"))
s = swap(s, "import e_roster_v1 as roster\n", "import e_roster_v2 as roster\n")
(out / "e_attempt_schema_v2.py").write_bytes(s.encode("utf-8"))

g = load("eng_gates_v2.py")
g = swap(g, '# -*- coding: utf-8 -*-\n"""', HEAD % ("eng_gates_v3", "eng_gates_v2", SRC["eng_gates_v2.py"][:8],
                                                 "the imports of e_attempt_schema_v2 and e_roster_v2. Q1c is a segment outside the first Q segment, so rule 7 applies to it through outside_q_first_segment unchanged"))
g = swap(g, "import e_attempt_schema_v1 as sch\nimport e_roster_v1 as roster\n",
         "import e_attempt_schema_v2 as sch\nimport e_roster_v2 as roster\n")
(out / "eng_gates_v3.py").write_bytes(g.encode("utf-8"))
for name in ("e_attempt_schema_v2.py", "eng_gates_v3.py"):
    print(name, hashlib.sha256((out / name).read_bytes()).hexdigest())
