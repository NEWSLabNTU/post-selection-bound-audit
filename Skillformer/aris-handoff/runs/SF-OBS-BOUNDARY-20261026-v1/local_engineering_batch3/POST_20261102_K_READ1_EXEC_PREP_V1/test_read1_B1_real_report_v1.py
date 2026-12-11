"""Real sanity report positive and mutated-copy B1 negatives at checker CLI."""
import copy
import json
import subprocess
import sys
import unittest
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v3 as c


class RealReportTests(unittest.TestCase):
    def test_real_report_and_B1_faults(self):
        source = c.HERE.parent / "KR1/k_read1_sur/ATTEMPT1/report.json"
        expected_sha = "2543bd6bba311bfbf97d7bd55afa689af8c9fdc313be93f080846bb3f0d10826"
        original = json.loads(c.read_pin({"path": str(source), "sha256": expected_sha}, c.REPORT_CAP))
        spec = c.HERE / "BUNDLES_V3/sanity_spec.json"
        cert = c.HERE / "FULL_V2_B1_ROUND1/sanity_certificate_v1.json"
        work = c.HERE.parent / "test-evidence" / ("read1_B1_"+uuid.uuid4().hex[:8])
        work.mkdir(parents=True)
        self.assertEqual(c.sha(spec), "838034e0461c01ade7ae9bd3f8ad4c0151445aacb6330db6071cd951abb79449")

        def run(name, path, expected):
            before = c.sha(path)
            result = subprocess.run([sys.executable, "-I", "-B", str(c.HERE / "verify_read1_d2_certificate_v2.py"),
                "--report", str(path), "--report-sha256", before,
                "--spec", str(spec), "--spec-sha256", c.sha(spec),
                "--certificate", str(cert), "--certificate-sha256", c.sha(cert)],
                capture_output=True, timeout=30)
            (work / (name+".stdout.json")).write_bytes(result.stdout)
            (work / (name+".stderr.bin")).write_bytes(result.stderr)
            self.assertEqual(result.returncode, expected, result.stderr)
            self.assertEqual(c.sha(path), before)
            value = json.loads(result.stdout)
            self.assertEqual(value["status"], "MATCH" if expected == 0 else "D2_GRID_MISMATCH_REQUIRES_USER")
            return value

        good = run("real_positive", source, 0)
        offsets = {x["parent_log"]: x["offset_us"] for x in good["parent_grid_counts"]}
        self.assertEqual(offsets, {"2021.08.25.18.10.09_veh-28": 182,
            "2021.09.30.19.11.40_veh-44": 49926,
            "2021.06.14.13.29.49_veh-16": 49743,
            "2021.07.06.18.22.12_veh-35": 49944})
        chosen = original["d2_anchor_rows"][0]["parent_log"]
        for fault in ("grid_plus_5s", "nonunique_offset", "offset_150ms", "anchor_150ms"):
            altered = copy.deepcopy(original)
            if fault == "grid_plus_5s":
                altered["d2_anchor_rows"][0]["grid_timestamp_us"] += 5_000_000
            elif fault == "nonunique_offset":
                altered["d2_anchor_rows"][0]["grid_timestamp_us"] += 1
            elif fault == "offset_150ms":
                for row in altered["d2_anchor_rows"]:
                    if row["parent_log"] == chosen:
                        row["grid_timestamp_us"] += 150_000-offsets[chosen]
            else:
                altered["d2_anchor_rows"][0]["anchor_timestamp_us"] = (
                    original["d2_anchor_rows"][0]["grid_timestamp_us"]-offsets[chosen]+150_000)
            path = work / (fault+".report.copy.json")
            path.write_bytes(c.canon(altered).rstrip(b"\n"))
            result = run(fault, path, 4)
            self.assertTrue(result["mismatches"])
        self.assertEqual(c.sha(source), expected_sha)
        c.new_json(work / "CASE_SUMMARY.json", {"real_report_sha256": expected_sha,
            "positive_status": "MATCH", "parent_offsets_us": offsets,
            "max_abs_anchor_offset_us": max(x["max_abs_anchor_offset_us"] for x in good["parent_grid_counts"]),
            "required_negative_exits": {"grid_plus_5s": 4, "nonunique_offset": 4, "offset_150ms": 4},
            "extra_anchor_boundary_exit": 4, "original_report_modified": False})
        print("B1 evidence:", work)


if __name__ == "__main__":
    unittest.main(verbosity=2)
