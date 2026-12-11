"""Synthetic tests for merge_history_grades_v1.py (plan v7 revision 1, section 15)."""
from __future__ import annotations

import csv
import json
import tempfile
import unittest
from pathlib import Path

import merge_history_grades_v1 as M

FIELDS = ["recording_id", "role", "ex", "mini", "panel", "pilot", "level", "e3_path", "e3_content", "e3_unparsed", "e2", "u_flag",
          "contexts", "channels", "evidence_files", "evidence_examples"]
PASS_ALL = {name: {"pass": True} for name in ("pc1_pilot_token_map", "pc2_pilot_parents_e3_from_history_only", "cache_channel",
                                              "media_channel", "index_channel", "panel_classifier", "git", "walk", "hits_by_channel")}


def row(pid, role="B", level="E1", u="False", e2="", contexts="id_list", channels="text", files="1", examples="a.yaml", e3=("False",) * 3):
    return {"recording_id": pid, "role": role, "ex": "", "mini": "False", "panel": "", "pilot": "", "level": level, "e3_path": e3[0],
            "e3_content": e3[1], "e3_unparsed": e3[2], "e2": e2, "u_flag": u, "contexts": contexts, "channels": channels,
            "evidence_files": files, "evidence_examples": examples}


class MergeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def root(self, name, rows, decisions=None, earliest=None, git=None, controls=None):
        grade, scan = self.base / name / "grade", self.base / name / "scan"
        grade.mkdir(parents=True)
        scan.mkdir(parents=True)
        with (grade / "parent_exposure.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        (grade / "index_channel.json").write_text(json.dumps({"decisions": decisions or {}, "earliest_local_token_artifact": earliest}))
        (grade / "controls.json").write_text(json.dumps(controls or PASS_ALL))
        (scan / "git_paths.json").write_text(json.dumps({"status": "ok", "paths": git or {}}))
        return grade, scan

    def merge(self, main, r2, e2=(), out="out"):
        return M.run(main[0], r2[0], main[1], r2[1], list(e2), self.base / out)

    def merged_rows(self, out="out"):
        with (self.base / out / "merged_parent_exposure.csv").open(encoding="utf-8") as stream:
            return {r["recording_id"]: r for r in csv.DictReader(stream)}

    def test_per_parent_max_or_union_and_sum(self):
        main = self.root("m", [row("P1", level="E1", contexts="id_list", files="1"), row("P2", level="E3", e3=("True", "False", "False"))])
        r2 = self.root("r", [row("P1", level="E3", contexts="result_path", channels="path", files="4", e3=("True", "True", "False")),
                             row("P2", level="E0", files="0", examples="")])
        summary = self.merge(main, r2)
        rows = self.merged_rows()
        self.assertEqual((rows["P1"]["level"], rows["P1"]["e3_path"], rows["P1"]["e3_content"]), ("E3", "True", "True"))
        self.assertEqual((rows["P1"]["contexts"], rows["P1"]["channels"], rows["P1"]["evidence_files"]), ("id_list|result_path", "path|text", "5"))
        self.assertEqual(rows["P1"]["roots"], "main|r2")
        self.assertEqual(rows["P2"]["level"], "E3")
        self.assertEqual(summary["by_role"], {"B": {"E3": 2}})
        self.assertTrue(summary["audit_complete"])

    def test_joint_index_test_turns_a_late_upstream_file_into_u_all(self):
        main = self.root("m", [row("P1")], decisions={"assets/demo_index3.gif": "upstream"}, earliest=3000,
                         git={"assets/demo_index3.gif": {"first": 2000}})
        r2 = self.root("r", [row("P1")], earliest=1000)
        summary = self.merge(main, r2)
        self.assertTrue(summary["joint_index_test"]["u_all"])
        self.assertEqual(summary["joint_index_test"]["upstream_failed"], ["main:assets/demo_index3.gif"])
        self.assertEqual(self.merged_rows()["P1"]["u_flag"], "True")

    def test_joint_index_test_keeps_a_truly_earlier_upstream_file(self):
        main = self.root("m", [row("P1")], decisions={"assets/demo_index3.gif": "upstream"}, earliest=3000,
                         git={"assets/demo_index3.gif": {"first": 500}})
        r2 = self.root("r", [row("P1")], decisions={"x/demo_index1.png": "upstream"}, earliest=1000, git={"x/demo_index1.png": {"first": 900}})
        summary = self.merge(main, r2)
        self.assertFalse(summary["joint_index_test"]["u_all"])
        self.assertEqual(self.merged_rows()["P1"]["u_flag"], "False")
        r2b = self.root("r2b", [row("P1")], decisions={"x/demo_index1.png": "upstream"}, earliest=1000, git={"x/demo_index1.png": {"first": 1000}})
        self.assertTrue(self.merge(main, r2b, out="out2")["joint_index_test"]["u_all"])  # not strictly earlier

    def test_e2_union_raises_and_e2_outranks_inferred(self):
        main = self.root("m", [row("P1"), row("P2", level="E3"), row("P3")])
        r2 = self.root("r", [row("P1"), row("P2"), row("P3")])
        first, second = self.base / "e2a.json", self.base / "e2b.json"
        first.write_text(json.dumps({"P1": "E2-inferred", "P2": "E2-inferred"}))
        second.write_text(json.dumps({"P1": "E2", "OUTSIDE": "E2"}))
        self.merge(main, r2, e2=[first, second])
        rows = self.merged_rows()
        self.assertEqual((rows["P1"]["level"], rows["P1"]["e2"]), ("E2", "E2"))
        self.assertEqual((rows["P2"]["level"], rows["P2"]["e2"]), ("E3", "E2-inferred"))  # labels never lower a level
        self.assertEqual((rows["P3"]["level"], rows["P3"]["e2"]), ("E1", ""))
        bad = self.base / "bad.json"
        bad.write_text(json.dumps({"P1": "E3"}))
        with self.assertRaises(M.MergeError):
            self.merge(main, r2, e2=[bad], out="out3")

    def test_completeness_uses_main_controls_and_three_r2_controls(self):
        r2_controls = dict(PASS_ALL, pc1_pilot_token_map={"pass": False}, cache_channel={"pass": False}, media_channel={"pass": False})
        main = self.root("m", [row("P1")])
        summary = self.merge(main, self.root("r", [row("P1")], controls=r2_controls))
        self.assertTrue(summary["audit_complete"])
        self.assertEqual(summary["completeness"]["r2_failed_not_used"], ["cache_channel", "media_channel", "pc1_pilot_token_map"])
        for name in ("git", "walk", "panel_classifier"):
            bad = dict(PASS_ALL, **{name: {"pass": False}})
            summary = self.merge(main, self.root(f"r_{name}", [row("P1")], controls=bad), out=f"o_{name}")
            self.assertFalse(summary["audit_complete"], name)
        main_bad = self.root("mb", [row("P1")], controls=dict(PASS_ALL, cache_channel={"pass": False}))
        summary = self.merge(main_bad, self.root("r_ok", [row("P1")]), out="o_main")
        self.assertEqual(summary["completeness"]["main_failed"], ["cache_channel"])
        self.assertFalse(summary["audit_complete"])

    def test_mismatched_parents_or_roles_stop_without_output(self):
        main = self.root("m", [row("P1"), row("P2")])
        with self.assertRaises(M.MergeError):
            self.merge(main, self.root("r", [row("P1")]))
        with self.assertRaises(M.MergeError):
            self.merge(main, self.root("r2", [row("P1"), row("P2", role="A")]), out="out2")
        self.assertFalse((self.base / "out").exists())
        self.assertFalse((self.base / "out2").exists())

    def test_inputs_are_hashed_and_output_is_not_overwritten(self):
        main, r2 = self.root("m", [row("P1")]), self.root("r", [row("P1")])
        summary = self.merge(main, r2)
        self.assertEqual(set(summary["inputs_sha256"]), {"main_parent_exposure", "r2_parent_exposure", "main_index_channel", "r2_index_channel",
                                                         "main_controls", "r2_controls", "main_git_paths", "r2_git_paths"})
        with self.assertRaises(FileExistsError):
            self.merge(main, r2)


if __name__ == "__main__":
    unittest.main()
