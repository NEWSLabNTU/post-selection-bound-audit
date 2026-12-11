"""Static checker v3: v2 checks with reviewed batch-sources v5 identity.

All cutoff, expiry, control-policy, role-aware rchar, and deferred-parent rules
remain those of exact static checker v2.  Only the fixed batch-sources identity
advances from v4 to v5 so worker requests may pin receipt v6 in the accepted
``scaleout_rchar_v5_v2`` directory.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
STATIC_V2_SHA256 = "b213d684d7df04171a46dec17e19d4ce487fbe446a45e70c6a869f1f2e57320d"
BATCH_SOURCES_V5_SHA256 = "716fcbc719fb59d980e0eb08b0f6caaaa17b45fd7aec17f1c31b35825f30b6ca"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned static-v3 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v2 = load_exact("_skillformer_static_v2_for_v3",
                 HERE / "validate_scaleout_batch_static_v2.py",
                 STATIC_V2_SHA256)
_v2._v1.BATCH_SOURCES_V3_SHA256 = BATCH_SOURCES_V5_SHA256


def validate(spec_path, expected_spec_sha256, output_path):
    output = Path(output_path)
    _v2._v1.require(output.is_absolute() and output.suffix == ".json"
                    and output.parent.is_dir() and not os.path.lexists(output),
                    "output must be a new absolute JSON file")
    pending = output.with_name(output.stem + ".static-v3.pending.json")
    _v2._v1.require(not os.path.lexists(pending),
                    "static-v3 pending output already exists")
    result = _v2.validate(spec_path, expected_spec_sha256, str(pending))
    result["schema"] = "skillformer_scaleout_batch_static_validation_v3"
    pending.write_bytes(_v2._v1.canonical(result))
    os.replace(str(pending), str(output))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        _v2._v1.require(len(argv) == 3,
                        "usage: validate_scaleout_batch_static_v3.py SPEC SPEC_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "batch_id": result["batch_id"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
