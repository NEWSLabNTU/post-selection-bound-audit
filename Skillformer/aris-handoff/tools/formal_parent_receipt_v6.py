"""Parent receipt v6: expose the worker-callable ``run`` API missing in v5.

The v5 implementation and all of its pinned validation logic remain unchanged.
This adapter loads v5 by exact SHA and exports the same v4-backed ``run``
function that v5's command-line ``main`` already used internally.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RECEIPT_V5_SHA256 = "84c8724fb6707da19e60f6215954fd74aae4866cf76dd13e2c446cb59364b993"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned receipt-v6 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v5 = load_exact("_skillformer_receipt_v5_for_v6",
                 HERE / "formal_parent_receipt_v5.py", RECEIPT_V5_SHA256)


def run(spec_path, spec_sha, output):
    return _v5._v4.run(spec_path, spec_sha, output)


def main(argv=None):
    return _v5.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

