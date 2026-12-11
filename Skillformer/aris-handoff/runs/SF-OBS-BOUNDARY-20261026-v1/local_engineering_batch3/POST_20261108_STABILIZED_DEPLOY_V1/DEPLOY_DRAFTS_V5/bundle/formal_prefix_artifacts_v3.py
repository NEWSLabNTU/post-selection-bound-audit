"""Option A: per-validation persistence of the V0 curve and best-so-far checkpoint, plus the
registered candidate-U rule and a separate failure/progress record.

Commit protocol (review fix): each new best checkpoint is written under an update-specific
name (`prefix_best_checkpoint_u<update>.pt`) and never overwrites the checkpoint named by the
committed curve. Only after that file is durable is `prefix_curve.json` atomically replaced.
Older checkpoints are deleted only after the new curve is committed, so the last committed
prefix stays readable whatever step a failure interrupts. Every write uses a temporary file,
fsync and os.replace (plus a directory fsync on Linux).

A failed run keeps its last committed prefix as CALIBRATION_PREFIX_ONLY: never promoted to a
training product, never used for formal selection or B scoring. `cap_bytes` bounds one
serialized checkpoint only. During a replacement two checkpoints exist; if a record() is
interrupted after the new checkpoint is durable, that orphan stays on disk until the next
successful commit removes it (or for good if the run ends there), so storage accounting must
allow for two checkpoints plus the curve and failure record. A failed write removes its own
`.pending` file. A Python failure callback cannot run after SIGKILL; the supervisor/readback
path must preserve the last committed prefix and report the last known update separately.

v2 (deployment review 1): the whole prefix directory is bounded by `storage_cap(cap_bytes)` =
two checkpoints + CURVE_ALLOWANCE + FAILURE_RECORD_CAP. Every write first checks the directory's
current usage (including any leftover pending file) plus the new bytes, so the peak during a
replacement is bounded, not only the final size. The failure record has its own cap and writes
nonfinite floats as the strings "NaN", "+inf" and "-inf" so that it can always be serialized.

v3 (deployment re-review): `PrefixWriter.attach` reopens an existing prefix directory so that the
parent can write a failure record (same caps and storage check) when acceptance fails after the
worker finished.
"""
from __future__ import annotations

import hashlib
import io
import json
import math
import os
from pathlib import Path

import torch

from formal_data_boundary_v3 import require

CURVE = "prefix_curve.json"
FAILURE = "failure_record.json"
SCHEMA = "skillformer_calibration_prefix_v1"
STATUS = "CALIBRATION_PREFIX_ONLY"
CANDIDATE_KS = (4, 8, 12, 16, 20)
CURVE_ALLOWANCE = 1 << 20
FAILURE_RECORD_CAP = 16 << 20


def storage_cap(cap_bytes):
    """Two checkpoints (committed plus its replacement or an orphan), the curve and the failure record."""
    return 2 * cap_bytes + CURVE_ALLOWANCE + FAILURE_RECORD_CAP


def _finite_json(value):
    if isinstance(value, float) and not math.isfinite(value):
        return "NaN" if math.isnan(value) else ("+inf" if value > 0 else "-inf")
    if isinstance(value, dict):
        return {key: _finite_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_finite_json(item) for item in value]
    return value


def checkpoint_name(update):
    return "prefix_best_checkpoint_u%d.pt" % update


def _durable_dir(path):
    if os.name != "nt":  # make renames and unlinks durable on the Linux server
        directory = os.open(path, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)


