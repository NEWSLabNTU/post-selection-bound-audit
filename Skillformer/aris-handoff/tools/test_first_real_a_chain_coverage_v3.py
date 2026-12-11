"""One-round repair of the A input-only synthetic coverage gate.

This file preserves v2 and overrides only its two blocking tests:

* the SQL/row probe executes the installed nuPlan query functions through
  formal_nuplan_sql_v3's real read-only executor;
* the pose timestamp perturbation is multi-second, non-monotonic, integral,
  and identical in both synthetic shards.

All inherited tests remain synthetic and keep the v2 implementation boundary.
"""
from __future__ import annotations

import json
import shutil
import sqlite3
import time
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import formal_nuplan_source_v3 as source
import test_first_real_a_chain_coverage_v2 as v2
from test_formal_data_v3 import FakeProcessor, bomb
from test_formal_scaleup_v5 import NAMES, World, inputs_factory


def normalize_probe(value):
    if isinstance(value, sqlite3.Row):
        return {key: normalize_probe(value[key]) for key in value.keys()}
    if isinstance(value, (bytes, bytearray)):
        return {"hex": bytes(value).hex()}
    if isinstance(value, tuple):
        return [normalize_probe(item) for item in value]
    if isinstance(value, list):
        return [normalize_probe(item) for item in value]
    return value


class MultiShardScope:
    """Minimal real-extractor scope with two explicitly listed DB shards."""

    role = "A"

    def __init__(self, parent, paths):
        self.parents = [parent]
        self.request = {"synthetic_scope": True}
        self.db_files = [
            {"parent_log": parent, "path": str(Path(path).resolve()),
             "map_name": "fake"}
            for path in paths
        ]

    def check_db(self, item):
        path = Path(item["path"])
        if not path.is_absolute() or not path.is_file():
            raise AssertionError("synthetic shard disappeared")
        return path

    def check_live(self):
        return None


class MaterializingProbeProcessor(FakeProcessor):
    """Exercise the real traffic-light generator instead of leaving it lazy."""

    def get_map_features(self):
        list(self.scenario.get_traffic_light_status_at_iteration(0))
        return super().get_map_features()


def add_native_query_schema(db_path, future_tokens):
    """Extend the v5 synthetic DB with the columns/tables used by nuPlan 1.2.2."""
    with closing(sqlite3.connect(str(db_path))) as db:
        for name in ("x", "y", "qw", "qx", "qy", "qz", "vx", "vy",
                     "acceleration_x", "acceleration_y"):
            db.execute("ALTER TABLE ego_pose ADD COLUMN " + name + " REAL DEFAULT 0")
        db.execute("UPDATE ego_pose SET qw=1")
        db.execute(
            "CREATE TABLE lidar_box(token BLOB, lidar_pc_token BLOB, "
            "track_token BLOB, x REAL, y REAL, z REAL, yaw REAL, width REAL, "
            "length REAL, height REAL, vx REAL, vy REAL)"
        )
        db.execute("CREATE TABLE track(token BLOB, category_token BLOB)")
        db.execute("CREATE TABLE category(token BLOB, name TEXT)")
        db.execute(
            "CREATE TABLE traffic_light_status(lidar_pc_token BLOB, "
            "status TEXT, lane_connector_id INTEGER)"
        )
        db.execute(
            "CREATE TABLE future_target(lidar_pc_token BLOB, target_x REAL, target_y REAL)"
        )
        for index, token_text in enumerate(sorted(future_tokens)):
            token = bytes.fromhex(token_text)
            marker = 9_000_000.0 + index
            db.execute(
                "UPDATE ego_pose SET x=?, y=?, qz=0, qw=1 WHERE token=?",
                (marker, marker + 0.25, token),
            )
            db.execute(
                "INSERT INTO future_target VALUES (?, ?, ?)",
                (token, 7_000_000.0 + index, 7_100_000.0 + index),
            )
        db.commit()


