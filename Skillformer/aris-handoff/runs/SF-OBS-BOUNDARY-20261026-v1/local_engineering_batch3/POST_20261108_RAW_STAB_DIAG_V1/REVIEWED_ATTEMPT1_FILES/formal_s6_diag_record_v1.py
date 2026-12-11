# -*- coding: utf-8 -*-
"""File recorder for the trainer v6 diagnostics (observation only; never a training product).

Files under `root` (created exclusively):
- `steps.jsonl`: one row per completed update (buffered, flushed every `flush_rows` rows and on `flush()`).
- `diagnostics.jsonl`: step-0 V0, scheduled/anomaly diagnostics, validations, the failure record; flushed per row.
- `snapshot_rolling.pt`, `snapshot_failure.pt`: full replay state, written by atomic replace (one of each kind).

The recorder never raises because of its byte cap. A write that would exceed `byte_cap` is skipped and recorded
once in `TRUNCATED.json`, so diagnostics can never stop a training run. Non-finite floats are written as strings
("nan", "inf", "-inf").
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


def finite_json(value):
    if isinstance(value, float):
        return value if math.isfinite(value) else repr(value)
    if isinstance(value, (np.floating,)):
        return finite_json(float(value))
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, dict):
        return {str(k): finite_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [finite_json(v) for v in value]
    if isinstance(value, torch.Tensor):
        return finite_json(value.tolist())
    return value


def line(row):
    return (json.dumps(finite_json(row), sort_keys=True, allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


class DiagnosticRecorder:
    def __init__(self, root, byte_cap, flush_rows=50):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=False)
        self.cap, self.flush_rows = int(byte_cap), int(flush_rows)
        self.buffer, self.truncated = [], {}
        self.sizes = {STEPS: 0, DIAG: 0, "snapshot_rolling.pt": 0, "snapshot_failure.pt": 0}
        self.streams = {name: open(self.root / name, "xb") for name in (STEPS, DIAG)}

    def _used(self):
        return sum(self.sizes.values())

    def _skip(self, what, size):
        if what not in self.truncated:
            self.truncated[what] = {"first_skipped_bytes": size, "used_bytes": self._used(), "cap": self.cap}
            raw = json.dumps(self.truncated, sort_keys=True, indent=1).encode("utf-8")
            (self.root / TRUNCATED).write_bytes(raw)

    def _append(self, name, raw):
        if self._used() + len(raw) > self.cap:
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
            self._append(STEPS, b"".join(self.buffer))
            self.buffer = []
            self.streams[STEPS].flush()

    def diagnostic(self, row):
        self._append(DIAG, line(row))
        self.streams[DIAG].flush()

    def snapshot(self, kind, payload):
        name = "snapshot_%s.pt" % kind
        stream = io.BytesIO()
        torch.save(payload, stream)
        raw = stream.getvalue()
        if self._used() - self.sizes[name] + len(raw) > self.cap:
            self._skip(name, len(raw))
            return False
        pending = self.root / (name + ".pending")
        with open(pending, "wb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(pending, self.root / name)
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


def diagnostic_gates(step0_v0, validations, completed_updates, horizon, rescaled_count, zeroed_count,
                     all_finite, alarm_after=3840, alarm_factor=3.0):
    """The amendment's pre-registered per-run gates (section 3.4). The run passes only if both gates pass.

    Numerical gate: completed the horizon; all finite; zero zeroing; zero FP32-overflow fallback.
    Learning gate: median of the last five V0 points below step-0 V0; no alarm (after `alarm_after`, two
    consecutive V0 points both above `alarm_factor` x the best V0 so far before them).
    """
    numerical = (completed_updates == horizon and all_finite and rescaled_count == 0 and zeroed_count == 0)
    values = [row["V0_ADE"] for row in validations]
    last5 = sorted(values[-5:])
    median5 = last5[len(last5) // 2] if len(last5) == 5 else None
    alarm = None
    for i in range(1, len(validations)):
        a, b = validations[i - 1], validations[i]
        if a["update"] <= alarm_after:
            continue
        prior = min(row["V0_ADE"] for row in validations[:i - 1]) if i >= 2 else None
        if prior is not None and a["V0_ADE"] > alarm_factor * prior and b["V0_ADE"] > alarm_factor * prior:
            alarm = b["update"]
            break
    learning = median5 is not None and step0_v0 is not None and median5 < step0_v0 and alarm is None
    return {"numerical_gate": numerical, "learning_gate": learning, "pass": numerical and learning,
            "median_last5_V0": median5, "step0_V0": step0_v0, "alarm_update": alarm}