def _atomic_write(path, raw):
    pending = path.with_name("." + path.name + ".pending")
    try:
        with pending.open("wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(pending, path)
    except BaseException:
        try:  # an ordinary write failure leaves no pending file behind
            pending.unlink()
        except FileNotFoundError:
            pass
        raise
    _durable_dir(path.parent)


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")


class PrefixWriter:
    """`identity` must include `updates` (scheduler horizon) and `interval` (validation cadence)."""

    def __init__(self, root, identity, cap_bytes):
        require(type(identity.get("updates")) is int and type(identity.get("interval")) is int
                and identity["interval"] > 0 and identity["updates"] % identity["interval"] == 0,
                "prefix identity must state the scheduler horizon and validation cadence")
        self.root = Path(root)
        self.identity = dict(identity)
        self.cap = int(cap_bytes)
        self.storage_cap = storage_cap(self.cap)
        self.root.mkdir(parents=True, exist_ok=False)
        self.checkpoint = None  # committed checkpoint metadata

    @classmethod
    def attach(cls, root, identity, cap_bytes):
        """Writer for an existing prefix directory; used only for a parent-side failure record."""
        writer = cls.__new__(cls)
        writer.root, writer.identity, writer.cap = Path(root), dict(identity), int(cap_bytes)
        writer.storage_cap = storage_cap(writer.cap)
        writer.checkpoint = None
        require(writer.root.is_dir() and not writer.root.is_symlink(), "prefix directory absent")
        return writer

    def _usage(self):
        return sum(path.stat().st_size for path in self.root.iterdir() if path.is_file())

    def _write(self, name, raw, limit, label):
        require(len(raw) <= limit, label + " exceeds its cap")
        require(self._usage() + len(raw) <= self.storage_cap, "prefix storage budget exceeded")
        _atomic_write(self.root / name, raw)

    def record(self, summary, state):
        validations = summary["validations"]
        interval = self.identity["interval"]
        require(validations and all(math.isfinite(item["V0_ADE"]) for item in validations)
                and [item["update"] for item in validations]
                == list(range(interval, interval * len(validations) + 1, interval)),
                "prefix V0 curve must be finite and follow the scheduled cadence without gaps")
        checkpoint = self.checkpoint
        if state is not None:
            buffer = io.BytesIO()
            torch.save(state, buffer)
            raw = buffer.getvalue()
            name = checkpoint_name(summary["best_update"])
            self._write(name, raw, self.cap, "prefix checkpoint")
            checkpoint = {"name": name, "sha256": hashlib.sha256(raw).hexdigest(),
                          "bytes": len(raw), "best_update": summary["best_update"]}
        require(checkpoint is not None and checkpoint["best_update"] == summary["best_update"],
                "prefix curve and checkpoint disagree")
        curve = {"schema": SCHEMA, "status": STATUS, "identity": self.identity,
                 "validations": validations, "best_update": summary["best_update"],
                 "best_V0_ADE": summary["best_V0_ADE"], "rescaled_count": summary["rescaled_count"],
                 "ordinary_clip_count": summary.get("ordinary_clip_count"), "checkpoint": checkpoint}
        self._write(CURVE, canonical(curve), CURVE_ALLOWANCE, "prefix curve")
        self.checkpoint = checkpoint
        # Only after the curve commit: remove every checkpoint other than the committed one,
        # including an orphan left by an earlier interrupted record().
        removed = False
        for path in self.root.glob("prefix_best_checkpoint_u*.pt"):
            if path.name != checkpoint["name"]:
                path.unlink()
                removed = True
        if removed:
            _durable_dir(self.root)

    def record_failure(self, progress):
        """Separate from the prefix: last known progress and cost of a failed run."""
        raw = canonical(_finite_json(dict(progress, identity=self.identity, status="FAILED_RUN_PROGRESS")))
        self._write(FAILURE, raw, FAILURE_RECORD_CAP, "failure record")


def read_prefix(root, expected_identity=None):
    """Return the committed prefix, verifying cadence, earliest minimum and the named checkpoint."""
    root = Path(root)
    curve = json.loads((root / CURVE).read_bytes())
    require(curve["schema"] == SCHEMA and curve["status"] == STATUS, "prefix schema differs")
    if expected_identity is not None:
        require(curve["identity"] == expected_identity, "prefix identity or calibration configuration differs")
    interval, updates = curve["identity"]["interval"], curve["identity"]["updates"]
    steps = [item["update"] for item in curve["validations"]]
    require(steps and steps == list(range(interval, interval * len(steps) + 1, interval))
            and steps[-1] <= updates, "prefix updates are missing, duplicated or beyond the horizon")
    name = curve["checkpoint"]["name"]
    require(name == checkpoint_name(curve["checkpoint"]["best_update"]), "prefix checkpoint name differs")
    raw = (root / name).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == curve["checkpoint"]["sha256"]
            and len(raw) == curve["checkpoint"]["bytes"], "prefix checkpoint differs from its curve")
    best = min(curve["validations"], key=lambda item: item["V0_ADE"])  # first minimum = earliest
    require(best["update"] == curve["best_update"] == curve["checkpoint"]["best_update"]
            and best["V0_ADE"] == curve["best_V0_ADE"], "prefix best does not match the earliest minimum")
    return curve, raw


def candidate_u(curve_a, curve_b, horizon=19200, interval=960, budget_cap=None):
    """Registered U rule on two certified prefixes; returns (U or None, per-candidate table)."""
    for curve in (curve_a, curve_b):
        require(curve["identity"]["updates"] == horizon and curve["identity"]["interval"] == interval,
                "U requires calibration prefixes with the registered horizon and cadence")
    table = []
    chosen = None
    for k in CANDIDATE_KS:
        t = interval * k
        start = int(0.75 * t)
        row = {"k": k, "t_k": t, "from_update": start}
        ades = []
        for curve in (curve_a, curve_b):
            by_update = {item["update"]: item["V0_ADE"] for item in curve["validations"]}
            if t not in by_update or start not in by_update:
                ades = None
                break
            ades.append((by_update[start], by_update[t]))
        if ades is None:
            row["status"] = "PREFIX_INCOMPLETE"
        else:
            improvements = []
            for first, last in ades:
                improvements.append(None if first <= 0 else (first - last) / first)
            row["improvements"] = improvements
            ok = all(value is not None and value < 0.01 for value in improvements)
            within = budget_cap is None or t <= budget_cap
            row["status"] = "QUALIFIES" if ok and within else ("OVER_BUDGET" if ok else "NOT_CONVERGED")
            row["negative_improvement"] = any(value is not None and value < 0 for value in improvements)
            if row["status"] == "QUALIFIES" and chosen is None:
                chosen = t
        table.append(row)
    return chosen, table
