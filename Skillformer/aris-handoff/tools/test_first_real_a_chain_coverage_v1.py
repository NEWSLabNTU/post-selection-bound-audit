"""Fail-closed synthetic gates for the first real-A batch preparation.

This file is intentionally test-only.  It does not alter the production source,
connect to a server, or open a real nuPlan DB.  The first test encodes the
adopted rule that an A input-only inventory must not preload pose timestamps for
the whole parent before anchors are selected.  The fake SQLite connection raises
as soon as the production timeline query asks for ``ego_pose.timestamp``.
"""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from unittest import mock

import formal_data_boundary_v3 as boundary
import formal_nuplan_source_v3 as source


PARENT = "2021.05.24.16.02.47_veh-35"


class _Rows:
    def __init__(self, values):
        self.values = list(values)

    def fetchall(self):
        return list(self.values)

    def __iter__(self):
        return iter(self.values)


class _FailOnWholeTimelinePoseTimestamp:
    """Synthetic connection whose pose-timestamp entry is a fail-closed bomb."""

    def __init__(self):
        self.closed = False

    def execute(self, statement):
        normalized = " ".join(statement.split()).lower()
        if normalized == "select logfile from log limit 2":
            return _Rows([(PARENT,)])
        if "from lidar_pc" in normalized:
            if "join ego_pose" in normalized or "ep.timestamp" in normalized:
                raise AssertionError(
                    "A future-pose-timestamp entry was called while inventorying "
                    "the whole parent before anchor/history selection"
                )
            return _Rows([
                (1_000_000, "01"),
                (1_100_000, "02"),
                (1_200_000, "03"),
            ])
        raise AssertionError("unexpected synthetic SQL: " + normalized)

    def close(self):
        self.closed = True


class _AScope:
    role = "A"
    parents = (PARENT,)
    request = {"map_files": {}}

    def __init__(self, db_path):
        self.db_path = Path(db_path).resolve()
        self.db_files = ({"parent_log": PARENT, "path": str(self.db_path)},)

    def check_db(self, item):
        if item not in self.db_files:
            raise AssertionError("DB identity differs in synthetic A gate")
        return self.db_path


class FirstRealAFutureReadGateTests(unittest.TestCase):
    def test_a_whole_parent_timeline_does_not_preload_pose_timestamps(self):
        """Production A timeline must not touch the fail-closed pose-time entry."""
        with tempfile.TemporaryDirectory(prefix="skillformer_a_future_gate_") as root:
            db_path = Path(root) / "synthetic.db"
            db_path.write_bytes(b"synthetic; sqlite is replaced before open\n")
            scope = _AScope(db_path)
            connection = _FailOnWholeTimelinePoseTimestamp()
            inputs = source.NuPlanInputs(scope, object, map_factory=lambda *_args: None)
            with mock.patch.object(source.sqlite3, "connect", return_value=connection):
                frames = inputs.timeline(PARENT)
            self.assertTrue(connection.closed)
            self.assertEqual([row["timestamp_us"] for row in frames],
                             [1_000_000, 1_100_000, 1_200_000])

    def test_a_cannot_construct_the_production_target_capability(self):
        """The separate future-coordinate/target capability remains unavailable to A."""
        with tempfile.TemporaryDirectory(prefix="skillformer_a_target_gate_") as root:
            scope = _AScope(Path(root) / "synthetic.db")
            with self.assertRaisesRegex(boundary.BoundaryError,
                                        "no target capability for A/B"):
                source.NuPlanTargets(scope)


if __name__ == "__main__":
    unittest.main(verbosity=2)
