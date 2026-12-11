"""Supplement: compare every full-role A artifact after isolated future pose-time changes."""
from __future__ import annotations

import json
import os
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import formal_data_boundary_v5 as boundary5
import formal_data_extract_v5 as extract5
import formal_nuplan_source_v3 as source
from test_first_real_a_chain_coverage_v2 import accepted_windows, files_under
from test_formal_data_v3 import FakeProcessor
from test_formal_scaleup_v5 import NAMES, World, v4_worker


class FullRoleOutputInvarianceTests(unittest.TestCase):
    def test_same_controls_full_role_output_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as root_text:
            root = Path(root_text)
            world = World(root)
            parent = NAMES["A"][0]
            entries = world.extraction("same_controls", "A", 4)
            scope = boundary5.load_scope(entries)
            frames = source.NuPlanInputs(
                scope, FakeProcessor, lambda *_: object()).timeline(parent)
            windows = accepted_windows(frames)
            self.assertGreaterEqual(len(windows), 2)
            anchor = windows[0][1]
            next_anchor = windows[1][1]
            boundary = next_anchor["timestamp_us"] - 2_000_000
            selected = [frame for frame in frames
                        if anchor["timestamp_us"] < frame["timestamp_us"] < boundary]
            self.assertTrue(selected)

            baseline = root / "baseline_output"
            with patch.object(extract5, "_parent_worker", v4_worker):
                baseline_summary = extract5.run(entries, baseline)

            db_path = Path(world.dbs[parent]["path"])
            before = db_path.stat()
            with closing(sqlite3.connect(str(db_path))) as db:
                for frame in selected:
                    db.execute("UPDATE ego_pose SET timestamp=timestamp+17000 WHERE token=?",
                               (bytes.fromhex(frame["token"]),))
                db.commit()
            self.assertEqual(db_path.stat().st_size, before.st_size)
            os.utime(db_path, ns=(before.st_atime_ns, before.st_mtime_ns))
            self.assertEqual(db_path.stat().st_mtime_ns, before.st_mtime_ns)

            changed = root / "changed_output"
            with patch.object(extract5, "_parent_worker", v4_worker):
                changed_summary = extract5.run(entries, changed)

            self.assertEqual(baseline_summary, changed_summary)
            left, right = files_under(baseline), files_under(changed)
            self.assertEqual(set(left), set(right))
            self.assertIn("A/inputs_manifest.json", left)
            self.assertIn("A/summary.json", left)
            self.assertEqual(left, right)
            print("A_FULL_OUTPUT_INVARIANCE=" + json.dumps({
                "status": "PASS",
                "parent_log": parent,
                "selected_anchor_timestamp_us": anchor["timestamp_us"],
                "next_anchor_timestamp_us": next_anchor["timestamp_us"],
                "excluded_next_history_boundary_us": boundary,
                "mutated_future_frame_count": len(selected),
                "mutation_delta_us": 17000,
                "same_control_files_and_hashes": True,
                "compared_file_count": len(left),
                "compared_relative_paths": sorted(left),
                "comparison": "every full-role output byte including arrays, exclusions, manifest, summary",
            }, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    print("PYTHON_EXECUTABLE=" + sys.executable)
    print("PYTHON_VERSION=" + sys.version.replace("\n", " "))
    unittest.main(verbosity=2, failfast=True)
