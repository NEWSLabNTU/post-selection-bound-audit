#!/usr/bin/env python3
"""Synthetic CLI tests for RUN02 contract C1-C4 and handoff section 7.

Expected U flags and causes are written explicitly, never obtained from grade().
All audit inputs are synthetic temporary files; only the checker and reviewed
tool source are read from this project. Run by file path with Python 3.9+.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PARENT_FIELDS = ("recording_id", "role", "mini", "u_flag", "u_causes")
CONTAINER_FIELDS = ("path", "scan_status", "parse_failed", "structural_bound")
TOKEN_FIELDS = ("kind", "value", "status", "parent", "tables")
KNOWN = "1111111111111111"
UNKNOWN = "eeeeeeeeeeeeeeee"


def hit(path, value=UNKNOWN, kind="tok16", context="struct_metric", id_field=True):
    return {"path": path, "value": value, "kind": kind, "context": context,
            "id_field": id_field, "channel": "pickle"}


class CheckerTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="run02_checker_synthetic_")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.checker = Path(__file__).with_name("check_run02_u_causes_v1.py").resolve()
        self.tool = Path(__file__).with_name("history_audit_v2.py").resolve()
        self.paths = {"script": self.checker, "tool": self.tool,
                      "contract": self.root / "synthetic_contract.md"}
        self.paths["contract"].write_bytes(b"Synthetic RUN02 C1-C4 contract fixture.\n")
        self.js, self.rows, self.hits = {}, {}, {}
        for name in ("main", "r2"):
            cache, count = ("cache.pkl", 265) if name == "main" else ("r2_cache.pkl", 2)
            self.js[name + "_summary"] = {
                "audit_complete": True,
                "mini_proven_containers_effective": {
                    "static": [], "conditional": [{"container": cache, "rows": count,
                        "rows_linked_to_mini_through_lidar_pc": count,
                        "read_completely": True, "proven": True}]}}
            self.js[name + "_index"] = {"cache_path": cache, "decisions": {}}
            self.js[name + "_orders"] = {cache: [KNOWN] * count}
            self.js[name + "_controls"] = {"cache_channel": {"pass": True}, "complete": True}
            self.rows[name + "_containers"] = [{"path": cache,
                "scan_status": "nested_compressed_pickles:" + str(count),
                "parse_failed": "False", "structural_bound": "False"}]
            self.rows[name + "_token_map"] = [{"kind": "tok16", "value": KNOWN,
                "status": "mapped", "parent": "p000", "tables": "lidar_pc"}]
            self.rows[name + "_parents"] = self.parents()
            self.hits[name + "_hits"] = []
        self.js["merged_summary"] = {"audit_complete": True, "joint_index_test": {"u_all": False}}
        self.rows["merged_parents"] = self.parents()

    @staticmethod
    def parents():
        return [{"recording_id": "p%03d" % i, "role": "EXCLUDED" if i == 0 else "B",
                 "mini": str(i == 0), "u_flag": "False", "u_causes": ""}
                for i in range(606)]

    def set_causes(self, label, causes, mini_only=False):
        for row in self.rows[label]:
            value = causes if not mini_only or row["mini"] == "True" else ""
            row["u_causes"], row["u_flag"] = value, str(bool(value))

    def write_inputs(self):
        for name, value in self.js.items():
            self.paths[name] = self.root / (name + ".json")
            self.paths[name].write_bytes(json.dumps(value, sort_keys=True).encode("utf-8"))
        for name, rows in self.rows.items():
            fields = CONTAINER_FIELDS if name.endswith("containers") else (
                TOKEN_FIELDS if name.endswith("token_map") else PARENT_FIELDS)
            buffer = io.StringIO()
            writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            self.paths[name] = self.root / (name + ".csv")
            self.paths[name].write_bytes(buffer.getvalue().encode("utf-8"))
        for name, hits in self.hits.items():
            self.paths[name] = self.root / (name + ".jsonl")
            self.paths[name].write_bytes("".join(json.dumps(h, sort_keys=True) + "\n"
                                                for h in hits).encode("utf-8"))

    def invoke(self, out=None, bad_hash=None):
        self.write_inputs()
        out = self.root / "out" if out is None else out
        command = [sys.executable, "-I", "-B"]
        if sys.platform != "win32":
            command.append("-S")
        command.append(str(self.checker))
        for label, path in sorted(self.paths.items()):
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            command.extend(("--input", label, str(path), "0" * 64 if label == bad_hash else digest))
        command.extend(("--out", str(out)))
        result = subprocess.run(command, capture_output=True, text=True, timeout=30,
                                encoding="utf-8", errors="replace")
        return result, out

    def succeeds(self, out=None):
        result, out = self.invoke(out)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads((out / "check_summary.json").read_text(encoding="utf-8")), out

    def fails(self, **kwargs):
        result, out = self.invoke(**kwargs)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse(out.exists(), "fail-closed must leave no output directory")

    @staticmethod
    def csv_rows(path):
        with path.open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream))

    def test_c1_complete_caches_pass(self):
        summary, out = self.succeeds()
        self.assertTrue(summary["audit_complete"])
        self.assertEqual(summary["scope_size"], 606)
        self.assertEqual(len(summary["c1_checks"]), 2)
        self.assertTrue(all(row["effective_proven"] for row in summary["c1_checks"]))
        self.assertEqual(self.csv_rows(out / "unmapped_id_containers.csv"), [])

    def test_c1_missing_row_downgrades_without_u_change(self):
        self.rows["main_containers"][0]["scan_status"] = "nested_compressed_pickles:266"
        summary, _ = self.succeeds()
        self.assertFalse(summary["audit_complete"])
        check = next(row for row in summary["c1_checks"] if row["root"] == "main")
        self.assertFalse(check["effective_proven"])

    def test_c1_downgrade_that_changes_u_stops(self):
        self.hits["main_hits"] = [hit("cache.pkl")]
        self.set_causes("main_parents", "unmapped_id_token", mini_only=True)
        self.set_causes("merged_parents", "unmapped_id_token", mini_only=True)
        self.rows["main_containers"][0]["scan_status"] = "nested_compressed_pickles:266"
        self.fails()

    def test_c1_main_cache_requires_265_rows(self):
        self.js["main_summary"]["mini_proven_containers_effective"]["conditional"][0]["rows"] = 264
        self.rows["main_containers"][0]["scan_status"] = "nested_compressed_pickles:264"
        summary, _ = self.succeeds()
        self.assertFalse(summary["audit_complete"])

    def test_c1_main_cache_control_failure_is_incomplete(self):
        self.js["main_controls"]["cache_channel"]["pass"] = False
        summary, _ = self.succeeds()
        self.assertFalse(summary["audit_complete"])

    def test_c1_missing_count_is_unproven(self):
        self.rows["r2_containers"][0]["scan_status"] = "pickle_complete"
        summary, _ = self.succeeds()
        self.assertFalse(summary["audit_complete"])

    def test_c2_joint_index_adds_reason_for_all_parents(self):
        self.js["merged_summary"]["joint_index_test"]["u_all"] = True
        self.set_causes("merged_parents", "joint_index")
        summary, out = self.succeeds()
        rows = self.csv_rows(out / "merged_u_causes.csv")
        self.assertEqual(len(rows), 606)
        self.assertTrue(all(row["u_causes"] == "joint_index" for row in rows))
        self.assertEqual(summary["u_by_cause"], {"B": {"joint_index": 605}, "EXCLUDED": {"joint_index": 1}})

    def test_c2_joint_index_flag_disagreement_stops(self):
        self.js["merged_summary"]["joint_index_test"]["u_all"] = True
        self.fails()

    def test_c2_merged_flag_disagreement_stops(self):
        self.hits["r2_hits"] = [hit("outside.json")]
        self.set_causes("r2_parents", "unmapped_id_token")
        self.fails()

    def test_c4_wrong_root_cause_cannot_hide_behind_true_flag(self):
        self.hits["main_hits"] = [hit("outside.json")]
        self.set_causes("main_parents", "index_list_unproven")
        self.set_causes("merged_parents", "index_list_unproven")
        self.fails()

    def test_c3_candidates_counts_and_exclusions(self):
        self.js["main_summary"]["mini_proven_containers_effective"]["static"] = ["mini/"]
        self.hits["main_hits"] = [hit("mini/a.json"), hit("outside.json"), hit("outside.json"),
            hit("outside.json", "eeeeeeeeeeee", "tok12"), hit("known.json", KNOWN),
            hit("not_id.json", id_field=False), hit("self.json", context="self")]
        self.set_causes("main_parents", "unmapped_id_token")
        self.set_causes("merged_parents", "unmapped_id_token")
        _, out = self.succeeds()
        rows = {row["container"]: row for row in self.csv_rows(out / "unmapped_id_containers.csv")}
        self.assertEqual(set(rows), {"mini/a.json", "outside.json"})
        self.assertEqual((rows["mini/a.json"]["candidate_set"], rows["mini/a.json"]["candidate_count"]), ("mini", "1"))
        self.assertEqual((rows["outside.json"]["candidate_set"], rows["outside.json"]["candidate_count"]), ("all_scope", "606"))
        self.assertEqual(rows["outside.json"]["unmapped_id_count"], "2")

    def test_c3_mapped_status_without_parent_is_unresolved(self):
        self.rows["main_token_map"].append({"kind": "tok16", "value": UNKNOWN,
                                            "status": "mapped", "parent": "", "tables": "track"})
        self.hits["main_hits"] = [hit("outside.json")]
        self.set_causes("main_parents", "unmapped_id_token")
        self.set_causes("merged_parents", "unmapped_id_token")
        _, out = self.succeeds()
        self.assertEqual(self.csv_rows(out / "unmapped_id_containers.csv")[0]["unmapped_id_count"], "1")

    def test_c4_restores_cache_order_for_index_grade(self):
        self.hits["main_hits"] = [hit("demo_index0", "0", "index", "media_path", False)]
        self.js["main_index"]["decisions"] = {"demo_index0": "cache_mapped"}
        self.set_causes("main_parents", "index_cache_candidates", mini_only=True)
        self.set_causes("merged_parents", "index_cache_candidates", mini_only=True)
        _, out = self.succeeds()
        rows = self.csv_rows(out / "merged_u_causes.csv")
        self.assertEqual(rows[0]["u_causes"], "index_cache_candidates")
        self.assertTrue(all(row["u_flag"] == "False" for row in rows[1:]))

    def test_c4_input_hash_mismatch_writes_nothing(self):
        self.fails(bad_hash="main_hits")

    def test_c4_tool_hash_mismatch_writes_nothing(self):
        self.fails(bad_hash="tool")

    def test_c4_existing_output_is_preserved(self):
        out = self.root / "existing"
        out.mkdir()
        marker = out / "marker.txt"
        marker.write_bytes(b"keep me")
        result, _ = self.invoke(out)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(list(out.iterdir()), [marker])
        self.assertEqual(marker.read_bytes(), b"keep me")

    def test_c4_identical_inputs_produce_identical_bytes(self):
        _, first = self.succeeds(self.root / "first")
        _, second = self.succeeds(self.root / "second")
        names = {"check_summary.json", "unmapped_id_containers.csv", "merged_u_causes.csv"}
        self.assertEqual({path.name for path in first.iterdir()}, names)
        self.assertEqual({path.name for path in second.iterdir()}, names)
        for name in sorted(names):
            self.assertEqual((first / name).read_bytes(), (second / name).read_bytes(), name)


if __name__ == "__main__":
    unittest.main()
