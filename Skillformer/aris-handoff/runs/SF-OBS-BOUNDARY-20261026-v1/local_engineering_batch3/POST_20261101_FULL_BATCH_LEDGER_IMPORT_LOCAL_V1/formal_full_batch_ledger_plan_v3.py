"""Isolated-start launcher for the reviewed full-batch plan v2 rules.

v2 remains unchanged.  v3 explicitly loads its fixed sibling directory so
``python -I -B`` retains the complete v2 deferred-first-D0 and ledger checks.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
v2 = importlib.import_module("formal_full_batch_ledger_plan_v2")
for _name in dir(v2):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(v2, _name))

validate_full_plan = v2.validate_full_plan
run = v2.run
INVARIANTS = v2.v1.INVARIANTS


def main(argv=None):
    return v2.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
