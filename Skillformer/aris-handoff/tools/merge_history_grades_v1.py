#!/usr/bin/env python3
"""Merge the per-root history audit grades (plan v7 revision 1, sections 15.3 to 15.6).

Reads the main-tree and R2 grade and scan outputs of ``history_audit_v1.py`` and
writes ``merged_parent_exposure.csv`` and ``merged_summary.json``.  Deterministic,
standard library only, local files only; it never reads a project tree or data.

Rules (fixed before R2 is read):
- the two grades must cover the same parents with the same role columns;
- per parent: the higher level, E3 subtypes OR'ed, contexts and channels united,
  evidence counts added, U OR'ed;
- joint index test (15.3): an index file judged "upstream" in either root keeps that
  verdict only if its own root's first git commit is strictly earlier than the earlier
  of the two roots' ``earliest_local_token_artifact``; otherwise every parent gets U;
- E2 labels are the union of the label files ("E2" outranks "E2-inferred"); a labelled
  parent is at least E2;
- role tables are recomputed from the merged rows;
- complete = every main-tree control passes and R2's git, walk and panel_classifier pass.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

LEVEL_ORDER = {"E0": 0, "E1": 1, "E2": 2, "E3": 3}
E2_RANK = {"": 0, "E2-inferred": 1, "E2": 2}
ROLE_COLUMNS = ("role", "ex", "mini", "panel", "pilot")
R2_REQUIRED_CONTROLS = ("git", "walk", "panel_classifier")
FIELDS = ["recording_id", "role", "ex", "mini", "panel", "pilot", "level", "e3_path", "e3_content", "e3_unparsed", "e2", "u_flag",
          "contexts", "channels", "evidence_files", "evidence_examples", "roots"]


class MergeError(RuntimeError):
    """Inputs that cannot be merged under the plan; nothing is written."""


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_rows(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8") as stream:
        rows = {row["recording_id"]: row for row in csv.DictReader(stream)}
    if not rows:
        raise MergeError(f"{path} has no rows")
    return rows


def _flag(value: str) -> bool:
    return value == "True"


def joint_index_test(main_index: Mapping[str, Any], r2_index: Mapping[str, Any], main_git: Mapping[str, Any],
                     r2_git: Mapping[str, Any]) -> dict[str, Any]:
    """Re-test every "upstream" index file against the earlier of the two roots' first token-named artifact."""
    earliest = [value for value in (main_index.get("earliest_local_token_artifact"), r2_index.get("earliest_local_token_artifact"))
                if value is not None]
    joint = min(earliest) if earliest else None
    failures = []
    kept = []
    for root, index, git in (("main", main_index, main_git), ("r2", r2_index, r2_git)):
        for path, decision in sorted(index.get("decisions", {}).items()):
            if decision != "upstream":
                continue
            first = git.get(path, {}).get("first")
            if first is not None and joint is not None and first < joint:
                kept.append(f"{root}:{path}")
            else:
                failures.append(f"{root}:{path}")
    return {"joint_earliest_local_token_artifact": joint, "upstream_kept": kept, "upstream_failed": failures, "u_all": bool(failures)}


def load_e2(paths: Sequence[Path]) -> dict[str, str]:
    labels: dict[str, str] = {}
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        for parent, label in data.items():
            if label not in ("E2", "E2-inferred"):
                raise MergeError(f"{path}: E2 labels must be E2 or E2-inferred")
            if E2_RANK[label] > E2_RANK[labels.get(parent, "")]:
                labels[parent] = label
    return labels


