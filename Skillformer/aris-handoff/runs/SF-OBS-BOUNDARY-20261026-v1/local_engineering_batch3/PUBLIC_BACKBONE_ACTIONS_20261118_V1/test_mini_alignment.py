"""Offline SQLite and converter checks for the exact mini action."""
import sqlite3
import unittest
from unittest.mock import patch

import numpy as np

from mini_alignment import PARENT, project_targets, select_frames, verify_model_view
from test_autobot import synthetic_pair


class MiniTest(unittest.TestCase):
    roster = ((10_000_000, "r1"), (15_000_000, "r2"), (20_000_000, "r3"))

    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE log(logfile TEXT);
            CREATE TABLE ego_pose(token BLOB PRIMARY KEY, timestamp INTEGER, x REAL, y REAL);
            CREATE TABLE lidar_pc(token BLOB PRIMARY KEY, timestamp INTEGER, ego_pose_token BLOB);
        """)
        self.db.execute("INSERT INTO log VALUES (?)", (PARENT,))
        for index, t in enumerate(range(7_000_000, 24_000_001, 50_000)):
            token = index.to_bytes(4, "big")
            self.db.execute("INSERT INTO ego_pose VALUES (?,?,?,?)", (token, t + 10_000, t / 1e6, -t / 1e6))
            self.db.execute("INSERT INTO lidar_pc VALUES (?,?,?)", (token, t, token))

    def select(self):
        with patch("mini_alignment.ROSTER", self.roster):
            return select_frames(self.db)

    def test_exact_future_queries(self):
        traces = []
        self.db.set_trace_callback(traces.append)
        windows = self.select()
        self.assertFalse(any("ep.x" in statement for statement in traces))
        reads = []
        for _, anchor, history, future in windows:
            self.assertEqual(len(history), 20)
            self.assertEqual(len(future), 30)
            xy = project_targets(self.db, future, [0, 0, np.pi / 2], lambda: None, reads)
            t = np.arange(1, 31, dtype=np.float64) / 10 + anchor["timestamp_us"] / 1e6
            np.testing.assert_array_equal(xy, np.column_stack((t, -t)).astype(np.float32))
        self.assertEqual(len(reads), 90)
        self.assertEqual(len(set(reads)), 90)
        self.assertEqual(len([statement for statement in traces if "SELECT ep.x, ep.y" in statement]), 90)

    def test_missing_fixed_anchor_fails_before_any_future_xy(self):
        self.db.execute("DELETE FROM lidar_pc WHERE timestamp=15000000")
        traces = []
        self.db.set_trace_callback(traces.append)
        with self.assertRaisesRegex(ValueError, "approved anchor absent"):
            self.select()
        self.assertFalse(any("ep.x" in statement for statement in traces))

    def test_changed_selected_future_pose_timestamp_refused(self):
        future = self.select()[0][3]
        item = future[0]
        self.db.execute("UPDATE ego_pose SET timestamp=timestamp+1 WHERE token=?", (bytes.fromhex(item["token"]),))
        reads = []
        with self.assertRaisesRegex(ValueError, "identity changed"):
            project_targets(self.db, future, [0, 0, 0], lambda: None, reads)
        self.assertFalse(reads)

    def test_q_model_view_verifies_full_and_zero_map(self):
        for empty_map in (True, False):
            row, _ = synthetic_pair(empty_map=empty_map)
            verify_model_view(row, row)
            mutated = dict(row, agents=row["agents"].copy())
            mutated["agents"][1, 0, 0] += 1
            with self.assertRaisesRegex(ValueError, "neighbor"):
                verify_model_view(mutated, row)


if __name__ == "__main__":
    unittest.main()
