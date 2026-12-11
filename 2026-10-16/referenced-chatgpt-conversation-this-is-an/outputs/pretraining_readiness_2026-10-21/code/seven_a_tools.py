#!/usr/bin/env python3
"""Deterministic 7a action counting and throughput-sample selection.

Input is a post-pilot window manifest.  This tool performs no model forward pass.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


MODEL_K = {"wayformer": 31, "autobot": 14}
REQUIRED = {"model", "window_id", "vehicle_day", "recording_id", "city", "split", "eligible", "N"}


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_bool(value: str) -> bool:
    lowered = value.strip().lower()
    if lowered in {"1", "true", "yes"}:
        return True
    if lowered in {"0", "false", "no"}:
        return False
    raise ValueError(f"invalid boolean: {value!r}")


def load_windows(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"missing columns: {sorted(missing)}")
        rows = []
        seen: set[tuple[str, str]] = set()
        for raw in reader:
            model = raw["model"].strip().lower()
            if model not in MODEL_K:
                raise ValueError(f"unsupported model {model!r}; MTR K is not frozen")
            key = (model, raw["window_id"])
            if key in seen:
                raise ValueError(f"duplicate model/window_id: {key}")
            seen.add(key)
            n = int(raw["N"])
            if n < 0:
                raise ValueError(f"negative N for {key}")
            eligible = parse_bool(raw["eligible"])
            k = MODEL_K[model]
            outside = max(n - k, 0) if eligible else 0
            rows.append(
                {
                    **raw,
                    "model": model,
                    "eligible": eligible,
                    "N": n,
                    "K": k,
                    "L": outside,
                    "A": k * outside,
                    "legal_swap": eligible and outside > 0,
                }
            )
    return rows


def quantiles(values: list[int]) -> dict[str, float | int | None]:
    if not values:
        return {k: None for k in ["min", "p25", "p50", "p75", "p90", "p95", "p99", "max"]}
    ordered = sorted(values)
    def q(p: float) -> float:
        pos = (len(ordered) - 1) * p
        lo, hi = math.floor(pos), math.ceil(pos)
        if lo == hi:
            return float(ordered[lo])
        return ordered[lo] * (hi - pos) + ordered[hi] * (pos - lo)
    return {
        "min": ordered[0], "p25": q(0.25), "p50": q(0.50), "p75": q(0.75),
        "p90": q(0.90), "p95": q(0.95), "p99": q(0.99), "max": ordered[-1],
    }


def throughput_sample(rows: list[dict]) -> list[dict]:
    legal = [r for r in rows if r["split"] == "development_v2_full" and r["legal_swap"]]
    legal.sort(key=lambda r: (r["L"], r["window_id"].encode("utf-8")))
    n = len(legal)
    selected: list[dict] = []
    base, remainder = divmod(n, 4)
    cursor = 0
    for stratum in range(4):
        size = base + (1 if stratum < remainder else 0)
        start, end = cursor, cursor + size
        cursor = end
        members = legal[start:end]
        members.sort(key=lambda r: (digest("swap-throughput-v1|" + r["window_id"]), r["window_id"].encode("utf-8")))
        for rank, row in enumerate(members[: min(25, len(members))], start=1):
            selected.append(
                {
                    "model": row["model"], "stratum": stratum, "rank_within_stratum": rank,
                    "window_id": row["window_id"], "vehicle_day": row["vehicle_day"],
                    "recording_id": row["recording_id"], "city": row["city"],
                    "N": row["N"], "K": row["K"], "L": row["L"], "A": row["A"],
                    "selection_sha256": digest("swap-throughput-v1|" + row["window_id"]),
                }
            )
    return selected


def summarize(rows: list[dict]) -> dict:
    result: dict[str, dict] = {}
    for model in sorted({r["model"] for r in rows}):
        current = [r for r in rows if r["model"] == model]
        legal = [r for r in current if r["legal_swap"]]
        days = {r["vehicle_day"] for r in current if r["eligible"]}
        legal_days = {r["vehicle_day"] for r in legal}
        result[model] = {
            "K": MODEL_K[model],
            "windows_total": len(current),
            "windows_eligible": sum(r["eligible"] for r in current),
            "windows_legal_swap": len(legal),
            "vehicle_days_eligible": len(days),
            "vehicle_days_legal_swap": len(legal_days),
            "recordings_legal_swap": len({r["recording_id"] for r in legal}),
            "action_total": sum(r["A"] for r in current),
            "N_quantiles": quantiles([r["N"] for r in current if r["eligible"]]),
            "L_quantiles": quantiles([r["L"] for r in current if r["eligible"]]),
            "A_quantiles": quantiles([r["A"] for r in current if r["eligible"]]),
            "ineligible_reasons": dict(sorted(Counter(r.get("exclusion_reason", "") for r in current if not r["eligible"]).items())),
        }
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--windows", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    rows = load_windows(args.windows)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    sample_rows: list[dict] = []
    for model in sorted({r["model"] for r in rows}):
        sample_rows.extend(throughput_sample([r for r in rows if r["model"] == model]))
    sample_path = args.output_dir / "throughput_sample.csv"
    if sample_rows:
        with sample_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(sample_rows[0]), lineterminator="\n")
            writer.writeheader(); writer.writerows(sample_rows)
    report = {
        "schema_version": "seven-a-count-v1",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "input": {"path": str(args.windows), "sha256": sha256_file(args.windows)},
        "models": summarize(rows),
        "throughput_sample": {
            "path": str(sample_path), "rows": len(sample_rows),
            "sha256": sha256_file(sample_path) if sample_rows else None,
        },
        "mtr_gate": "not evaluated: MTR K is intentionally not bound by this tool",
    }
    (args.output_dir / "seven_a_summary.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
