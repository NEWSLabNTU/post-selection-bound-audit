"""Retry preparer v2: v1 bundle logic with driver v16 and policy pin output."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREPARER_RETRY_V1_SHA256 = "9ea6f55e74158d69a5b1ccf46143b75ff21057e7f4d90f0bcb1424f11e70ffb2"
DRIVER_V16_SHA256 = "4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned retry-preparer-v2 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v1 = load_exact("_skillformer_retry_preparer_v1_for_v2",
                 HERE / "prepare_v0_retry_batch_v1.py", PREPARER_RETRY_V1_SHA256)
driver = load_exact("_skillformer_driver_v16_for_retry_preparer_v2",
                    HERE / "formal_scaleout_driver_v16.py", DRIVER_V16_SHA256)
_v1.driver = driver
_v1.DRIVER_V15_SHA256 = DRIVER_V16_SHA256


def prepare_retry(sources, spec, authorization, root=None, work=None):
    kwargs = {}
    if root is not None:
        kwargs["root"] = root
    if work is not None:
        kwargs["work"] = work
    result = _v1.prepare_retry(sources, spec, authorization, **kwargs)
    expected = result["retry_approval"]["sha256"]
    result["driver_sha256"] = DRIVER_V16_SHA256
    result["approved_retry_approval_sha256"] = expected
    return result


canonical = _v1.canonical
sha256_file = _v1.sha256_file
ledger_v2 = _v1.ledger_v2
Refused = _v1.Refused
require = _v1.require


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: prepare_v0_retry_batch_v2.py SOURCES SPEC RETRY_AUTHORIZATION")
        sources = json.loads(Path(argv[0]).read_bytes())
        spec = json.loads(Path(argv[1]).read_bytes())
        authorization = json.loads(Path(argv[2]).read_bytes())
        print(json.dumps(prepare_retry(sources, spec, authorization), indent=1, sort_keys=True))
        return 0
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
