"""Synthetic tests for merge_history_grades_v2.py (plan v7 revision 1, section 15; review 041)."""
from __future__ import annotations

import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import merge_history_grades_v2 as M

FIELDS = ["recording_id", "role", "ex", "mini", "panel", "pilot", "level", "e3_path", "e3_content", "e3_unparsed", "e2", "u_flag",
          "contexts", "channels", "evidence_files", "evidence_examples"]
PASS_ALL = {name: {"pass": True} for name in ("pc1_pilot_token_map", "pc2_pilot_parents_e3_from_history_only", "cache_channel",
                                              "media_channel", "index_channel", "panel_classifier", "git", "walk", "hits_by_channel")}
TOOL, MAIN_CFG, R2_CFG = "a" * 64, "b" * 64, "c" * 64
P1, P2, P3 = "2021.06.09.17.23.18_veh-38", "2021.07.16.18.06.21_veh-38", "2021.10.11.08.31.07_veh-50"


def row(pid, role="B", level="E1", u="False", e2="", contexts="id_list", channels="text", files="1", examples="a.yaml", e3=("False",) * 3):
    return {"recording_id": pid, "role": role, "ex": "", "mini": "False", "panel": "", "pilot": "", "level": level, "e3_path": e3[0],
            "e3_content": e3[1], "e3_unparsed": e3[2], "e2": e2, "u_flag": u, "contexts": contexts, "channels": channels,
            "evidence_files": files, "evidence_examples": examples}


