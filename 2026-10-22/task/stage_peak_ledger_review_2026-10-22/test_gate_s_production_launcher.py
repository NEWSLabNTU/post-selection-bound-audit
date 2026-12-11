import json
import shutil
import tempfile
import unittest
from pathlib import Path

import gate_s_production_launcher as launcher

HERE = Path(__file__).resolve().parent
SOURCE = Path(r"D:\Codex\NewsLab RTX5090\数据集")
READINESS = SOURCE / "pretraining_readiness_2026-10-21"
ALLOWLIST = HERE / "pilot_allowlist_134.csv.gz"


class ProductionLauncherTests(unittest.TestCase):
    def setUp(self):
        base = HERE / "_launcher_test_tmp"
        base.mkdir(exist_ok=True)
        self.temp = Path(tempfile.mkdtemp(dir=base))
        (self.temp / "maps").mkdir()
        (self.temp / "writer-parent").mkdir()

    def tearDown(self):
        shutil.rmtree(self.temp)

    def build(self):
        return launcher.build_plan(
            self.temp,
            READINESS / "cache_conversion_pilot_manifest.json",
            READINESS / "cache_conversion_pilot_manifest.csv",
            ALLOWLIST,
            self.temp,
            self.temp / "maps",
            self.temp / "writer-parent" / "writer",
        )

    def test_real_registered_metadata_closes_15_recordings_134_shards(self):
        plan = self.build()
        self.assertEqual(plan["recording_count"], 15)
        self.assertEqual(plan["shard_count"], 134)
        self.assertEqual(plan["input_bytes"], 14833389568)
        self.assertEqual([r["ordinal"] for r in plan["recordings"]], list(range(1, 16)))
        self.assertEqual(len({(r["source_split"], r["city"]) for r in plan["recordings"]}), 10)

    def test_runtime_path_escape_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "escapes project root"):
            launcher.build_plan(
                self.temp,
                READINESS / "cache_conversion_pilot_manifest.json",
                READINESS / "cache_conversion_pilot_manifest.csv",
                ALLOWLIST,
                self.temp,
                self.temp / "maps",
                self.temp.parent / "outside-writer",
            )

    def test_tampered_pilot_is_rejected_before_plan(self):
        bad = self.temp / "bad.csv"
        bad.write_bytes((READINESS / "cache_conversion_pilot_manifest.csv").read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "pilot csv hash mismatch"):
            launcher.build_plan(
                self.temp,
                READINESS / "cache_conversion_pilot_manifest.json",
                bad,
                ALLOWLIST,
                self.temp,
                self.temp / "maps",
                self.temp / "writer-parent" / "writer",
            )

    def test_wrong_in_project_root_cannot_bypass_approved_plan_hash(self):
        approved = self.build()
        wrong = launcher.build_plan(
            self.temp,
            READINESS / "cache_conversion_pilot_manifest.json",
            READINESS / "cache_conversion_pilot_manifest.csv",
            ALLOWLIST,
            self.temp,
            self.temp / "maps",
            self.temp / "wrong-writer",
        )
        self.assertNotEqual(launcher.canonical_plan_sha256(approved), launcher.canonical_plan_sha256(wrong))
        with self.assertRaisesRegex(RuntimeError, "approved plan hash mismatch"):
            launcher.execute_plan(
                wrong, launcher.canonical_plan_sha256(approved),
                HERE / "GATE_S_CONFIG_LOGICAL_OBSERVED_CANDIDATE.json", "0" * 64,
                launcher.DEFAULT_RLIMIT_AS_BYTES, launcher.DEFAULT_NONWRITER_LIMIT_BYTES,
            )


if __name__ == "__main__":
    unittest.main()
