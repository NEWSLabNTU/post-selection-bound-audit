#!/usr/bin/env python3
"""Tool-capable local verification for the three compact-review blockers."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path


SPEC_REL = (
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
    "POST_20261105_READ2_CATALOG_COMPACT_REVIEW_V4/READ2_COMPACT_V4_API_REVIEW_SPEC.json"
)
SPEC_SHA = "626d6654162b8c2b8e47e0482f6c42d67e12310bb6cca2e08e65907f8c4aac73"
POLICY_REL = "aris-handoff/config/execution_policy.json"
POLICY_SHA = "a80cdc00fc8bde2d087c764640d7a2aef8c87830b1fdc3b75bb1ae9c2721cebf"
V4_REL = (
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
    "POST_20261105_READ2_CATALOG_COMPACT_REVIEW_V4"
)
FIRST_CATALOG_REL = (
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
    "POST_20261105_READ2_CATALOG_FINAL_V3/REAL_COMPLETE_CATALOG_V3/READ2_COMPLETE_CATALOG_V3.json"
)
FINAL_CATALOG_REL = (
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
    "POST_20261105_READ2_CATALOG_FINAL_V3/REAL_COMPLETE_CATALOG_V3_ATTEMPT2/READ2_COMPLETE_CATALOG_V3.json"
)
REFUSAL_REL = V4_REL + "/ATTEMPT1_REFUSAL_EVIDENCE_V1.json"
REPRO_REL = V4_REL + "/ATTEMPT1_REFUSAL_REPRO_V2"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> object:
    return json.loads(path.read_bytes().decode("utf-8"))


def fraction_digits(value: str) -> int:
    match = re.fullmatch(r".+\.(\d+)[+-]\d\d:\d\d", value)
    if match is None:
        raise RuntimeError(f"timestamp does not expose a fractional field: {value}")
    return len(match.group(1))


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: verify_blocking_evidence_v1.py REPO_ROOT OUTPUT_JSON")
    root = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve()

    spec_path = root / SPEC_REL
    if sha(spec_path) != SPEC_SHA:
        raise RuntimeError("fixed 34-file review spec SHA differs")
    spec = load_json(spec_path)
    files = spec["files"]
    if len(files) != 33 or len(set(files)) != 33:
        raise RuntimeError("review spec is not exactly 33 unique files")
    verified_files = []
    for rel in files:
        path = root / rel
        if not path.is_file() or path.is_symlink():
            raise RuntimeError(f"review file missing or symlink: {rel}")
        verified_files.append({"path": rel, "bytes": path.stat().st_size, "sha256": sha(path)})

    policy_path = root / POLICY_REL
    if sha(policy_path) != POLICY_SHA:
        raise RuntimeError("real execution policy SHA differs")
    policy_raw = policy_path.read_bytes()
    policy = json.loads(policy_raw.decode("utf-8"))
    forbidden_needles = [
        "k_read2_20261105_full_v2",
        "k_read2_fv2u",
        "k_read2_fv2r",
        "READ2_FINAL_CATALOG",
    ]
    counts = {needle: policy_raw.count(needle.encode("utf-8")) for needle in forbidden_needles}
    if any(counts.values()):
        raise RuntimeError(f"read2 candidate appears in real policy: {counts}")
    read2_top_level_keys = [key for key in policy if re.search(r"(^|_)read2($|_)", key, re.IGNORECASE)]
    if read2_top_level_keys:
        raise RuntimeError(f"read2 policy entry exists: {read2_top_level_keys}")

    first_catalog_path = root / FIRST_CATALOG_REL
    final_catalog_path = root / FINAL_CATALOG_REL
    if sha(first_catalog_path) != "62b3a860887a883003f78ba164afa0387112c098c60f7016aa3239c4250698a6":
        raise RuntimeError("attempt1 catalog SHA differs")
    if sha(final_catalog_path) != "4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154":
        raise RuntimeError("attempt2 catalog SHA differs")
    first_timestamp = load_json(first_catalog_path)["A_acceptance_snapshot"]["as_of_utc"]
    final_timestamp = load_json(final_catalog_path)["A_acceptance_snapshot"]["as_of_utc"]
    if fraction_digits(first_timestamp) != 7 or fraction_digits(final_timestamp) != 6:
        raise RuntimeError("attempt timestamp precision evidence differs")
    try:
        datetime.fromisoformat(first_timestamp)
    except ValueError as exc:
        first_error = str(exc)
    else:
        raise RuntimeError("Python 3.9 unexpectedly accepted the seven-digit timestamp")
    datetime.fromisoformat(final_timestamp)

    refusal_path = root / REFUSAL_REL
    refusal = load_json(refusal_path)
    if refusal["reproduction"]["native_exit_code"] != 2:
        raise RuntimeError("refusal evidence exit code differs")
    if refusal["reproduction"]["stderr_complete"] != "REFUSED: Invalid isoformat string: '2026-11-05T20:30:54.0145035+08:00'\r\n":
        raise RuntimeError("refusal evidence stderr differs")
    repro_dir = root / REPRO_REL
    for name, expected in refusal["reproduction"]["partial_output"].items():
        if sha(repro_dir / name) != expected:
            raise RuntimeError(f"refusal reproduction artifact SHA differs: {name}")

    result = {
        "schema": "skillformer_read2_blocking_evidence_verification_v1",
        "status": "PASS_LOCAL_TOOL_CAPABLE_VERIFICATION_NOT_EXECUTION_AUTHORIZATION",
        "server_connected": False,
        "numeric_arrays_read": False,
        "review_spec": {"path": SPEC_REL, "sha256": SPEC_SHA, "file_count": len(files)},
        "verified_review_files": verified_files,
        "policy_lock": {
            "path": POLICY_REL,
            "sha256": POLICY_SHA,
            "bytes": len(policy_raw),
            "top_level_entry_count": len(policy),
            "candidate_string_counts": counts,
            "read2_top_level_keys": read2_top_level_keys,
            "candidate_policy_entry_initialized": False,
        },
        "attempt1_refusal": {
            "evidence_path": REFUSAL_REL,
            "evidence_sha256": sha(refusal_path),
            "attempt1_catalog_sha256": sha(first_catalog_path),
            "attempt1_timestamp": first_timestamp,
            "attempt1_fraction_digits": 7,
            "python39_error": first_error,
            "native_exit_code": 2,
            "stderr_complete": refusal["reproduction"]["stderr_complete"],
            "reproduction_partial_artifact_sha_match": True,
            "history_preserved": True,
        },
        "attempt2": {
            "catalog_sha256": sha(final_catalog_path),
            "timestamp": final_timestamp,
            "fraction_digits": 6,
            "python39_fromisoformat_accepted": True,
        },
        "blocking_closure": {"B1": True, "B2": True, "B3": True},
    }
    output.parent.mkdir(parents=True, exist_ok=False)
    output.write_bytes((json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"status": "PASS", "sha256": sha(output), "verified_files": len(files)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
