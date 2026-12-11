#!/usr/bin/env python3
"""Merge the per-root history audit grades (plan v7 revision 1, sections 15.3 to 15.6).

Version 2 of merge_history_grades_v1.py (review 041): binds every input to the
expected tool, configs and scans; reads each input once and hashes those bytes;
computes everything before writing; refuses duplicate rows and E2 labels outside
the scope; keeps evidence counts per root.  Run it by file path (``python -I -B
merge_history_grades_v2.py ...``), never from stdin.  Standard library only; it
reads only the audit's own output files and never a project tree or data.

Rules (fixed before R2 is read):
- both grades must cover the same parents with the same role columns, once each;
- per parent: the higher level, E3 subtypes OR'ed, contexts and channels united,
  evidence counts kept per root, U OR'ed;
- joint index test (15.3): an index file judged "upstream" in either root keeps that
  verdict only if its own root's first git commit is strictly earlier than the earlier
  of the two roots' ``earliest_local_token_artifact``; otherwise every parent gets U;
- E2 labels are the union of the label files ("E2" outranks "E2-inferred"); a labelled
  parent is at least E2; every label file needs a basis file that records its SHA-256;
  a label whose name is not a log name stops the merge; labels for real logs outside
  the audited parents are listed in the summary and never graded;
- role tables are recomputed from the merged rows;
- complete = every main-tree control passes and R2's git, walk and panel_classifier pass.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

LEVEL_ORDER = {"E0": 0, "E1": 1, "E2": 2, "E3": 3}
E2_RANK = {"": 0, "E2-inferred": 1, "E2": 2}
ROLE_COLUMNS = ("role", "ex", "mini", "panel", "pilot")
R2_REQUIRED_CONTROLS = ("git", "walk", "panel_classifier")
LOG_NAME = re.compile(r"^[0-9]{4}(\.[0-9]{2}){5}_[A-Za-z0-9-]*veh-[0-9]+$")
FIELDS = ["recording_id", "role", "ex", "mini", "panel", "pilot", "level", "e3_path", "e3_content", "e3_unparsed", "e2", "e2_sources",
          "u_flag", "u_sources", "contexts", "channels", "evidence_files_main", "evidence_files_r2", "evidence_examples"]


class MergeError(RuntimeError):
    """Inputs that cannot be merged under the plan; nothing is written."""


def _rows(data: bytes, name: str) -> dict[str, dict[str, str]]:
    rows: dict[str, dict[str, str]] = {}
    for row in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        if row["recording_id"] in rows:
            raise MergeError(f"{name}: duplicate row for {row['recording_id']}")
        rows[row["recording_id"]] = row
    if not rows:
        raise MergeError(f"{name} has no rows")
    return rows


def _flag(value: str) -> bool:
    return value == "True"


def joint_index_test(main_index: Mapping[str, Any], r2_index: Mapping[str, Any], main_git: Mapping[str, Any],
                     r2_git: Mapping[str, Any]) -> dict[str, Any]:
    """Re-test every "upstream" index file against the earlier of the two roots' first token-named artifact."""
    earliest = [value for value in (main_index.get("earliest_local_token_artifact"), r2_index.get("earliest_local_token_artifact"))
                if value is not None]
    joint = min(earliest) if earliest else None
    failures, kept = [], []
    for root, index, git in (("main", main_index, main_git), ("r2", r2_index, r2_git)):
        for path, decision in sorted(index.get("decisions", {}).items()):
            if decision != "upstream":
                continue
            first = git.get(path, {}).get("first")
            (kept if first is not None and joint is not None and first < joint else failures).append(f"{root}:{path}")
    return {"joint_earliest_local_token_artifact": joint, "upstream_kept": kept, "upstream_failed": failures, "u_all": bool(failures)}