class FirstRealACoverageV3Tests(v2.FirstRealACoverageV2Tests):
    @classmethod
    def tearDownClass(cls):
        v2.AUDIT["schema"] = "skillformer_first_real_a_chain_coverage_v3_audit"
        v2.AUDIT["v2_sql_probe_disclosure"] = (
            "v2 used test-authored substitutes for the three nuPlan token queries; "
            "only v3 executes the installed query functions"
        )
        print("A_COVERAGE_V3_AUDIT=" + json.dumps(
            v2.AUDIT, sort_keys=True, ensure_ascii=True, separators=(",", ":")))

    def test_01_real_a_extractor_pose_timestamp_invariance_outside_history_windows(self):
        source_root = self.root / "world"
        source_root.mkdir()
        world = World(source_root)
        parent = NAMES["A"][0]
        original = Path(world.dbs[parent]["path"])

        base_paths = [self.root / "base_shard_1.db", self.root / "base_shard_2.db"]
        changed_paths = [self.root / "changed_shard_1.db", self.root / "changed_shard_2.db"]
        for path in base_paths + changed_paths:
            shutil.copyfile(str(original), str(path))

        base_scope = MultiShardScope(parent, base_paths)
        changed_scope = MultiShardScope(parent, changed_paths)
        frames = source.NuPlanInputs(
            base_scope, FakeProcessor, lambda *_: object()).timeline(parent)
        windows = v2.accepted_windows(frames)
        self.assertGreaterEqual(len(windows), 2)
        _, anchor, _ = windows[0]
        _, next_anchor, _ = windows[1]
        mutation_start = anchor["timestamp_us"]
        next_history_start = next_anchor["timestamp_us"] - 2_000_000
        self.assertEqual(next_history_start - mutation_start, 3_000_000)
        selected = [frame for frame in frames
                    if mutation_start < frame["timestamp_us"] < next_history_start]
        self.assertGreater(len(selected), 2)

        used_tokens = set()
        for _, item_anchor, history in windows:
            used_tokens.add(item_anchor["token"])
            used_tokens.update(frame["token"] for frame in history)
        selected_tokens = {frame["token"] for frame in selected}
        self.assertTrue(selected_tokens.isdisjoint(used_tokens))

        deltas = {}
        for index, frame in enumerate(selected):
            deltas[frame["token"]] = 4_000_000 if index % 2 == 0 else -4_000_000
        for db_path in changed_paths:
            with closing(sqlite3.connect(str(db_path))) as db:
                for token_text, delta in deltas.items():
                    db.execute(
                        "UPDATE ego_pose SET timestamp=timestamp+? WHERE token=?",
                        (delta, bytes.fromhex(token_text)),
                    )
                db.commit()

        per_shard = []
        for db_path in changed_paths:
            with closing(sqlite3.connect(str(db_path))) as db:
                values = [row[0] for row in db.execute(
                    "SELECT timestamp FROM ego_pose WHERE token IN (%s) ORDER BY token"
                    % ",".join("?" for _ in selected),
                    tuple(bytes.fromhex(frame["token"]) for frame in selected),
                )]
            self.assertTrue(all(type(value) is int for value in values))
            per_shard.append(values)
        self.assertEqual(per_shard[0], per_shard[1])
        self.assertTrue(any(left >= right for left, right in zip(
            per_shard[0], per_shard[0][1:])))

        left_dir = v2.make_role_dir(self.root / "out_left")
        right_dir = v2.make_role_dir(self.root / "out_right")
        with patch.dict(v2.sys.modules, v2.fake_nuplan_modules()):
            left_summary = v2.REAL_V4(
                base_scope, parent, left_dir, time.monotonic() + 60, 100,
                input_factory=inputs_factory, target_factory=bomb)
        with patch.dict(v2.sys.modules, v2.fake_nuplan_modules()):
            right_summary = v2.REAL_V4(
                changed_scope, parent, right_dir, time.monotonic() + 60, 100,
                input_factory=inputs_factory, target_factory=bomb)

        self.assertEqual(left_summary, right_summary)
        self.assertEqual(v2.files_under(left_dir), v2.files_under(right_dir))
        v2.AUDIT["pose_timestamp_invariance"] = {
            "status": "PASS",
            "parent_log": parent,
            "synthetic_shard_count": 2,
            "mutated_future_frame_count": len(selected),
            "mutation_delta_us_values": sorted(set(deltas.values())),
            "integer_after_mutation": True,
            "cross_shard_values_identical": True,
            "mutated_pose_timestamps_non_monotonic": True,
            "selected_tokens_disjoint_from_all_accepted_anchor_and_history_tokens": True,
            "excluded_next_history_boundary_us": next_history_start,
            "comparison": (
                "parent summary, accepted record files, exclusion file, record identities, "
                "accepted/excluded counts and every emitted per-parent byte"
            ),
        }

    def test_02_real_a_sql_and_rows_probe_excludes_future_values_and_targets(self):
        world_root = self.root / "native_probe_world"
        world_root.mkdir()
        world = World(world_root)
        parent = NAMES["A"][0]
        scope_before = self._scope(world, "native_probe_before")
        frames = source.NuPlanInputs(
            scope_before, FakeProcessor, lambda *_: object()).timeline(parent)
        windows = v2.accepted_windows(frames)
        self.assertGreaterEqual(len(windows), 2)
        _, anchor, _ = windows[0]
        _, next_anchor, _ = windows[1]
        next_history_start = next_anchor["timestamp_us"] - 2_000_000
        future_only = [frame for frame in frames
                       if anchor["timestamp_us"] < frame["timestamp_us"] < next_history_start]
        future_tokens = {frame["token"] for frame in future_only}
        self.assertTrue(future_tokens)

        db_path = Path(world.dbs[parent]["path"])
        add_native_query_schema(db_path, future_tokens)
        v2.refresh_db_identity(world, parent)
        scope = self._scope(world, "native_probe")

        query_log = []
        original_connect = sqlite3.connect

        def logged_connect(*args, **kwargs):
            return v2.LoggedConnection(original_connect(*args, **kwargs), query_log)

        role_dir = v2.make_role_dir(self.root / "native_probe_output")
        with patch.object(source.sqlite3, "connect", logged_connect), \
                patch.object(source.NuPlanTargets, "read_targets", bomb):
            summary = v2.REAL_V4(
                scope, parent, role_dir, time.monotonic() + 60, 100,
                input_factory=lambda item: source.NuPlanInputs(
                    item, MaterializingProbeProcessor, lambda *_: object()),
                target_factory=bomb)
        self.assertGreater(summary["records"], 0)

        # These exact query shapes come from the installed nuPlan functions;
        # v3 does not replace any of the three function objects.
        ego_entries = [row for row in query_log if "FROM ego_pose AS ep" in row["sql"]]
        object_entries = [row for row in query_log if "FROM lidar_box AS lb" in row["sql"]]
        light_entries = [row for row in query_log
                         if "INNER JOIN traffic_light_status AS tl" in row["sql"]]
        self.assertGreater(len(ego_entries), 0)
        self.assertGreater(len(object_entries), 0)
        self.assertGreater(len(light_entries), 0)

        value_entries = ego_entries + object_entries + light_entries
        queried_tokens = set()
        for row in value_entries:
            self.assertTrue(row["parameters"])
            parameter = row["parameters"][0]
            if isinstance(parameter, dict):
                queried_tokens.add(parameter["hex"])
            else:
                self.assertIsInstance(parameter, (bytes, bytearray))
                queried_tokens.add(bytes(parameter).hex())
        self.assertTrue(queried_tokens.isdisjoint(future_tokens))
        self.assertTrue(all("future_target" not in row["sql"].lower()
                            for row in query_log))

        serialized_rows = json.dumps(
            [row["rows"] for row in value_entries], sort_keys=True, separators=(",", ":"))
        # Target markers are protected by the table-name assertion above.
        # Check the coordinate marker with its field name so ordinary lidar
        # timestamps such as 7,000,000 us cannot create a false positive.
        self.assertNotIn('"x":9000000.0', serialized_rows)

        v2.AUDIT["read_probe"] = {
            "status": "PASS",
            "query_implementation": "installed_nuplan_functions_via_formal_nuplan_sql_v3_readonly_executor",
            "v2_query_implementation": "test_authored_substitutes_disclosed_as_historical_only",
            "parent_log": parent,
            "future_only_token_count": len(future_tokens),
            "future_value_tokens_queried": sorted(queried_tokens.intersection(future_tokens)),
            "target_table_mentioned_by_any_sql": False,
            "real_query_counts": {
                "ego": len(ego_entries),
                "tracked_objects": len(object_entries),
                "traffic_lights": len(light_entries),
            },
            "actual_sql_parameters_and_rows": [
                {**row, "parameters": normalize_probe(tuple(row["parameters"])),
                 "rows": normalize_probe(row["rows"])}
                for row in query_log
            ],
        }


if __name__ == "__main__":
    v2.unittest.main(verbosity=2, failfast=True)
