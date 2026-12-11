# -*- coding: utf-8 -*-
"""File recorder for the trainer v6 diagnostics (observation only; never a training product). Revision 2.

Files under `root` (created exclusively):
- `steps.jsonl`: one row per completed update (buffered, flushed every `flush_rows` rows and on `flush()`).
- `diagnostics.jsonl`: step-0 V0, scheduled/anomaly diagnostics, validations, the failure record; flushed per row.
- `snapshot_rolling.pt`, `snapshot_failure.pt`: full replay state, written by atomic replace (one of each kind).
- `TRUNCATED.json`: written only if a write was skipped for the byte cap.

Byte cap. `byte_cap` bounds the peak disk use of everything the recorder creates. `TRUNCATED_RESERVE` bytes are
set aside for the truncation marker. Data files may use `byte_cap - TRUNCATED_RESERVE`, counted at peak: while a
snapshot is replaced, the old file and the new `.pending` file exist together, so the new snapshot is admitted only
if `used + new <= data cap`. A write that does not fit is skipped and recorded in `TRUNCATED.json`. That marker
never exceeds the reserve, and a skip never raises. A real I/O error is different: it propagates, and any
`.pending` file is removed first.

JSON rows are always serializable. Non-finite floats become "nan" / "inf" / "-inf"; NumPy arrays, scalars,
tensors and tuples become lists or numbers; anything else becomes its type name plus `repr`, cut to 200 characters.
"""
from __future__ import annotations

import io
import json
import math
import os
from pathlib import Path

import numpy as np
import torch

STEPS, DIAG, TRUNCATED = "steps.jsonl", "diagnostics.jsonl", "TRUNCATED.json"
SNAPSHOTS = ("snapshot_rolling.pt", "snapshot_failure.pt")
TRUNCATED_RESERVE = 4096