class MergeV2Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def root(self, name, rows, decisions=None, earliest=None, git=None, controls=None, config=None, tool=TOOL, cache_ok=False, bind=True):
        grade, scan = self.base / name / "grade", self.base / name / "scan"
        grade.mkdir(parents=True)
        scan.mkdir(parents=True)
        config = config or (MAIN_CFG if name.startswith("m") else R2_CFG)
        (scan / "scan_summary.json").write_text(json.dumps({"tool_sha256": tool, "provenance": {"config_sha256": config}, "root": name}))
        (scan / "git_paths.json").write_text(json.dumps({"status": "ok", "paths": git or {}}))
        with (grade / "parent_exposure.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        (grade / "index_channel.json").write_text(json.dumps({"decisions": decisions or {}, "earliest_local_token_artifact": earliest,
                                                              "cache_order_reproduces_pilot": cache_ok}))
        (grade / "controls.json").write_text(json.dumps(controls or PASS_ALL))
        scan_sha = hashlib.sha256((scan / "scan_summary.json").read_bytes()).hexdigest() if bind else "0" * 64
        (grade / "grade_summary.json").write_text(json.dumps({"by_role": {"B": {"E1": 1}}, "audit_complete": True,
                                                              "provenance": {"config_sha256": config, "tool_sha256": tool, "scan_summary_sha256": scan_sha},
                                                              "disclosed_limitations": ["x"], "structural_bound_files": []}))
        return grade, scan

    def labels(self, name, data):
        path = self.base / f"{name}.json"
        path.write_text(json.dumps(data))
        basis = self.base / f"{name}_basis.json"
        basis.write_text(json.dumps({"e2_file_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}))
        return path, basis

    def merge(self, main, r2, e2=(), bases=None, out="out", **kw):
        return M.run(main[0], r2[0], main[1], r2[1], main_config_sha256=kw.get("main_cfg", MAIN_CFG), r2_config_sha256=kw.get("r2_cfg", R2_CFG),
                     tool_sha256=kw.get("tool", TOOL), e2_files=list(e2), e2_bases=list(bases if bases is not None else []), out_dir=self.base / out)

    def merged_rows(self, out="out"):
        with (self.base / out / "merged_parent_exposure.csv").open(encoding="utf-8") as stream:
            return {r["recording_id"]: r for r in csv.DictReader(stream)}

    def test_per_parent_max_flags_and_per_root_counts(self):
        main = self.root("m", [row(P1, files="1"), row(P2, level="E3", e3=("True", "False", "False"))], cache_ok=False)
        r2 = self.root("r", [row(P1, level="E3", contexts="result_path", channels="path", files="4", e3=("True", "True", "False"), u="True"),
                             row(P2, level="E0", files="0", examples="")], cache_ok=True)
        summary = self.merge(main, r2)
        rows = self.merged_rows()
        self.assertEqual((rows[P1]["level"], rows[P1]["e3_content"], rows[P1]["u_flag"], rows[P1]["u_sources"]), ("E3", "True", "True", "r2"))
        self.assertEqual((rows[P1]["evidence_files_main"], rows[P1]["evidence_files_r2"]), ("1", "4"))
        self.assertEqual(rows[P1]["contexts"], "id_list|result_path")
        self.assertEqual(summary["by_role"], {"B": {"E3": 1, "E3+U": 1}})
        self.assertEqual((summary["per_root"]["main"]["cache_order_reproduces_pilot"], summary["per_root"]["r2"]["cache_order_reproduces_pilot"]),
                         (False, True))
        self.assertIn("main_grade/parent_exposure.csv", summary["inputs"])
        self.assertTrue(summary["audit_complete"])

    def test_joint_index_test(self):
        late = self.root("m", [row(P1)], decisions={"a/demo_index3.gif": "upstream"}, earliest=3000, git={"a/demo_index3.gif": {"first": 2000}})
        summary = self.merge(late, self.root("r", [row(P1)], earliest=1000))
        self.assertTrue(summary["joint_index_test"]["u_all"])
        self.assertEqual(self.merged_rows()[P1]["u_sources"], "joint_index")
        early = self.root("m2", [row(P1)], decisions={"a/demo_index3.gif": "upstream"}, earliest=3000, git={"a/demo_index3.gif": {"first": 500}})
        self.assertFalse(self.merge(early, self.root("r2", [row(P1)], earliest=1000), out="o2")["joint_index_test"]["u_all"])

    def test_e2_union_needs_bases_and_scope(self):
        main, r2 = self.root("m", [row(P1), row(P2, level="E3"), row(P3)]), self.root("r", [row(P1), row(P2), row(P3)])
        a, a_basis = self.labels("e2a", {P1: "E2-inferred", P2: "E2-inferred"})
        b, b_basis = self.labels("e2b", {P1: "E2"})
        self.merge(main, r2, e2=[a, b], bases=[a_basis, b_basis])
        rows = self.merged_rows()
        self.assertEqual((rows[P1]["level"], rows[P1]["e2"], rows[P1]["e2_sources"]), ("E2", "E2", "labels"))
        self.assertEqual((rows[P2]["level"], rows[P2]["e2"]), ("E3", "E2-inferred"))
        with self.assertRaises(M.MergeError):
            self.merge(main, r2, e2=[a], bases=[], out="o1")  # no basis
        with self.assertRaises(M.MergeError):
            self.merge(main, r2, e2=[a], bases=[b_basis], out="o2")  # basis for another file
        typo, typo_basis = self.labels("e2c", {"TYPO": "E2"})
        with self.assertRaises(M.MergeError):
            self.merge(main, r2, e2=[typo], bases=[typo_basis], out="o3")
        for name in ("o1", "o2", "o3"):
            self.assertFalse((self.base / name).exists())
        outside, outside_basis = self.labels("e2d", {"2021.06.07.12.54.00_veh-35": "E2-inferred", P3: "E2"})
        summary = self.merge(main, r2, e2=[outside], bases=[outside_basis], out="o4")
        self.assertEqual(summary["e2_labels_outside_scope"], ["2021.06.07.12.54.00_veh-35"])  # a real log outside scope: listed only
        self.assertEqual(self.merged_rows("o4")[P3]["level"], "E2")

    def test_inputs_must_belong_together(self):
        good_r2 = self.root("r", [row(P1)])
        for name, kwargs in (("m_cfg", {"config": "d" * 64}), ("m_tool", {"tool": "e" * 64}), ("m_bind", {"bind": False})):
            with self.assertRaises(M.MergeError, msg=name):
                self.merge(self.root(name, [row(P1)], **kwargs), good_r2, out=f"o_{name}")
            self.assertFalse((self.base / f"o_{name}").exists())
        main = self.root("m", [row(P1)])
        with self.assertRaises(M.MergeError):
            self.merge(main, main, out="o_same")  # the same directories twice
        with self.assertRaises(M.MergeError):
            self.merge(good_r2, main, out="o_swapped")  # configs swapped

    def test_completeness_rules(self):
        main = self.root("m", [row(P1)])
        r2_controls = dict(PASS_ALL, pc1_pilot_token_map={"pass": False}, cache_channel={"pass": False})
        summary = self.merge(main, self.root("r", [row(P1)], controls=r2_controls))
        self.assertTrue(summary["audit_complete"])
        self.assertEqual(summary["completeness"]["r2_failed_not_used"], ["cache_channel", "pc1_pilot_token_map"])
        for name in ("git", "walk", "panel_classifier"):
            bad = self.root(f"r_{name}", [row(P1)], controls=dict(PASS_ALL, **{name: {"pass": False}}))
            self.assertFalse(self.merge(main, bad, out=f"o_{name}")["audit_complete"], name)
        main_bad = self.root("mb", [row(P1)], controls=dict(PASS_ALL, cache_channel={"pass": False}))
        self.assertEqual(self.merge(main_bad, self.root("r_ok", [row(P1)]), out="o_main")["completeness"]["main_failed"], ["cache_channel"])

    def test_bad_rows_stop_without_output(self):
        main = self.root("m", [row(P1), row(P2)])
        for name, rows in (("o_missing", [row(P1)]), ("o_role", [row(P1), row(P2, role="A")]),
                           ("o_dup", [row(P1), row(P2), row(P2, level="E3")])):
            with self.assertRaises(M.MergeError, msg=name):
                self.merge(main, self.root("r" + name, rows), out=name)
            self.assertFalse((self.base / name).exists())

    def test_deterministic_and_no_overwrite(self):
        main, r2 = self.root("m", [row(P1)]), self.root("r", [row(P1)])
        self.merge(main, r2, out="a")
        self.merge(main, r2, out="b")
        for name in ("merged_parent_exposure.csv",):
            self.assertEqual((self.base / "a" / name).read_bytes(), (self.base / "b" / name).read_bytes())
        with self.assertRaises(FileExistsError):
            self.merge(main, r2, out="a")


if __name__ == "__main__":
    unittest.main()
