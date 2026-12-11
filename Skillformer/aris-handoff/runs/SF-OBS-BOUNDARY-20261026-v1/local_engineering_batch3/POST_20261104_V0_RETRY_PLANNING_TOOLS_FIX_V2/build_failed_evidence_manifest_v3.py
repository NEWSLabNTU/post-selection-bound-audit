"""Build a deterministic inventory of preserved V0-retry test evidence.

This is a local evidence utility.  It reads file bytes only to compute hashes;
it does not execute the retry tools, connect to a server, or touch policy.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
HANDOFF = PACKAGE.parents[3]
OUTPUT = PACKAGE / "FAILED_ATTEMPTS_AND_WORKTREES_MANIFEST_V3.json"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inventory(label: str, path: Path, category: str) -> dict:
    if not path.is_dir():
        raise RuntimeError(f"required evidence directory is absent: {path}")
    rows = []
    for item in sorted(path.rglob("*"), key=lambda value: value.as_posix()):
        if item.is_symlink():
            raise RuntimeError(f"evidence tree contains a symlink: {item}")
        if item.is_file():
            rows.append({
                "relative_path": item.relative_to(path).as_posix(),
                "size_bytes": item.stat().st_size,
                "sha256": sha256_file(item),
            })
    canonical = b"".join(
        (row["relative_path"] + "\0" + str(row["size_bytes"]) + "\0"
         + row["sha256"] + "\n").encode("utf-8")
        for row in rows
    )
    return {
        "label": label,
        "category": category,
        "path": str(path),
        "file_count": len(rows),
        "size_bytes": sum(row["size_bytes"] for row in rows),
        "tree_sha256": hashlib.sha256(canonical).hexdigest(),
        "tree_sha256_algorithm": (
            "sha256(concat(sorted(relative_path + NUL + decimal_size + NUL + "
            "file_sha256 + LF)))"
        ),
    }


def main() -> int:
    evidence = PACKAGE / "test-evidence"
    required = [
        ("failed_attempt_1", evidence / "V2_CHAIN", "failed_attempt_directory"),
        ("failed_attempt_2", evidence / "V2_CHAIN_ATTEMPT2", "failed_attempt_directory"),
        ("failed_attempt_3", evidence / "V2_CHAIN_ATTEMPT3", "failed_attempt_directory"),
        ("failed_attempt_4", evidence / "V2_CHAIN_ATTEMPT4", "failed_attempt_directory"),
        ("failed_attempt_5", evidence / "V2_CHAIN_ATTEMPT5", "failed_attempt_directory"),
        ("failed_attempt_6", evidence / "V2_CHAIN_ATTEMPT6", "failed_attempt_directory"),
        ("attempt_5_worktree", HANDOFF / "rtv2_v5", "supporting_worktree"),
        ("attempt_6_worktree", HANDOFF / "rtv2_v6", "supporting_worktree"),
        ("passing_attempt_7_worktree", HANDOFF / "rtv2_v7", "required_worktree"),
    ]
    result = {
        "schema": "skillformer_v0_retry_failed_evidence_inventory_v3",
        "scope": "local_preservation_inventory_only",
        "server_connected": False,
        "real_policy_modified": False,
        "numeric_arrays_opened": False,
        "entries": [inventory(*row) for row in required],
    }
    raw = (json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False)
           + "\n").encode("utf-8")
    OUTPUT.write_bytes(raw)
    print(json.dumps({
        "status": "PASS",
        "output": str(OUTPUT),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "entries": len(result["entries"]),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
