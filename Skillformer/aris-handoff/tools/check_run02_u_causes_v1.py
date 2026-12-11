#!/usr/bin/env python3
"""Check run02 contract section 7 C1-C4 using the frozen audit functions.

Only explicit, SHA-verified inputs are read. No project tree or dataset is
opened. C1 corrections that change a recorded U verdict fail C4; no corrected
grade is substituted for the recorded evidence. C3 counts unique (kind, value)
pairs per container. All outputs are computed before the output directory exists.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
import types
from pathlib import Path

TOOL_SHA256 = "f6e6b32e44f341fe06aebdc035bbe04c05bb25c4f7aa3183e880855fcb68ae09"
ROOT_INPUTS = ("hits", "containers", "token_map", "summary", "index", "orders", "parents", "controls")
LABELS = ("script", "tool", "contract", "merged_summary", "merged_parents") + tuple(
    root + "_" + name for root in ("main", "r2") for name in ROOT_INPUTS)


class CheckError(RuntimeError):
    """A contract gate failed; no output is written."""


class MemoryPath:
    """Adapt already verified bytes to the reviewed load_token_map interface."""

    def __init__(self, data):
        self.data = data

    def exists(self):
        return True

    def open(self, encoding="utf-8"):
        return io.StringIO(self.data.decode(encoding))


def csv_rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def parent_rows(data):
    rows = csv_rows(data)
    result = {row["recording_id"]: row for row in rows}
    # C4 requires a unique comparison for every parent.
    if len(result) != len(rows) or not rows:
        raise CheckError("C4: missing or duplicate parent rows")
    return result


def flag(value):
    # C2/C4 compare actual booleans, never truthiness of a CSV string.
    if value not in ("True", "False"):
        raise CheckError("C2/C4: invalid boolean")
    return value == "True"


def read_inputs(entries):
    paths, data, hashes = {}, {}, {}
    for label, name, expected in entries:
        # Section 7.3: every input is explicit, read once and checked immediately.
        if label not in LABELS or label in paths:
            raise CheckError("unknown or repeated input label")
        path = Path(name)
        blob = path.read_bytes()
        actual = hashlib.sha256(blob).hexdigest()
        if actual != expected.lower():
            raise CheckError("input SHA mismatch: " + label)
        paths[label], data[label], hashes[label] = path, blob, actual
    if set(paths) != set(LABELS):
        raise CheckError("all 21 explicit inputs are required")
    if paths["script"].resolve() != Path(__file__).resolve():
        raise CheckError("script input is not the running checker")
    if hashes["tool"] != TOOL_SHA256:
        raise CheckError("the reviewed tool SHA is required")
    return paths, data, hashes


def import_reviewed(data, path):
    # Section 7.3: execute only the already verified bytes, without a second read.
    module = types.ModuleType("_run02_reviewed_history")
    module.__file__ = str(path)
    sys.modules[module.__name__] = module
    try:
        exec(compile(data, str(path), "exec"), module.__dict__)
    finally:
        del sys.modules[module.__name__]
    return module.load_token_map, module.resolve, module.candidate_set, module.grade


def check_root(root, data, functions):
    load_token_map, resolve, candidate_set, grade = functions
    blob = lambda name: data[root + "_" + name]
    summary = json.loads(blob("summary"))
    index = json.loads(blob("index"))
    orders = json.loads(blob("orders"))
    controls = json.loads(blob("controls"))
    parents = parent_rows(blob("parents"))
    in_scope = set(parents)
    mini = {pid for pid, row in parents.items() if flag(row["mini"])}
    hits = [json.loads(line) for line in blob("hits").decode("utf-8").splitlines() if line]
    containers = csv_rows(blob("containers"))
    token_map = load_token_map(MemoryPath(blob("token_map")))
    effective = summary["mini_proven_containers_effective"]
    proven = list(effective["static"])
    c1_checks = []
    for item in sorted(effective["conditional"], key=lambda value: value["container"]):
        # C1 applies the extra count gate to containers the tool originally proved.
        if not item["proven"]:
            continue
        container = item["container"]
        matches = [row for row in containers if row["path"] == container]
        counts = re.findall(r"nested_compressed_pickles:(\d+)(?!\d)",
                            matches[0].get("scan_status", "")) if len(matches) == 1 else []
        nested = int(counts[0]) if len(counts) == 1 else None
        count_ok = nested is not None and item["rows"] == nested
        # C1 main-cache gate: 265 rows and the existing cache control must pass.
        main_cache = root == "main" and container == index["cache_path"]
        control_ok = not main_cache or (item["rows"] == 265 and controls["cache_channel"]["pass"] is True)
        accepted = count_ok and control_ok
        if accepted:
            proven.append(container)
        c1_checks.append({"root": root, "container": container, "previously_proven": True,
                          "effective_proven": accepted, "rows": item["rows"], "nested_rows": nested,
                          "row_count_matches": count_ok, "main_cache_control_pass": control_ok})
    # C4: serialized index_channel omits order; restore it from the explicit scan input.
    index = dict(index, order=orders.get(index["cache_path"], []))
    computed = grade(hits, list(parents.values()), token_map=token_map, mini=mini,
                     proven=proven, index_info=index)
    for pid in sorted(parents):
        expected = parents[pid]
        causes = {cause for cause in expected["u_causes"].split("|") if cause}
        # C2/C4: verify each root's U flag and reasons before using its union.
        if computed[pid]["u_flag"] != flag(expected["u_flag"]) or computed[pid]["u_causes"] != causes:
            raise CheckError("C4: recomputed U differs for " + root + ":" + pid)
    unmapped = {}
    for hit in hits:
        # C3 uses the reviewed resolve() predicate, including parent_of().
        if (hit["kind"] in ("tok16", "tok12") and hit.get("id_field")
                and hit["context"] != "self" and resolve(hit, token_map) is None):
            unmapped.setdefault(hit["path"], set()).add((hit["kind"], hit["value"]))
    c3_rows = []
    for container, identifiers in sorted(unmapped.items()):
        # C3 candidates use the C1-corrected list and the reviewed candidate_set().
        candidates = candidate_set(container, in_scope, mini, proven)
        is_mini = candidates == (in_scope & mini) and candidates != in_scope
        c3_rows.append({"root": root, "container": container, "unmapped_id_count": len(identifiers),
                        "candidate_set": "mini" if is_mini else "all_scope", "candidate_count": len(candidates)})
    return parents, computed, c1_checks, c3_rows


def csv_output(fields, rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def run(entries, out_dir):
    # Section 7.3: never overwrite an output or write before every gate has passed.
    if out_dir.exists():
        raise CheckError("output directory already exists")
    paths, data, hashes = read_inputs(entries)
    functions = import_reviewed(data["tool"], paths["tool"])
    main_parents, main_u, main_c1, main_c3 = check_root("main", data, functions)
    r2_parents, r2_u, r2_c1, r2_c3 = check_root("r2", data, functions)
    merged = parent_rows(data["merged_parents"])
    merged_summary = json.loads(data["merged_summary"])
    # C2/C4: compare the same parent scope, role and mini identities.
    if set(main_parents) != set(r2_parents) or set(merged) != set(main_parents):
        raise CheckError("C2: parent scopes differ")
    joint = merged_summary["joint_index_test"]["u_all"]
    if type(joint) is not bool:
        raise CheckError("C2: joint_index u_all must be a boolean")
    c2_rows, u_by_cause = [], {}
    for pid in sorted(merged):
        a, b, m = main_parents[pid], r2_parents[pid], merged[pid]
        if any(a[column] != b[column] or a[column] != m[column] for column in ("role", "mini")):
            raise CheckError("C2: parent identities differ")
        # C2: the union includes joint_index exactly when the joint test sets U.
        causes = main_u[pid]["u_causes"] | r2_u[pid]["u_causes"] | ({"joint_index"} if joint else set())
        if flag(m["u_flag"]) != bool(causes):
            raise CheckError("C2: merged U differs for " + pid)
        for cause in sorted(causes):
            counts = u_by_cause.setdefault(m["role"], {})
            counts[cause] = counts.get(cause, 0) + 1
        c2_rows.append({"recording_id": pid, "role": m["role"], "u_flag": str(bool(causes)),
                        "u_causes": "|".join(sorted(causes))})
    c1 = main_c1 + r2_c1
    summary = {"schema": "skillformer_run02_u_causes_check_v1", "scope_size": len(merged),
               "script_sha256": hashes["script"],
               "contract": {"filename": paths["contract"].name, "sha256": hashes["contract"]},
               "inputs": {name: {"path": str(paths[name]), "sha256": hashes[name]} for name in sorted(paths)},
               "c1_checks": c1, "c4_all_parent_u_match": True, "c2_all_merged_u_match": True,
               "audit_complete": merged_summary["audit_complete"] and all(row["effective_proven"] for row in c1),
               "u_by_cause": u_by_cause, "unmapped_count_unit": "unique (kind,value) per root/container"}
    # C1-C4 outputs contain audit counts and identifiers, never source metric values.
    outputs = {"check_summary.json": (json.dumps(summary, indent=2, sort_keys=True) + "\n").encode("utf-8"),
               "merged_u_causes.csv": csv_output(("recording_id", "role", "u_flag", "u_causes"), c2_rows),
               "unmapped_id_containers.csv": csv_output(
                   ("root", "container", "unmapped_id_count", "candidate_set", "candidate_count"),
                   main_c3 + r2_c3)}
    out_dir.mkdir(parents=True, exist_ok=False)
    for name, payload in sorted(outputs.items()):
        (out_dir / name).write_bytes(payload)
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--input", nargs=3, action="append", required=True, metavar=("LABEL", "PATH", "SHA256"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        run(args.input, args.out)
    except (CheckError, OSError, ValueError, KeyError, TypeError) as exc:
        print("BLOCKED: " + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
