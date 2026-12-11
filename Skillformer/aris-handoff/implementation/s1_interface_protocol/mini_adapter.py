"""Engineering-only adapter for the already-exposed nuPlan-mini audit ledger.

The adapter intentionally does not create D0/V0/A/B assignments.  The mini
cache was previously deserialized and is therefore ineligible for unseen B.
Only identity fields from the audit ledger are copied; tensor summaries,
labels, poses, and outcome-derived values are ignored.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import PurePosixPath
from typing import Any, Mapping

from .interface_protocol import ProtocolError, TOKEN_RE, Window, normalize_parent, parent_from_db_path


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ProtocolError(message)


def extract_exposed_mini_identities(ledger: Mapping[str, Any]) -> dict[str, Any]:
    """Extract identity-only rows from a prior audit artifact.

    This is an engineering audit, not a scientific split generator.  It never
    promotes mini rows to a formal role and never reads values under ``arrays``.
    """
    rows = ledger.get("records")
    _require(isinstance(rows, list) and rows, "ledger must contain records")
    identities: list[dict[str, Any]] = []
    blocker_counts: Counter[str] = Counter()

    for position, row in enumerate(rows):
        _require(isinstance(row, Mapping), f"record {position} must be a mapping")
        source_index = row.get("index")
        _require(
            isinstance(source_index, int) and not isinstance(source_index, bool) and source_index >= 0,
            f"record {position} index must be a nonnegative integer",
        )
        parent = normalize_parent(row.get("parent"))
        token = row.get("scenario_token")
        _require(isinstance(token, str) and TOKEN_RE.fullmatch(token) is not None, f"record {position} has invalid token")
        matches = row.get("db_matches")
        _require(isinstance(matches, list) and len(matches) == 1, f"record {position} needs one DB match")
        match = matches[0]
        _require(isinstance(match, Mapping), f"record {position} DB match is invalid")
        database = match.get("database")
        _require(isinstance(database, str), f"record {position} database is missing")
        relative_db = PurePosixPath(database.replace("\\", "/")).name
        _require(parent_from_db_path(relative_db) == parent, f"record {position} DB parent mismatch")
        _require(normalize_parent(match.get("parent")) == parent, f"record {position} match parent mismatch")

        iteration = row.get("iteration")
        timestamp = row.get("timestamp_us")
        if not isinstance(iteration, int) or isinstance(iteration, bool) or iteration < 0:
            iteration = None
            blocker_counts["missing_or_invalid_iteration"] += 1
        if not isinstance(timestamp, int) or isinstance(timestamp, bool) or timestamp <= 0:
            timestamp = None
            blocker_counts["missing_or_invalid_anchor_timestamp"] += 1
        identities.append(
            {
                "source_index": source_index,
                "parent_log": parent,
                "db_file": relative_db,
                "scenario_token": token.lower(),
                "iteration": iteration,
                "anchor_timestamp_us": timestamp,
                "saved_anchor_status": (
                    "saved_not_equated_with_seed"
                    if iteration is not None and timestamp is not None
                    else "unknown"
                ),
            }
        )

    duplicate_keys = Counter(
        (r["parent_log"], r["scenario_token"], r["iteration"], r["anchor_timestamp_us"])
        for r in identities
    )
    duplicate_count = sum(count - 1 for count in duplicate_keys.values() if count > 1)
    if duplicate_count:
        blocker_counts["duplicate_identity"] += duplicate_count

    blockers = [f"{name}: {count}" for name, count in sorted(blocker_counts.items())]
    return {
        "schema": "skillformer_s1_mini_identity_audit_v1",
        "scope": "engineering_only_already_exposed_nuplan_mini",
        "formal_role_assignment": None,
        "confirmation_eligible": False,
        "unseen_b_eligible": False,
        "status": "METADATA_EXTRACTED_UNVERIFIED" if not blockers else "PRECONDITION_BLOCKED",
        "blockers": blockers,
        "record_count": len(identities),
        "parent_count": len({row["parent_log"] for row in identities}),
        "records": identities,
    }


def audit_window_overlaps(
    identity_audit: Mapping[str, Any], *, past_horizon_us: int = 2_000_000,
    future_horizon_us: int = 3_000_000,
) -> dict[str, Any]:
    """Report, but never silently resolve, same-parent window overlaps."""
    _require(past_horizon_us >= 0 and future_horizon_us > 0, "invalid horizon")
    grouped: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for row in identity_audit.get("records", []):
        if row.get("saved_anchor_status") == "saved_not_equated_with_seed":
            grouped[row["parent_log"]].append(row)
    overlaps: list[dict[str, Any]] = []
    for parent, rows in grouped.items():
        ordered = sorted(rows, key=lambda row: (row["anchor_timestamp_us"], row["scenario_token"]))
        for left_index, left in enumerate(ordered):
            for right in ordered[left_index + 1:]:
                if right["anchor_timestamp_us"] - left["anchor_timestamp_us"] >= past_horizon_us + future_horizon_us:
                    break
                a = Window(left["anchor_timestamp_us"] - past_horizon_us, left["anchor_timestamp_us"] + future_horizon_us)
                b = Window(right["anchor_timestamp_us"] - past_horizon_us, right["anchor_timestamp_us"] + future_horizon_us)
                if a.overlaps(b):
                    overlaps.append(
                        {
                            "parent_log": parent,
                            "left_scenario_token": left["scenario_token"],
                            "right_scenario_token": right["scenario_token"],
                            "left_anchor_timestamp_us": left["anchor_timestamp_us"],
                            "right_anchor_timestamp_us": right["anchor_timestamp_us"],
                        }
                    )
    return {
        "interval_rule": "[anchor-past, anchor+future)",
        "past_horizon_us": past_horizon_us,
        "future_horizon_us": future_horizon_us,
        "overlap_count": len(overlaps),
        "overlaps": overlaps,
        "policy": "report_only_no_silent_deletion",
    }
