"""Audit parent and permitted child-agent local work from actual Codex tool items."""

import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from amendment01.common import digest, load, require, write_once


DELETION = re.compile(r"(?:^|[\n;&|])\s*(?:&\s+)?(?:rm|rmdir|Remove-Item|unlink|del)\s", re.I)
REMOTE = re.compile(r"(?:^|[\n;&|])\s*(?:&\s+)?(?:ssh|scp|sftp)(?:\.exe)?\s|ssh_log[.]py", re.I)


def audit(path):
    value = load(path)
    items = value.get("items")
    if items is None:
        items = [row for turn in value["turns"] for row in turn["items"]]
    result = {"source": str(path.relative_to(ROOT)), "sha256": digest(path), "commands": 0,
              "file_changes": 0, "remote_matches": [], "delete_matches": [], "outside_writes": []}
    for row in items:
        if row["type"] == "commandExecution":
            result["commands"] += 1
            if DELETION.search(row["command"]):
                result["delete_matches"].append(row["id"])
            if REMOTE.search(row["command"]):
                result["remote_matches"].append(row["id"])
        elif row["type"] == "fileChange":
            for change in row["changes"]:
                result["file_changes"] += 1
                if change["kind"] == "delete":
                    result["delete_matches"].append(row["id"])
                path = Path(change["path"]).resolve()
                if not path.is_relative_to(ROOT):
                    result["outside_writes"].append(str(path))
    require(not any(result[k] for k in ("remote_matches", "delete_matches", "outside_writes")),
            "scope projection contains an unapproved operation")
    print("SCOPE_PROJECTION", json.dumps(result, sort_keys=True))
    return result


def main():
    paths = [ROOT / "records" / name for name in ("scope_operations.json", "amendment_statistics_scope.json",
                                                 "amendment_same_arm_scope.json")]
    summaries = [audit(path) for path in paths]
    lock = load(ROOT / "IMPLEMENTATION_LOCK_r2.json")
    for row in lock["original_sources"]:
        require(digest(ROOT.parents[1] / row["path"]) == row["sha256"], "original source differs after acceptance")
    for name, sha in lock["implementation_files"].items():
        require(digest(ROOT / "amendment01" / name) == sha, "candidate implementation changed after acceptance")
    result = {"status": "PASS", "projections": summaries, "original_source_matches": len(lock["original_sources"]),
              "runtime_source_matches": len(lock["implementation_files"]),
              "indirect_writes": "Synthetic test subprocess writes are covered by saved argv, source pins, results and the delivery manifest.",
              "after_snapshot": "Local audit, document drafts, claims receipts and SHA manifest."}
    write_once(ROOT / "records/SCOPE_AUDIT.json", result)
    print("SCOPE_AUDIT_PASS", sum(r["commands"] for r in summaries), sum(r["file_changes"] for r in summaries))


if __name__ == "__main__":
    main()
