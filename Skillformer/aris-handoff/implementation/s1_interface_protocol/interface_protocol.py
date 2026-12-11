"""S1 identity, role, window, and public-record contract.

This module is deliberately independent of nuPlan and model imports.  It accepts
identity metadata only; future trajectories and labels are rejected at the API
boundary.  It does not choose the scientific split.  A caller must supply an
explicit parent-recording-to-role assignment produced under the preregistration.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import json
from pathlib import PurePosixPath
import re
from typing import Any, Iterable, Mapping, Sequence


ROLES = ("D0", "V0", "A", "B")
EVALUATION_ROLES = frozenset({"V0", "A", "B"})
FORBIDDEN_INPUT_KEYS = frozenset(
    {
        "label",
        "labels",
        "target",
        "targets",
        "future",
        "future_trajectory",
        "future_trajectories",
        "ground_truth",
        "ground_truth_trajectory",
        "y",
    }
)
TOKEN_RE = re.compile(r"[0-9a-fA-F]{16}")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
FORMAL_PAST_HORIZON_US = 2_000_000
FORMAL_FUTURE_HORIZON_US = 3_000_000
ALLOWED_IDENTITY_KEYS = frozenset(
    {
        "parent_log", "db_path", "lidar_pc_token", "scene_token", "iteration",
        "anchor_timestamp_us", "seed_timestamp_us", "source_record_id",
        "parent_verified", "anchor_verified", "identity_provenance_sha256",
    }
)
PARENT_RE = re.compile(
    r"(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)"
    r"(?:_\d{5}_\d{5})?"
)

REQUIRED_SCHEMA: dict[str, frozenset[str]] = {
    "ego_pose": frozenset({"token", "timestamp", "x", "y", "qw", "qx", "qy", "qz", "log_token"}),
    "lidar_box": frozenset({"token", "lidar_pc_token", "track_token", "x", "y", "vx", "vy", "yaw"}),
    "lidar_pc": frozenset({"token", "next_token", "prev_token", "ego_pose_token", "scene_token", "timestamp"}),
    "log": frozenset({"token", "logfile", "location", "map_version"}),
    "scene": frozenset({"token", "log_token", "name"}),
    "track": frozenset({"token", "category_token"}),
}


class ProtocolError(ValueError):
    """Fail-closed protocol validation error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ProtocolError(message)


