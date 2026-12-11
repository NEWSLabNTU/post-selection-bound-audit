#!/usr/bin/env python3
"""Audit date/vehicle reuse using split-registration metadata only.

This script never opens a nuPlan DB.  It reads only the frozen CSV manifests.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone
from pathlib import Path


SPLIT_FILES = {
    "train_pool_v2": "train_pool_v2_recordings.csv",
    "development_v2_full": "development_v2_full_recordings.csv",
    "development_v2_matched": "development_v2_matched_recordings.csv",
    "confirmation": "confirmation_recordings.csv",
    "sealed20": "sealed20_recordings.csv",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_vehicle_day(value: str) -> tuple[str, str]:
    marker = "_veh-"
    if len(value) < 12 or marker not in value:
        raise ValueError(f"invalid canonical vehicle_day: {value!r}")
    date, vehicle = value.split(marker, 1)
    if len(date) != 10 or not vehicle:
        raise ValueError(f"invalid canonical vehicle_day: {value!r}")
    return date, vehicle


def read_unique_days(path: Path) -> list[dict[str, str]]:
    by_day: dict[str, dict[str, str]] = {}
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            day = row["vehicle_day"]
            date, vehicle = parse_vehicle_day(day)
            compact = {
                "vehicle_day": day,
                "date": date,
                "vehicle": vehicle,
                "city": row["city"],
            }
            if day in by_day and by_day[day] != compact:
                raise ValueError(f"inconsistent metadata for {day} in {path}")
            by_day[day] = compact
    return sorted(by_day.values(), key=lambda r: r["vehicle_day"].encode("utf-8"))


def connected_components(days: list[dict[str, str]]) -> list[list[str]]:
    """Components induced by sharing either a date or a vehicle."""
    date_to_days: dict[str, list[str]] = defaultdict(list)
    vehicle_to_days: dict[str, list[str]] = defaultdict(list)
    for row in days:
        date_to_days[row["date"]].append(row["vehicle_day"])
        vehicle_to_days[row["vehicle"]].append(row["vehicle_day"])
    adjacency: dict[str, set[str]] = {r["vehicle_day"]: set() for r in days}
    for members in list(date_to_days.values()) + list(vehicle_to_days.values()):
        for member in members:
            adjacency[member].update(members)
    remaining = set(adjacency)
    components: list[list[str]] = []
    while remaining:
        start = min(remaining, key=lambda x: x.encode("utf-8"))
        queue: deque[str] = deque([start])
        component: set[str] = set()
        while queue:
            current = queue.popleft()
            if current in component:
                continue
            component.add(current)
            queue.extend(adjacency[current] - component)
        remaining -= component
        components.append(sorted(component, key=lambda x: x.encode("utf-8")))
    return sorted(components, key=lambda c: (-len(c), c[0].encode("utf-8")))


def summarize_days(days: list[dict[str, str]]) -> dict:
    vehicle_counts = Counter(r["vehicle"] for r in days)
    date_counts = Counter(r["date"] for r in days)
    city_counts = Counter(r["city"] for r in days)
    components = connected_components(days)
    return {
        "vehicle_days": len(days),
        "unique_vehicles": len(vehicle_counts),
        "unique_dates": len(date_counts),
        "city_counts": dict(sorted(city_counts.items())),
        "days_per_vehicle": {
            "min": min(vehicle_counts.values(), default=0),
            "median": sorted(vehicle_counts.values())[len(vehicle_counts) // 2] if vehicle_counts else 0,
            "max": max(vehicle_counts.values(), default=0),
            "vehicles_with_multiple_days": sum(v > 1 for v in vehicle_counts.values()),
            "distribution": dict(sorted(Counter(vehicle_counts.values()).items())),
        },
        "vehicle_days_per_date": {
            "min": min(date_counts.values(), default=0),
            "median": sorted(date_counts.values())[len(date_counts) // 2] if date_counts else 0,
            "max": max(date_counts.values(), default=0),
            "dates_with_multiple_vehicle_days": sum(v > 1 for v in date_counts.values()),
            "distribution": dict(sorted(Counter(date_counts.values()).items())),
        },
        "shared_date_or_vehicle_components": {
            "count": len(components),
            "largest_sizes": [len(c) for c in components[:10]],
            "largest_members": components[:3],
        },
        "vehicles": dict(sorted(vehicle_counts.items(), key=lambda kv: kv[0].encode("utf-8"))),
        "dates": dict(sorted(date_counts.items(), key=lambda kv: kv[0].encode("utf-8"))),
    }


def overlap(left: list[dict[str, str]], right: list[dict[str, str]]) -> dict:
    lvehicles = {r["vehicle"] for r in left}
    rvehicles = {r["vehicle"] for r in right}
    ldates = {r["date"] for r in left}
    rdates = {r["date"] for r in right}
    ldays = {r["vehicle_day"] for r in left}
    rdays = {r["vehicle_day"] for r in right}
    return {
        "vehicle_day_overlap_count": len(ldays & rdays),
        "vehicle_overlap_count": len(lvehicles & rvehicles),
        "vehicle_overlap": sorted(lvehicles & rvehicles, key=lambda x: x.encode("utf-8")),
        "date_overlap_count": len(ldates & rdates),
        "date_overlap": sorted(ldates & rdates, key=lambda x: x.encode("utf-8")),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    split_days: dict[str, list[dict[str, str]]] = {}
    inputs: dict[str, dict] = {}
    for split, filename in SPLIT_FILES.items():
        path = args.split_dir / filename
        split_days[split] = read_unique_days(path)
        inputs[split] = {"path": str(path), "sha256": sha256_file(path)}

    pairs = [
        ("train_pool_v2", "development_v2_full"),
        ("train_pool_v2", "confirmation"),
        ("development_v2_full", "confirmation"),
        ("sealed20", "confirmation"),
    ]
    result = {
        "schema_version": "dependency-audit-v1",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "registration CSV metadata only; no DB was opened",
        "inputs": inputs,
        "splits": {k: summarize_days(v) for k, v in split_days.items()},
        "cross_split_overlap": {
            f"{a}__{b}": overlap(split_days[a], split_days[b]) for a, b in pairs
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
