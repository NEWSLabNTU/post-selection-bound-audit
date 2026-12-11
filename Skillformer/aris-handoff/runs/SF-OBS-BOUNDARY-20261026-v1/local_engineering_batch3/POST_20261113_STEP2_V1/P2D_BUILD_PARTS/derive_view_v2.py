# -*- coding: utf-8 -*-
"""Derive P2D/u_extension_view_v2.py from the frozen P2D/u_extension_view_v1.py (P2D_FROZEN_SHAS_20261115.txt) with
exact asserted replacements (P2D_CARRY_FORWARD_V1 item 1, code review ATTEMPT33 NB5). Changes:
- bind also requires the check record's amendment_excerpt_sha256 to equal the confirmed v6.2 constant, so every field
  of the check record is either re-derived and compared or pinned (it was the one field carried into the binding
  without comparison);
- the check and binding record schemas become v2, so records of the two tool versions cannot be confused.
usage: python -I -B derive_view_v2.py <P2D folder>
"""
import hashlib
import sys
from pathlib import Path

P2D = Path(sys.argv[1])
SRC = P2D / "u_extension_view_v1.py"
OUT = P2D / "u_extension_view_v2.py"
V1_SHA = "6f2c0b3c371b69d1c7d9496b92f56dc0034b445ecb4c33afb7b29c67161d7ae5"
raw = SRC.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V1_SHA, "u_extension_view_v1 differs from its frozen SHA"
src = raw.decode("utf-8")


def rep(old, new):
    global src
    assert src.count(old) == 1, (old, src.count(old))
    src = src.replace(old, new)


rep('''"""The computation view for amendment v6.2 and its binding''',
    '''"""u_extension_view_v2 (2026-11-15; P2D_CARRY_FORWARD_V1 item 1, code review CODEX_REVIEW_ATTEMPT33 NB5). Derived from
the frozen u_extension_view_v1 (6f2c0b3c...) by P2D_BUILD_PARTS/derive_view_v2.py. Changes: bind also compares the
check record's amendment_excerpt_sha256 with the confirmed v6.2 constant (every check field is now re-derived and
compared or pinned); the check and binding schemas are v2. Nothing else changes.

Predecessor text follows.

The computation view for amendment v6.2 and its binding''')
rep('CHECK_SCHEMA = "skillformer_u_extension_check_v1"', 'CHECK_SCHEMA = "skillformer_u_extension_check_v2"')
rep('BINDING_SCHEMA = "skillformer_u_extension_binding_v1"', 'BINDING_SCHEMA = "skillformer_u_extension_binding_v2"')
rep('''            and ext_sha == check["extension_record_sha256"], "the sources no longer reproduce the checked view")''',
    '''            and ext_sha == check["extension_record_sha256"], "the sources no longer reproduce the checked view")
    require(check["amendment_excerpt_sha256"] == sch.V62_EXCERPT_SHA256,
            "the check record names another amendment text than the confirmed v6.2 V2")  # v2 (ATTEMPT33 NB5)''')
assert not OUT.exists(), "u_extension_view_v2.py exists already"
OUT.write_bytes(src.encode("utf-8"))
print(OUT, hashlib.sha256(OUT.read_bytes()).hexdigest())
