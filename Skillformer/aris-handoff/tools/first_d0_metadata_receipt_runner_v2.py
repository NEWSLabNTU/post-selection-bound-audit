"""Waiting-gate metadata-only receipt runner for the historical first D0.

v1 remains byte-pinned.  Before the first remote write, this version reuses
the reviewed four-threshold wait-and-resample gate for at most 1,800 seconds.
The receipt command still has its existing 600-second bound, so the outer
remote and local bounds are increased only enough to cover both bounded
phases plus fixed cleanup/transport margins.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_FIX_V2")
REQUEST = PACKAGE / "FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V3.md"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "FIRST_D0_METADATA_RECEIPT_ATTEMPT1"
RUNNER_V1_SHA256 = "aa83c7db5f2ecfe379b1066bb4cbf64dcda5ff161503a8b0469786330de95ddb"
CONTROL_GATE_V2_SHA256 = "16cb9a0b03a0cc9249dff9fefbf9fd59f34882560bf3a14cb9816d6495416211"
GATE_WAIT_SECONDS = 1800
RECEIPT_TOOL_TIMEOUT_SECONDS = 600
REMOTE_OUTER_TIMEOUT_SECONDS = 2520
LOCAL_TIMEOUT_SECONDS = 2580


def _load_exact(name, filename, expected):
    path = HERE / filename
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned first-D0 metadata dependency differs: " + filename)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


_v1 = _load_exact("_skillformer_first_d0_metadata_v1_pinned_for_v2",
                  "first_d0_metadata_receipt_runner_v1.py", RUNNER_V1_SHA256)
control_gate = _load_exact("_skillformer_first_d0_metadata_wait_gate_v2",
                           "formal_control_upload_gate_v2.py",
                           CONTROL_GATE_V2_SHA256)
Refused = _v1.Refused
require = _v1.require

_v1.LOCAL_TIMEOUT_SECONDS = LOCAL_TIMEOUT_SECONDS
_v1.REQUEST = REQUEST
_v1.RECORD_ROOT = RECORD_ROOT
_v1.RECORD = RECORD
_v1.REMOTE_RUNNER = _v1.REMOTE_RUNNER.replace(
    "/usr/bin/timeout -k 5 660", 
    "/usr/bin/timeout -k 5 %d" % REMOTE_OUTER_TIMEOUT_SECONDS)
_ORIGINAL_BUILD_REMOTE_SCRIPT = _v1.build_remote_script


def build_remote_script():
    raw = _ORIGINAL_BUILD_REMOTE_SCRIPT()
    start = raw.find(b'load1="$(/usr/bin/awk')
    marker = (b"printf 'PREFLIGHT load1=%s mem_kib=%s io_some_avg60=%s "
              b"io_full_avg60=%s\\n' \"$load1\" \"$mem\" \"$some\" \"$full\"\n")
    end_at = raw.find(marker, start)
    require(start >= 0 and end_at >= start,
            "pinned v1 single-sample gate block was not found")
    end = end_at + len(marker)
    replacement = (
        control_gate.PRESSURE_WAIT.encode("utf-8")
        + b"\nread_pressure || fail pressure_gate_timeout\n"
        + b'[[ ! -e "$WORK" && ! -L "$WORK" ]] || fail target_exists\n'
        + b'/usr/bin/mkdir -m 700 -- "$WORK"\n'
        + (b"printf 'PREFLIGHT load1=%s mem_kib=%s io_some_avg60=%s "
           b"io_full_avg60=%s\\n' \"$load1\" \"$mem_kib\" "
           b"\"$io_some\" \"$io_full\"\n")
    )
    result = raw[:start] + replacement + raw[end:]
    require(b"PREFLIGHT_TIMEOUT" in result
            and b"PREFLIGHT_PASS" in result
            and b"/usr/bin/mkdir -m 700 -- \"$WORK\"" in result
            and result.index(b"PREFLIGHT_PASS")
                < result.index(b"/usr/bin/mkdir -m 700 -- \"$WORK\""),
            "wait gate is not before the first remote write")
    require(len(result) <= _v1.MAX_REMOTE_SCRIPT_BYTES,
            "waiting metadata script exceeds transport ceiling")
    return result


_v1.build_remote_script = build_remote_script
_v1.__file__ = __file__


def __getattr__(name):
    return getattr(_v1, name)


def run():
    return _v1.run()


def main():
    return _v1.main()


if __name__ == "__main__":
    raise SystemExit(main())