def e2_union(files: Mapping[str, bytes], bases: Mapping[str, bytes], scope: set[str]) -> tuple[dict[str, str], list[str]]:
    """Union of the label files: (labels for parents in scope, parents outside scope).  Names that are not log names stop the merge."""
    if len(files) != len(bases):
        raise MergeError("every E2 label file needs exactly one basis file")
    labels: dict[str, str] = {}
    outside: set[str] = set()
    for (name, data), (basis_name, basis) in zip(sorted(files.items()), sorted(bases.items())):
        recorded = json.loads(basis.decode("utf-8")).get("e2_file_sha256")
        if recorded != hashlib.sha256(data).hexdigest():
            raise MergeError(f"{basis_name} does not record the SHA-256 of {name}")
        for parent, label in json.loads(data.decode("utf-8")).items():
            if label not in ("E2", "E2-inferred"):
                raise MergeError(f"{name}: E2 labels must be E2 or E2-inferred")
            if not LOG_NAME.match(parent):
                raise MergeError(f"{name}: {parent!r} is not a log name")
            if parent not in scope:
                outside.add(parent)  # a real log outside the audited parents: listed, never graded
                continue
            if E2_RANK[label] > E2_RANK[labels.get(parent, "")]:
                labels[parent] = label
    return labels, sorted(outside)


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
        e2_sources = [name for name, value in (("main", a["e2"]), ("r2", b["e2"]), ("labels", e2.get(pid, ""))) if value]
        u_sources = [name for name, value in (("main", _flag(a["u_flag"])), ("r2", _flag(b["u_flag"])), ("joint_index", u_all)) if value]
        examples = [x for x in a["evidence_examples"].split(" | ") if x][:3] + [f"r2:{x}" for x in b["evidence_examples"].split(" | ") if x][:3]
        merged.append({
            "recording_id": pid, **{column: a[column] for column in ROLE_COLUMNS}, "level": level,
            "e3_path": str(_flag(a["e3_path"]) or _flag(b["e3_path"])),
            "e3_content": str(_flag(a["e3_content"]) or _flag(b["e3_content"])),
            "e3_unparsed": str(_flag(a["e3_unparsed"]) or _flag(b["e3_unparsed"])),
            "e2": label, "e2_sources": "|".join(e2_sources), "u_flag": str(bool(u_sources)), "u_sources": "|".join(u_sources),
            "contexts": "|".join(sorted({x for row in (a, b) for x in row["contexts"].split("|") if x})),
            "channels": "|".join(sorted({x for row in (a, b) for x in row["channels"].split("|") if x})),
            "evidence_files_main": a["evidence_files"], "evidence_files_r2": b["evidence_files"],
            "evidence_examples": " | ".join(examples),
        })
    return merged


def completeness(main_controls: Mapping[str, Any], r2_controls: Mapping[str, Any]) -> dict[str, Any]:
    main_failed = sorted(name for name, item in main_controls.items() if isinstance(item, dict) and not item.get("pass"))
    r2_failed = sorted(name for name in R2_REQUIRED_CONTROLS if not r2_controls.get(name, {}).get("pass"))
    r2_not_used = sorted(name for name, item in r2_controls.items()
                         if isinstance(item, dict) and name not in R2_REQUIRED_CONTROLS and not item.get("pass"))
    return {"main_failed": main_failed, "r2_required_failed": r2_failed, "r2_failed_not_used": r2_not_used,
            "complete": not main_failed and not r2_failed}


