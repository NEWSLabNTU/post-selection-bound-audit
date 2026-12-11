"""Assertions for the final entry's executable dispatcher; not a test runner.

The C version-bound runtime/fixtures are pending. These assertions consume real
in-memory call counts plus an exclusive receipt, rather than a declared flag.
"""
from __future__ import annotations

import json
import hashlib
from pathlib import Path


def assert_positive(dispatcher, *, batch_id, plan_sha256):
    assert dispatcher.calls == 1, dispatcher.calls
    receipt = json.loads(dispatcher.receipt.read_text(encoding="utf-8"))
    assert receipt["implementation"] == "hard_stop_dispatcher.HardStopDispatcher.dispatch"
    assert receipt["call_number"] == dispatcher.calls
    assert receipt["caller_function"] == "advance_once"
    entry = Path(__file__).resolve().parents[1] / "code" / "run_continuation.py"
    assert Path(receipt["caller_file"]).resolve() == entry
    assert receipt["caller_sha256"] == hashlib.sha256(entry.read_bytes()).hexdigest()
    assert receipt["batch_id"] == batch_id
    assert receipt["plan_sha256"] == plan_sha256
    assert receipt["production_submit"] is False
    assert receipt["isolated_reservation_token"]


def assert_negative(dispatcher):
    assert dispatcher.calls == 0, dispatcher.calls
    assert not dispatcher.receipt.exists(), "a negative case reached the dispatcher"