def finite_json(value):
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else repr(value)
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        return finite_json(float(value))
    if isinstance(value, (np.ndarray, torch.Tensor)):
        return finite_json(value.tolist())
    if isinstance(value, dict):
        return {str(k): finite_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [finite_json(v) for v in value]
    return "<%s> %s" % (type(value).__name__, repr(value)[:200])


def line(row):
    return (json.dumps(finite_json(row), sort_keys=True, allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


class DiagnosticRecorder:
    def __init__(self, root, byte_cap, flush_rows=50):
        self.root = Path(root)
        self.cap, self.flush_rows = int(byte_cap), int(flush_rows)
        if self.cap <= TRUNCATED_RESERVE:
            raise ValueError("byte cap must exceed the truncation-marker reserve")
        self.data_cap = self.cap - TRUNCATED_RESERVE
        self.root.mkdir(parents=True, exist_ok=False)
        self.buffer, self.truncated = [], {}
        self.sizes = {STEPS: 0, DIAG: 0, **{name: 0 for name in SNAPSHOTS}}
        self.streams = {name: open(self.root / name, "xb") for name in (STEPS, DIAG)}

    def used(self):
        return sum(self.sizes.values())

    def _skip(self, what, size):
        entry = self.truncated.setdefault(what, {"skipped_writes": 0, "first_skipped_bytes": size})
        entry["skipped_writes"] += 1
        raw = json.dumps({"cap": self.cap, "data_cap": self.data_cap, "skipped": self.truncated},
                         sort_keys=True).encode("utf-8")
        if len(raw) > TRUNCATED_RESERVE:  # at most a handful of names; keep the marker inside its reserve
            raw = json.dumps({"cap": self.cap, "skipped": sorted(self.truncated)}).encode("utf-8")[:TRUNCATED_RESERVE]
        (self.root / TRUNCATED).write_bytes(raw)

    def _append(self, name, raw):
        if self.used() + len(raw) > self.data_cap:
            self._skip(name, len(raw))
            return False
        self.streams[name].write(raw)
        self.sizes[name] += len(raw)
        return True

    def step(self, row):
        self.buffer.append(line(row))
        if len(self.buffer) >= self.flush_rows:
            self._drain()

    def _drain(self):
        if self.buffer:
            raw = b"".join(self.buffer)
            self.buffer = []
            self._append(STEPS, raw)
            self.streams[STEPS].flush()

    def diagnostic(self, row):
        self._append(DIAG, line(row))
        self.streams[DIAG].flush()

    def snapshot(self, kind, payload):
        name = "snapshot_%s.pt" % kind
        if name not in self.sizes:
            raise ValueError("unknown snapshot kind")
        stream = io.BytesIO()
        torch.save(payload, stream)
        raw = stream.getvalue()
        if self.used() + len(raw) > self.data_cap:  # peak: old file and .pending coexist until the replace
            self._skip(name, len(raw))
            return False
        pending = self.root / (name + ".pending")
        try:
            with open(pending, "wb") as handle:
                handle.write(raw)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(pending, self.root / name)
        except BaseException:
            if pending.exists():
                pending.unlink()
            raise
        self.sizes[name] = len(raw)
        return True

    def flush(self):
        self._drain()
        for stream in self.streams.values():
            stream.flush()
            os.fsync(stream.fileno())

    def close(self):
        self.flush()
        for stream in self.streams.values():
            stream.close()


def _finite_number(value):
    return type(value) is float and math.isfinite(value)


def diagnostic_gates(step0_v0, validations, completed_updates, horizon, rescaled_count, zeroed_count,
                     all_finite, alarm_after=3840, alarm_factor=3.0):
    """The amendment's pre-registered per-run gates (section 3.4); the run passes only if both gates pass.

    The inputs are validated first; any invalid input fails both gates:
    - horizon is a positive multiple of 20;
    - exactly the 20 scheduled points horizon/20, 2*horizon/20, ..., horizon, in order, with no gaps or duplicates;
    - every V0 value is a finite float;
    - step-0 V0 is a finite float.

    Otherwise:
    - Numerical gate: completed the horizon; all finite; zero zeroing; zero FP32-overflow fallback.
    - Learning gate: the median of the last five scheduled V0 points is strictly below step-0 V0, and there is no
      alarm.
    - Alarm: two consecutive scheduled points, both strictly after `alarm_after`, both strictly above
      `alarm_factor` x the best V0 among the points before the first of them.
    """
    reasons = []
    horizon_ok = type(horizon) is int and horizon > 0 and horizon % 20 == 0
    if not horizon_ok:
        reasons.append("horizon must be a positive multiple of 20")
    expected = [horizon // 20 * k for k in range(1, 21)] if horizon_ok else None
    try:
        updates = [row["update"] for row in validations]
        values = [row["V0_ADE"] for row in validations]
    except (TypeError, KeyError):
        updates, values = None, None
        reasons.append("malformed validation rows")
    grid_ok = (horizon_ok and updates is not None and updates == expected
               and all(_finite_number(v) for v in values))
    if horizon_ok and updates is not None and not grid_ok:
        reasons.append("V0 curve is not the complete, ordered, finite 20-point grid")
    step0_ok = _finite_number(step0_v0)
    if not step0_ok:
        reasons.append("step-0 V0 missing or not finite")
    inputs_ok = horizon_ok and grid_ok and step0_ok  # any invalid input fails both gates (review 2, B5)
    median5, alarm = None, None
    if inputs_ok:
        median5 = sorted(values[-5:])[2]
        for i in range(2, len(values)):
            if updates[i - 1] <= alarm_after:
                continue
            prior = min(values[:i - 1])
            if values[i - 1] > alarm_factor * prior and values[i] > alarm_factor * prior:
                alarm = updates[i]
                break
    numerical = (inputs_ok and completed_updates == horizon and all_finite is True
                 and rescaled_count == 0 and zeroed_count == 0)
    learning = inputs_ok and median5 < step0_v0 and alarm is None
    return {"numerical_gate": numerical, "learning_gate": learning, "pass": numerical and learning,
            "median_last5_V0": median5, "step0_V0": step0_v0, "alarm_update": alarm, "reasons": reasons}
