"""Small synthetic panel tests; no torch, nuPlan DB or forward inference."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from transfer_pilots_p2_v1.common import digest_json, read_json, sha256
from transfer_pilots_p2_v1.panel import audit_records, prepare, recording_id


class PanelTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.pools = self.root / "pools"
        self.pools.mkdir()

    def tearDown(self):
        self.temporary.cleanup()

    def cohort(self, count=55, groups=40, *, extra_ineligible=False):
        mapping, scenes = {}, []
        for idx in range(count + int(extra_ineligible)):
            n = 18 if idx == count else 19 + idx % 7
            token, sid = f"{idx:016x}", f"{idx:016x}__0"
            group = idx % groups
            logfile = f"2021.09.{group // 24 + 1:02d}.{group % 24:02d}.00.00_veh-35_00000_00100"
            pool = np.zeros((n, 20, 9), dtype=np.float32)
            pool[:, :, 0] = np.arange(1, n + 1)[:, None]
            pool[:, :, 4] = np.arange(n)[:, None]
            pool[:, :, 6] = 1
            pool[:, :, 8] = np.arange(20)[None] / 10
            ego = np.zeros((20, 9), dtype=np.float32)
            path = self.pools / (sid + ".npz")
            np.savez_compressed(path, pool=pool, ego=ego,
                                matrix=np.zeros((1, 20, 5), dtype=np.float32),
                                labels=np.zeros((30, 2), dtype=np.float32),
                                baseline_agents=np.concatenate([ego[None], pool[:18]]),
                                dist2=np.arange(1, n + 1, dtype=np.float64) ** 2)
            tokens = [f"track-{idx}-{j}" for j in range(n)]
            stamp = 1_000_000 + idx
            metadata = dict(schema=1, scene_id=sid, scenario_token=token, iteration=0,
                            timestamp_us=stamp, N=n, K=18, ego_slots=1,
                            pipeline_variant="local_token_aware_ego_in_NUM_AGENTS",
                            pipeline_config_NUM_AGENTS=19, agent_tokens=tokens,
                            baseline_tokens=["ego"] + tokens[:18],
                            baseline_tensor_equal=True, baseline_tokens_equal=True,
                            npz_sha256=sha256(path))
            path.with_suffix(".json").write_text(json.dumps(metadata), encoding="utf-8")
            mapping[token] = dict(scenario_token=token, timestamp_us=stamp,
                                  logfile=logfile, scenario_token_timestamp_us=stamp + 3_000_000,
                                  log_id=f"legacy-segment-{idx}")
            if n > 18:
                # Old Level 3E scene rows omit timestamp but mapping supplies it.
                scenes.append(dict(scene_id=sid, N=n, K=18, logfile=logfile,
                                   group=f"legacy-segment-{idx}", J0=idx + .25,
                                   pool_sha256=sha256(path)))
        audit = self.root / "audit.json"
        audit.write_text(json.dumps(dict(scene_log_mapping=mapping, scenes=scenes)), encoding="utf-8")
        return audit

    def args(self, audit, out="panel", size=50, seed=20260930):
        return SimpleNamespace(pools=self.pools, groups_audit=audit,
                               output=self.root / out, size=size, seed=seed)

    def run_prepare(self, args):
        with contextlib.redirect_stdout(io.StringIO()):
            return prepare(args)

    def edit_meta(self, sid, **changes):
        path = self.pools / (sid + ".json")
        metadata = read_json(path)
        metadata.update(changes)
        path.write_text(json.dumps(metadata), encoding="utf-8")

    def test_recording_segments_collapse_and_unknown_name_fails(self):
        self.assertEqual(recording_id(r"C:\data\2021.05.12.22.00.38_veh-35_01008_01518.db"),
                         "2021.05.12.22.00.38_veh-35")
        self.assertEqual(recording_id("2021.05.12.22.00.38_veh-35_05000_06000"),
                         "2021.05.12.22.00.38_veh-35")
        with self.assertRaisesRegex(ValueError, "Unrecognized recording"):
            recording_id("legacy-segment-1")

    def test_default_round_robin_covers_40_groups_and_is_deterministic(self):
        audit = self.cohort(extra_ineligible=True)
        first = self.run_prepare(self.args(audit, "panel1"))
        second = self.run_prepare(self.args(audit, "panel2"))
        self.assertEqual(first, second)
        self.assertEqual(first["size"], 50)
        self.assertEqual(first["available_recording_groups"], 40)
        self.assertEqual(first["selected_recording_groups"], 40)
        self.assertEqual(len(first["entries"]), 50)
        self.assertEqual(first["population"], {"N>K": 55, "N=K": 1})
        self.assertEqual(first["signature"], digest_json({k: v for k, v in first.items() if k != "signature"}))
        self.assertEqual(first["total_r1_swaps"], sum(18 * (row["N"] - 18) for row in first["entries"]))
        self.assertEqual(read_json(self.root / "panel1" / "scene_ids.json"),
                         [row["scene_id"] for row in first["entries"]])
        self.assertTrue((self.root / "panel1" / "panel.csv").is_file())
        self.assertTrue(all("legacy-segment" not in row["group"] for row in first["entries"]))
        self.assertTrue(all("J0" not in row for row in first["entries"]))

    def test_outcomes_do_not_change_panel_selection(self):
        audit = self.cohort()
        first = self.run_prepare(self.args(audit, "before"))
        data = read_json(audit)
        for row in data["scenes"]:
            row.update(J0=-123_456, G1=1_000_000, future_badge="critical")
        audit.write_text(json.dumps(data), encoding="utf-8")
        second = self.run_prepare(self.args(audit, "after"))
        self.assertEqual(first["entries"], second["entries"])
        self.assertNotEqual(first["groups_audit_sha256"], second["groups_audit_sha256"])

    def test_scenes_only_with_anchors_is_supported(self):
        audit = self.cohort(count=3, groups=3)
        data = read_json(audit)
        rows = []
        for row in data["scenes"]:
            token = row["scene_id"].split("__")[0]
            rows.append(dict(row, timestamp_us=data["scene_log_mapping"][token]["timestamp_us"]))
        audit.write_text(json.dumps(rows), encoding="utf-8")
        panel = self.run_prepare(self.args(audit, size=3))
        self.assertEqual(panel["selected_recording_groups"], 3)

    def test_scenes_only_missing_independent_timestamp_is_rejected(self):
        audit = self.cohort(count=3, groups=3)
        audit.write_text(json.dumps(read_json(audit)["scenes"]), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "independent timestamp_us"):
            self.run_prepare(self.args(audit, size=3))
        self.assertFalse((self.root / "panel").exists())

    def test_mismatched_anchor_does_not_replace_scene(self):
        audit = self.cohort(count=55)
        self.edit_meta("0000000000000000__0", timestamp_us=0)
        with self.assertRaisesRegex(ValueError, "anchor timestamp mismatch"):
            self.run_prepare(self.args(audit))
        self.assertFalse((self.root / "panel").exists())

    def test_mismatched_audit_iteration_or_scenario_is_rejected(self):
        audit = self.cohort(count=3, groups=3)
        data = read_json(audit)
        data["scene_log_mapping"]["0000000000000000"]["scenario_token"] = "wrong-token"
        with self.assertRaisesRegex(ValueError, "scenario token mismatch"):
            audit_records(data)
        data = read_json(audit)
        data["scenes"][0]["iteration"] = 1
        with self.assertRaisesRegex(ValueError, "iteration mismatch"):
            audit_records(data)

    def test_missing_audit_or_corrupt_pool_fails(self):
        audit = self.cohort(count=3, groups=3)
        data = read_json(audit)
        data["scene_log_mapping"].pop("0000000000000000")
        data["scenes"] = data["scenes"][1:]
        audit.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "lacks independent grouping audit"):
            self.run_prepare(self.args(audit, size=3))
        audit = self.cohort(count=3, groups=3)
        path = self.pools / "0000000000000000__0.npz"
        with path.open("ab") as handle:
            handle.write(b"corrupt")
        with self.assertRaisesRegex(ValueError, "checksum"):
            self.run_prepare(self.args(audit, size=3))

    def test_insufficient_count_or_wrong_pipeline_fails(self):
        audit = self.cohort(count=3, groups=3)
        with self.assertRaisesRegex(ValueError, "Insufficient eligible"):
            self.run_prepare(self.args(audit))
        self.edit_meta("0000000000000000__0", pipeline_config_NUM_AGENTS=20)
        with self.assertRaisesRegex(ValueError, "K=18"):
            self.run_prepare(self.args(audit, size=3))

    def test_existing_output_preserved_and_duplicate_audit_rejected(self):
        audit = self.cohort(count=3, groups=3)
        self.run_prepare(self.args(audit, size=3))
        with self.assertRaises(FileExistsError):
            self.run_prepare(self.args(audit, size=3))
        data = read_json(audit)
        data["scenes"].append(data["scenes"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate scene row"):
            audit_records(data)


if __name__ == "__main__":
    unittest.main()