def _canonical(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=True, allow_nan=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def _integer(value: Any, name: str, *, positive: bool = False) -> int:
    _require(isinstance(value, int) and not isinstance(value, bool), f"{name} must be an integer")
    _require(value > 0 if positive else value >= 0, f"{name} is outside its allowed range")
    return int(value)


def _token(value: Any, name: str) -> str:
    if isinstance(value, (bytes, bytearray, memoryview)):
        value = bytes(value).hex()
    _require(isinstance(value, str) and TOKEN_RE.fullmatch(value) is not None, f"{name} must be a 16-digit nuPlan token")
    return value.lower()


def normalize_parent(value: Any) -> str:
    _require(isinstance(value, str), "parent_log must be text")
    normalized = value.replace("\\", "/").rsplit("/", 1)[-1]
    normalized = normalized[:-3] if normalized.endswith(".db") else normalized
    match = PARENT_RE.fullmatch(normalized)
    _require(match is not None, f"unrecognized parent recording: {normalized}")
    return match.group(1)


def parent_from_db_path(value: Any) -> str:
    _require(isinstance(value, str) and value, "db_path must be nonempty text")
    path = PurePosixPath(value.replace("\\", "/"))
    _require(
        not path.is_absolute()
        and ".." not in path.parts
        and re.match(r"^[A-Za-z]:", value) is None,
        "db_path must be a safe relative path",
    )
    _require(path.suffix == ".db", "db_path must name a .db shard")
    return normalize_parent(path.name)


def validate_schema_contract(schema_result: Mapping[str, Any]) -> dict[str, Any]:
    """Check that captured schema supports identity/history adapters.

    The function consumes a schema artifact only.  It never opens a database.
    """
    objects = schema_result.get("objects")
    if objects is None and isinstance(schema_result.get("db"), Mapping):
        objects = schema_result["db"].get("objects")
    observed: dict[str, set[str]] = {}
    if isinstance(objects, list):
        for item in objects:
            _require(isinstance(item, Mapping), "schema object must be a mapping")
            _require(item.get("type") == "table", "only ordinary-table schema artifacts are accepted")
            name = item.get("name")
            columns = item.get("columns")
            _require(isinstance(name, str) and isinstance(columns, list), "invalid schema object")
            observed[name] = {
                column["name"]
                for column in columns
                if isinstance(column, Mapping) and isinstance(column.get("name"), str)
            }
    else:
        summary = schema_result.get("schema_result")
        tables = summary.get("tables") if isinstance(summary, Mapping) else None
        _require(isinstance(tables, Mapping), "schema artifact has no objects or table summary")
        for name, columns in tables.items():
            _require(
                isinstance(name, str)
                and isinstance(columns, list)
                and all(isinstance(column, str) for column in columns),
                "invalid schema table summary",
            )
            observed[name] = set(columns)
    missing = {
        table: sorted(required - observed.get(table, set()))
        for table, required in REQUIRED_SCHEMA.items()
        if required - observed.get(table, set())
    }
    _require(not missing, "captured schema is missing required fields: " + json.dumps(missing, sort_keys=True))
    return {
        "status": "SCHEMA_COMPATIBLE",
        "required_tables": sorted(REQUIRED_SCHEMA),
        "observed_table_count": len(observed),
        "schema_sha256": schema_result.get("schema_sha256")
        or (schema_result.get("db") or {}).get("schema_sha256")
        or (schema_result.get("schema_result") or {}).get("schema_sha256"),
    }


@dataclass(frozen=True)
class Window:
    start_us: int
    end_us: int

    def overlaps(self, other: "Window") -> bool:
        return max(self.start_us, other.start_us) < min(self.end_us, other.end_us)


def _reject_outcomes(metadata: Mapping[str, Any]) -> None:
    forbidden = sorted({str(key).lower() for key in metadata} & FORBIDDEN_INPUT_KEYS)
    _require(not forbidden, "identity API received forbidden outcome fields: " + ",".join(forbidden))
    unknown = sorted(str(key) for key in metadata if key not in ALLOWED_IDENTITY_KEYS)
    _require(not unknown, "identity API received fields outside its explicit schema: " + ",".join(unknown))


def build_public_record(
    metadata: Mapping[str, Any],
    *,
    role: str,
    past_horizon_us: int,
    future_horizon_us: int,
) -> dict[str, Any]:
    """Create one auditable identity/window record without reading outcomes."""
    _reject_outcomes(metadata)
    _require(role in ROLES, f"unknown role: {role}")
    past_horizon_us = _integer(past_horizon_us, "past_horizon_us")
    future_horizon_us = _integer(future_horizon_us, "future_horizon_us", positive=True)
    parent_log = normalize_parent(metadata.get("parent_log"))
    db_path = metadata.get("db_path")
    _require(parent_from_db_path(db_path) == parent_log, "db shard and parent_log disagree")
    lidar_pc_token = _token(metadata.get("lidar_pc_token"), "lidar_pc_token")
    scene_token = metadata.get("scene_token")
    scene_token = None if scene_token is None else _token(scene_token, "scene_token")
    source_record_id = metadata.get("source_record_id")
    _require(
        source_record_id is None or isinstance(source_record_id, (str, int)),
        "source_record_id must be a scalar string or integer",
    )
    parent_verified = metadata.get("parent_verified") is True
    anchor_verified = metadata.get("anchor_verified") is True
    provenance = metadata.get("identity_provenance_sha256")
    provenance_valid = isinstance(provenance, str) and SHA256_RE.fullmatch(provenance) is not None

    iteration_raw = metadata.get("iteration")
    timestamp_raw = metadata.get("anchor_timestamp_us")
    iteration = None if iteration_raw is None else _integer(iteration_raw, "iteration")
    anchor_timestamp_us = None if timestamp_raw is None else _integer(
        timestamp_raw, "anchor_timestamp_us", positive=True
    )
    identity_complete = iteration is not None and anchor_timestamp_us is not None
    identity_verified = identity_complete and parent_verified and anchor_verified and provenance_valid
    anchor_payload = None
    window = None
    if identity_complete:
        anchor_payload = {
            "parent_log": parent_log,
            "lidar_pc_token": lidar_pc_token,
            "iteration": iteration,
            "anchor_timestamp_us": anchor_timestamp_us,
        }
        window = Window(
            start_us=anchor_timestamp_us - past_horizon_us,
            end_us=anchor_timestamp_us + future_horizon_us,
        )

    record = {
        "role": role,
        "parent_log": parent_log,
        "db_path": db_path,
        "scene_token": scene_token,
        "lidar_pc_token": lidar_pc_token,
        "iteration": iteration,
        "anchor_timestamp_us": anchor_timestamp_us,
        "anchor_status": "verified" if identity_verified else ("unverified" if identity_complete else "unknown"),
        "anchor_id": _digest(anchor_payload) if anchor_payload is not None else None,
        "window_start_us": window.start_us if window else None,
        "window_end_us": window.end_us if window else None,
        "past_horizon_us": past_horizon_us,
        "future_horizon_us": future_horizon_us,
        "unit": "meters",
        "coordinate_frame": "ego_at_anchor",
        "source_record_id": source_record_id,
        "parent_verified": parent_verified,
        "anchor_verified": anchor_verified,
        "identity_provenance_sha256": provenance if provenance_valid else None,
    }
    # A seed timestamp may be retained for audit, but never fills the anchor.
    if metadata.get("seed_timestamp_us") is not None:
        record["seed_timestamp_us"] = _integer(metadata["seed_timestamp_us"], "seed_timestamp_us", positive=True)
    record["record_sha256"] = _digest(record)
    return record


def _check_overlaps(records: Sequence[Mapping[str, Any]]) -> None:
    grouped: dict[tuple[str, str], list[Mapping[str, Any]]] = defaultdict(list)
    for record in records:
        if record["role"] in EVALUATION_ROLES and record["anchor_status"] == "verified":
            grouped[(record["role"], record["parent_log"])].append(record)
    for (role, parent_log), values in grouped.items():
        ordered = sorted(values, key=lambda row: (row["window_start_us"], row["window_end_us"], row["anchor_id"]))
        for left, right in zip(ordered, ordered[1:]):
            a = Window(left["window_start_us"], left["window_end_us"])
            b = Window(right["window_start_us"], right["window_end_us"])
            _require(
                not a.overlaps(b),
                f"overlapping evaluation windows in {role}/{parent_log}: {left['anchor_id']} vs {right['anchor_id']}",
            )


def make_log_splits(
    records: Iterable[Mapping[str, Any]],
    *,
    parent_roles: Mapping[str, str],
    all_role_exclusions: Iterable[str],
    unseen_b_exclusions: Iterable[str],
    formal_evidence: Mapping[str, Any],
    past_horizon_us: int = FORMAL_PAST_HORIZON_US,
    future_horizon_us: int = FORMAL_FUTURE_HORIZON_US,
    duplicate_policy: str = "reject",
) -> dict[str, Any]:
    """Validate explicit parent roles and emit four public-record manifests.

    This function never invents a role assignment.  Formal role selection remains
    a preregistration decision outside this implementation.
    """
    _require(duplicate_policy in {"reject", "keep_first"}, "unsupported duplicate_policy")
    _require(
        past_horizon_us == FORMAL_PAST_HORIZON_US
        and future_horizon_us == FORMAL_FUTURE_HORIZON_US,
        "formal split horizons are frozen at 2s past and 3s future",
    )
    _require(isinstance(formal_evidence, Mapping), "formal evidence is required")
    required_evidence_fields = frozenset(
        {
            "parent_role_manifest_sha256",
            "all_role_exclusions_sha256",
            "unseen_b_exclusions_sha256",
        }
    )
    _require(
        set(formal_evidence) == required_evidence_fields,
        "formal evidence must contain exactly the approved digest fields",
    )
    for field in (
        "parent_role_manifest_sha256",
        "all_role_exclusions_sha256",
        "unseen_b_exclusions_sha256",
    ):
        value = formal_evidence.get(field)
        _require(
            isinstance(value, str) and SHA256_RE.fullmatch(value) is not None,
            f"missing or invalid formal evidence: {field}",
        )
    normalized_roles: dict[str, str] = {}
    for parent, role in parent_roles.items():
        parent = normalize_parent(parent)
        _require(role in ROLES, f"unknown role for {parent}: {role}")
        _require(parent not in normalized_roles, f"duplicate parent assignment: {parent}")
        normalized_roles[parent] = role
    all_excluded = {normalize_parent(value) for value in all_role_exclusions}
    b_excluded = {normalize_parent(value) for value in unseen_b_exclusions}
    _require(not (set(normalized_roles) & all_excluded), "all-role excluded parent was assigned")
    _require(
        not {parent for parent, role in normalized_roles.items() if role == "B"} & b_excluded,
        "unseen-B excluded parent was assigned to B",
    )

    public_records: list[dict[str, Any]] = []
    seen_identity: dict[tuple[Any, ...], dict[str, Any]] = {}
    stable_identity_timestamps: dict[tuple[Any, ...], Any] = {}
    duplicate_count = 0
    for metadata in records:
        _reject_outcomes(metadata)
        parent = normalize_parent(metadata.get("parent_log"))
        _require(parent in normalized_roles, f"parent has no explicit role assignment: {parent}")
        record = build_public_record(
            metadata,
            role=normalized_roles[parent],
            past_horizon_us=past_horizon_us,
            future_horizon_us=future_horizon_us,
        )
        stable_identity = (record["parent_log"], record["lidar_pc_token"], record["iteration"])
        if stable_identity in stable_identity_timestamps:
            _require(
                stable_identity_timestamps[stable_identity] == record["anchor_timestamp_us"],
                "conflicting timestamp for stable public record identity",
            )
        else:
            stable_identity_timestamps[stable_identity] = record["anchor_timestamp_us"]
        identity = (
            record["parent_log"],
            record["lidar_pc_token"],
            record["iteration"],
            record["anchor_timestamp_us"],
        )
        if identity in seen_identity:
            duplicate_count += 1
            _require(duplicate_policy == "keep_first", "duplicate public record identity")
            _require(
                seen_identity[identity]["record_sha256"] == record["record_sha256"],
                "conflicting duplicate public record identity",
            )
            continue
        seen_identity[identity] = record
        public_records.append(record)

    _require(public_records, "no public records supplied")
    observed_parents = {record["parent_log"] for record in public_records}
    _require(
        observed_parents == set(normalized_roles),
        "parent role assignment and observed record parents differ",
    )
    _check_overlaps(public_records)
    public_records.sort(
        key=lambda row: (
            ROLES.index(row["role"]),
            row["parent_log"],
            row["anchor_timestamp_us"] if row["anchor_timestamp_us"] is not None else -1,
            row["lidar_pc_token"],
        )
    )
    unknown = sum(record["anchor_status"] == "unknown" for record in public_records)
    unverified = sum(record["anchor_status"] == "unverified" for record in public_records)
    manifests = {
        role: [record for record in public_records if record["role"] == role]
        for role in ROLES
    }
    empty_roles = [role for role in ROLES if not manifests[role]]
    blockers = []
    if unknown:
        blockers.append(f"{unknown} records have unknown anchor identity")
    if unverified:
        blockers.append(f"{unverified} records have unverified identity provenance")
    if empty_roles:
        blockers.append("empty required roles: " + ",".join(empty_roles))
    # This implementation validates structure and digest syntax only.  A later
    # evidence-capture step must authenticate the source artifacts before a
    # formal split can be declared ready.
    blockers.append("formal evidence source authentication is not implemented")
    payload = {
        "schema": "skillformer_s1_public_records_v1",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "status": "PRECONDITION_BLOCKED",
        "structural_status": "STRUCTURAL_READY" if len(blockers) == 1 else "STRUCTURAL_BLOCKED",
        "formal_ready": False,
        "blockers": blockers,
        "duplicate_policy": duplicate_policy,
        "exact_duplicates_removed": duplicate_count,
        "window_rule": {
            "interval": "[anchor-past, anchor+future)",
            "past_horizon_us": past_horizon_us,
            "future_horizon_us": future_horizon_us,
            "nonoverlap_roles": sorted(EVALUATION_ROLES),
        },
        "role_parent_counts": dict(Counter(normalized_roles.values())),
        "role_record_counts": {role: len(rows) for role, rows in manifests.items()},
        "parent_roles": dict(sorted(normalized_roles.items())),
        "all_role_exclusions_enforced": sorted(all_excluded),
        "unseen_b_exclusions_enforced": sorted(b_excluded),
        "formal_evidence_digests": {
            field: formal_evidence[field] for field in sorted(required_evidence_fields)
        },
        "manifests": manifests,
    }
    payload["manifest_sha256"] = _digest(payload)
    return payload
