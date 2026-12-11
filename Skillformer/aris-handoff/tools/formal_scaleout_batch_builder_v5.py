"""Batch builder v5: deterministic lexicographic parent order.

v4 is byte-pinned and unchanged.  This adapter makes a private copy of the
batch specification, sorts only its parent list, then delegates every frozen
role, ledger, formula, request, control and plan check to v4.  The caller's
object is not mutated.  Building remains local-only and authorizes nothing.
"""
from __future__ import annotations

import copy
import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
BUILDER_V4_SHA256 = "9df515e5c0f756a4dc1e6afba6326cc9eb8ff54322e56ccd97400c1cac6f7282"


def _load_exact():
    path = HERE / "formal_scaleout_batch_builder_v4.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BUILDER_V4_SHA256:
        raise RuntimeError("pinned batch builder v4 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_batch_builder_v4_pinned_for_v5")
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v4 = _load_exact()
for _name in dir(_v4):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v4, _name))


def build(sources, batch, output_dir, work=_v4.driver.transport.WORK):
    ordered = copy.deepcopy(batch)
    parents = ordered.get("parents") if isinstance(ordered, dict) else None
    _v4.require(isinstance(parents, list) and parents,
                "parent list differs")
    _v4.require(len(parents) == len(set(parents)),
                "parent list contains a duplicate")
    ordered["parents"] = sorted(parents)
    return _v4.build(sources, ordered, output_dir, work)


new_role_ledger = _v4.new_role_ledger


def main(argv=None):
    # v4's main resolves its own global build; keep CLI fail-closed rather than
    # silently bypassing v5 ordering.  Production callers use prepare v4.
    argv = sys.argv[1:] if argv is None else argv
    try:
        _v4.require(len(argv) == 3,
                    "usage: formal_scaleout_batch_builder_v5.py SOURCES BATCH OUTPUT")
        sources = _v4.json.loads(Path(argv[0]).read_bytes())
        batch = _v4.json.loads(Path(argv[1]).read_bytes())
        value = build(sources, batch, argv[2])
    except (_v4.Refused, OSError, ValueError, KeyError, TypeError,
            _v4.json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(_v4.json.dumps(value, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