def _check_binding(root: str, grade_summary: Mapping[str, Any], scan_summary: Mapping[str, Any], scan_summary_sha: str,
                   config_sha: str, tool_sha: str) -> None:
    provenance = grade_summary.get("provenance", {})
    checks = {
        "grade config": provenance.get("config_sha256") == config_sha,
        "grade tool": provenance.get("tool_sha256") == tool_sha,
        "grade bound to this scan": provenance.get("scan_summary_sha256") == scan_summary_sha,
        "scan config": scan_summary.get("provenance", {}).get("config_sha256") == config_sha,
        "scan tool": scan_summary.get("tool_sha256") == tool_sha,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise MergeError(f"{root}: inputs do not belong together ({', '.join(failed)})")


def run(main_grade: Path, r2_grade: Path, main_scan: Path, r2_scan: Path, *, main_config_sha256: str, r2_config_sha256: str,
        tool_sha256: str, e2_files: Sequence[Path], e2_bases: Sequence[Path], out_dir: Path) -> dict[str, Any]:
    if main_grade.resolve() == r2_grade.resolve() or main_scan.resolve() == r2_scan.resolve():
        raise MergeError("main and R2 inputs must be different directories")
    if main_config_sha256 == r2_config_sha256:
        raise MergeError("main and R2 configs must differ")
    here = globals().get("__file__") or ""
    if here == "<stdin>" or not Path(here).is_file():
        raise MergeError("run this script by file path, not from stdin")
    paths = {}
    for root, grade, scan in (("main", main_grade, main_scan), ("r2", r2_grade, r2_scan)):
        for name in ("parent_exposure.csv", "index_channel.json", "controls.json", "grade_summary.json"):
            paths[f"{root}_grade/{name}"] = grade / name
        for name in ("git_paths.json", "scan_summary.json"):
            paths[f"{root}_scan/{name}"] = scan / name
    for index, path in enumerate(e2_files):
        paths[f"e2_labels/{index}"] = path
    for index, path in enumerate(e2_bases):
        paths[f"e2_basis/{index}"] = path
    data = {}
    for name, path in paths.items():
        if not path.is_file():
            raise MergeError(f"missing input {name}: {path}")
        data[name] = path.read_bytes()  # read once; parsed and hashed from these bytes
    sha = {name: hashlib.sha256(blob).hexdigest() for name, blob in data.items()}
    js = {name: json.loads(blob.decode("utf-8")) for name, blob in data.items() if name.endswith(".json") and "/" in name and not name.startswith("e2_")}
    for root, config_sha in (("main", main_config_sha256), ("r2", r2_config_sha256)):
        _check_binding(root, js[f"{root}_grade/grade_summary.json"], js[f"{root}_scan/scan_summary.json"], sha[f"{root}_scan/scan_summary.json"],
                       config_sha, tool_sha256)
    main_rows = _rows(data["main_grade/parent_exposure.csv"], "main parent_exposure.csv")
    r2_rows = _rows(data["r2_grade/parent_exposure.csv"], "r2 parent_exposure.csv")
    labels, labels_outside = e2_union({k: v for k, v in data.items() if k.startswith("e2_labels/")}, {k: v for k, v in data.items() if k.startswith("e2_basis/")},
                      set(main_rows))
    joint = joint_index_test(js["main_grade/index_channel.json"], js["r2_grade/index_channel.json"],
                             js["main_scan/git_paths.json"].get("paths", {}), js["r2_scan/git_paths.json"].get("paths", {}))
    rows = merge_rows(main_rows, r2_rows, labels, joint["u_all"])
    status = completeness(js["main_grade/controls.json"], js["r2_grade/controls.json"])
    by_role: dict[str, dict[str, int]] = {}
    for row in rows:
        key = row["level"] + ("+U" if row["u_flag"] == "True" else "")
        cell = by_role.setdefault(row["role"], {})
        cell[key] = cell.get(key, 0) + 1
    per_root = {}
    for root in ("main", "r2"):
        grade_summary, index = js[f"{root}_grade/grade_summary.json"], js[f"{root}_grade/index_channel.json"]
        decisions: dict[str, int] = {}
        for decision in index.get("decisions", {}).values():
            decisions[decision] = decisions.get(decision, 0) + 1
        per_root[root] = {"by_role": grade_summary.get("by_role"), "audit_complete": grade_summary.get("audit_complete"),
                          "structural_bound_files": grade_summary.get("structural_bound_files", []),
                          "disclosed_limitations": grade_summary.get("disclosed_limitations", []),
                          "cache_order_reproduces_pilot": index.get("cache_order_reproduces_pilot"), "index_decisions": decisions}
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    summary = {"schema": "skillformer_history_audit_merge_v2", "by_role": by_role, "audit_complete": status["complete"],
               "completeness": status, "joint_index_test": joint, "parents": len(rows), "per_root": per_root,
               "e2_labels_outside_scope": labels_outside,
               "expected": {"main_config_sha256": main_config_sha256, "r2_config_sha256": r2_config_sha256, "tool_sha256": tool_sha256},
               "inputs": {name: {"path": str(paths[name]), "sha256": sha[name]} for name in sorted(paths)},
               "merge_script_sha256": hashlib.sha256(Path(here).read_bytes()).hexdigest()}
    out_dir.mkdir(parents=True, exist_ok=False)  # only after everything is computed
    (out_dir / "merged_parent_exposure.csv").write_bytes(buffer.getvalue().encode("utf-8", "backslashreplace"))
    (out_dir / "merged_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    return summary


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for name in ("--main-grade", "--r2-grade", "--main-scan", "--r2-scan", "--out"):
        parser.add_argument(name, type=Path, required=True)
    for name in ("--main-config-sha256", "--r2-config-sha256", "--tool-sha256"):
        parser.add_argument(name, required=True)
    parser.add_argument("--e2-file", type=Path, action="append", default=[])
    parser.add_argument("--e2-basis", type=Path, action="append", default=[])
    args = parser.parse_args(argv)
    summary = run(args.main_grade, args.r2_grade, args.main_scan, args.r2_scan, main_config_sha256=args.main_config_sha256,
                  r2_config_sha256=args.r2_config_sha256, tool_sha256=args.tool_sha256, e2_files=args.e2_file, e2_bases=args.e2_basis,
                  out_dir=args.out)
    print(json.dumps({k: summary[k] for k in ("audit_complete", "by_role", "completeness", "joint_index_test", "parents")}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, MergeError) as exc:
        print(f"BLOCKED: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
