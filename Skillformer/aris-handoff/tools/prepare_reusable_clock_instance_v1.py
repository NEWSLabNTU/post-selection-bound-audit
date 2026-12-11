"""Create one new local reusable-clock instance; never edits policy or connects."""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS"
GATE = HERE / "update_scaleout_clock_gate_v3.py"
GATE_SHA256 = "c90b17ddc2edffbe2ef50d6c602232b332834205e57cc4d34d8113f3d82bf0d9"
RUNNER = HERE / "scaleout_clock_runner_v4.py"
RUNNER_SHA256 = "3562bc24bd22376768712b6e68050a4e6264f85d921faf4ecc384fc10b958e01"
CLOCK_TOOL = HERE / "server_clock_measure_v2.py"
CLOCK_TOOL_SHA256 = "c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286"
DRIVER = HERE / "formal_scaleout_driver_v13.py"
DRIVER_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
REQUEST = PACKAGE / "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V1.md"
REQUEST_SHA256 = "20d95523a7e8df9265209be9242d0cf127317878c42188fd8dcbd6c18e75f34c"
ENTRY_NAME = re.compile(r"scaleout_clock_remeasure_[a-z0-9][a-z0-9_]{0,63}")


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def prepare(entry_name):
    require(ENTRY_NAME.fullmatch(entry_name or "") is not None,
            "reusable clock entry name differs")
    for path, wanted in ((GATE, GATE_SHA256), (RUNNER, RUNNER_SHA256),
                         (CLOCK_TOOL, CLOCK_TOOL_SHA256), (DRIVER, DRIVER_SHA256),
                         (REQUEST, REQUEST_SHA256)):
        require(path.is_file() and not path.is_symlink()
                and sha256_file(path) == wanted,
                "reusable clock dependency SHA-256 differs: " + path.name)
    require(RECORDS_BASE.is_dir() and not RECORDS_BASE.is_symlink(),
            "reusable clock records base is absent/non-plain")
    root = RECORDS_BASE / entry_name
    require(not os.path.lexists(root), "reusable clock instance already exists")
    root.mkdir(mode=0o700)
    init = root / "CLOCK_POLICY_INIT_V1.json"
    init.write_bytes(canonical({
        "schema": "skillformer_reusable_clock_measurement_init_v1",
        "entry_name": entry_name, "record_root": str(root.resolve()),
        "approved_gate_sha256": GATE_SHA256,
        "approved_runner_sha256": RUNNER_SHA256,
        "approved_clock_tool_sha256": CLOCK_TOOL_SHA256,
        "approved_driver_formula_source_sha256": DRIVER_SHA256,
        "approved_request_document_sha256": REQUEST_SHA256,
    }))
    return {"entry_name": entry_name, "record_root": str(root.resolve()),
            "init_json": str(init.resolve()), "init_sha256": sha256_file(init),
            "policy_modified": False, "server_connected": False}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1,
                "usage: prepare_reusable_clock_instance_v1.py ENTRY")
        result = prepare(argv[0])
    except (Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