def merge_rows(main: Mapping[str, Mapping[str, str]], r2: Mapping[str, Mapping[str, str]], e2: Mapping[str, str],
               u_all: bool) -> list[dict[str, str]]:
    if set(main) != set(r2):
        raise MergeError("the two grades cover different parents")
    merged = []
    for pid in sorted(main):
        a, b = main[pid], r2[pid]
        if any(a[column] != b[column] for column in ROLE_COLUMNS):
            raise MergeError(f"role columns differ for {pid}")
        level = max(a["level"], b["level"], key=LEVEL_ORDER.__getitem__)
        label = max(a["e2"], b["e2"], e2.get(pid, ""), key=E2_RANK.__getitem__)
        if label and LEVEL_ORDER[level] < LEVEL_ORDER["E2"]:
            level = "E2"
        roots = [name for name, row in (("main", a), ("r2", b)) if int(row["evidence_files"]) > 0]
        examples = [x for x in a["evidence_examples"].split(" | ") if x][:3] + [f"r2:{x}" for x in b["evidence_examples"].split(" | ") if x][:3]
        merged.append({
            "recording_id": pid, **{column: a[column] for column in ROLE_COLUMNS}, "level": level,
            "e3_path": str(_flag(a["e3_path"]) or _flag(b["e3_path"])),
            "e3_content": str(_flag(a["e3_content"]) or _flag(b["e3_content"])),
            "e3_unparsed": str(_flag(a["e3_unparsed"]) or _flag(b["e3_unparsed"])),
            "e2": label, "u_flag": str(_flag(a["u_flag"]) or _flag(b["u_flag"]) or u_all),
            "contexts": "|".join(sorted({x for row in (a, b) for x in row["contexts"].split("|") if x})),
            "channels": "|".join(sorted({x for row in (a, b) for x in row["channels"].split("|") if x})),
            "evidence_files": str(int(a["evidence_files"]) + int(b["evidence_files"])),
            "evidence_examples": " | ".join(examples), "roots": "|".join(roots),
        })
    return merged


def completeness(main_controls: Mapping[str, Any], r2_controls: Mapping[str, Any]) -> dict[str, Any]:
    main_failed = sorted(name for name, item in main_controls.items() if isinstance(item, dict) and not item.get("pass"))
    r2_failed = sorted(name for name in R2_REQUIRED_CONTROLS if not r2_controls.get(name, {}).get("pass"))
    r2_not_used = sorted(name for name, item in r2_controls.items()
                         if isinstance(item, dict) and name not in R2_REQUIRED_CONTROLS and not item.get("pass"))
    return {"main_failed": main_failed, "r2_required_failed": r2_failed, "r2_failed_not_used": r2_not_used,
            "complete": not main_failed and not r2_failed}


def run(main_grade: Path, r2_grade: Path, main_scan: Path, r2_scan: Path, e2_files: Sequence[Path], out_dir: Path) -> dict[str, Any]:
    inputs = {
        "main_parent_exposure": main_grade / "parent_exposure.csv", "r2_parent_exposure": r2_grade / "parent_exposure.csv",
        "main_index_channel": main_grade / "index_channel.json", "r2_index_channel": r2_grade / "index_channel.json",
        "main_controls": main_grade / "controls.json", "r2_controls": r2_grade / "controls.json",
        "main_git_paths": main_scan / "git_paths.json", "r2_git_paths": r2_scan / "git_paths.json",
    }
    for index, path in enumerate(e2_files):
        inputs[f"e2_labels_{index}"] = path
    for name, path in inputs.items():
        if not path.is_file():
            raise MergeError(f"missing input {name}: {path}")
    load = lambda name: json.loads(inputs[name].read_text(encoding="utf-8"))  # noqa: E731
    joint = joint_index_test(load("main_index_channel"), load("r2_index_channel"), load("main_git_paths").get("paths", {}),
                             load("r2_git_paths").get("paths", {}))
    rows = merge_rows(_read_rows(inputs["main_parent_exposure"]), _read_rows(inputs["r2_parent_exposure"]), load_e2(e2_files), joint["u_all"])
    status = completeness(load("main_controls"), load("r2_controls"))
    by_role: dict[str, dict[str, int]] = {}
    for row in rows:
        key = row["level"] + ("+U" if row["u_flag"] == "True" else "")
        cell = by_role.setdefault(row["role"], {})
        cell[key] = cell.get(key, 0) + 1
    out_dir.mkdir(parents=True, exist_ok=False)
    with (out_dir / "merged_parent_exposure.csv").open("w", encoding="utf-8", errors="backslashreplace", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary = {"schema": "skillformer_history_audit_merge_v1", "by_role": by_role, "audit_complete": status["complete"],
               "completeness": status, "joint_index_test": joint, "parents": len(rows),
               "inputs_sha256": {name: _sha(path) for name, path in inputs.items()},
               "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (out_dir / "merged_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    return summary


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--main-grade", type=Path, required=True)
    parser.add_argument("--r2-grade", type=Path, required=True)
    parser.add_argument("--main-scan", type=Path, required=True)
    parser.add_argument("--r2-scan", type=Path, required=True)
    parser.add_argument("--e2-file", type=Path, action="append", default=[])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    summary = run(args.main_grade, args.r2_grade, args.main_scan, args.r2_scan, args.e2_file, args.out)
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, MergeError) as exc:
        print(f"BLOCKED: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
