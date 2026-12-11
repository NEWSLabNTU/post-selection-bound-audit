from __future__ import annotations

import copy
import unittest

from s1_interface_protocol.interface_protocol import (
    ProtocolError,
    build_public_record,
    make_log_splits,
    parent_from_db_path,
    validate_schema_contract,
)


def meta(parent: str, token: str, timestamp: int | None, iteration: int | None = 0):
    return {
        "parent_log": parent,
        "db_path": f"data/cache/train_x/{parent}_00000_00100.db",
        "lidar_pc_token": token,
        "scene_token": "abcdefabcdefabcd",
        "iteration": iteration,
        "anchor_timestamp_us": timestamp,
        "seed_timestamp_us": 123,
        "source_record_id": token,
        "parent_verified": True,
        "anchor_verified": timestamp is not None and iteration is not None,
        "identity_provenance_sha256": "a" * 64,
    }


PARENTS = {
    "D0": "2021.01.01.00.00.00_veh-01",
    "V0": "2021.01.02.00.00.00_veh-02",
    "A": "2021.01.03.00.00.00_veh-03",
    "B": "2021.01.04.00.00.00_veh-04",
}


def formal_kwargs():
    return {
        "all_role_exclusions": [],
        "unseen_b_exclusions": [],
        "formal_evidence": {
            "parent_role_manifest_sha256": "1" * 64,
            "all_role_exclusions_sha256": "2" * 64,
            "unseen_b_exclusions_sha256": "3" * 64,
        },
    }


class IdentityTests(unittest.TestCase):
    def test_parent_from_shard_preserves_full_recording(self):
        self.assertEqual(
            parent_from_db_path("data/cache/train_x/2021.05.13.17.53.42_veh-35_00005_00645.db"),
            "2021.05.13.17.53.42_veh-35",
        )

    def test_unknown_anchor_does_not_use_seed_timestamp(self):
        row = meta(PARENTS["D0"], "0000000000000001", None, None)
        record = build_public_record(row, role="D0", past_horizon_us=2, future_horizon_us=3)
        self.assertEqual(record["anchor_status"], "unknown")
        self.assertIsNone(record["anchor_timestamp_us"])
        self.assertIsNone(record["anchor_id"])
        self.assertEqual(record["seed_timestamp_us"], 123)

    def test_future_or_label_fields_are_rejected(self):
        row = meta(PARENTS["D0"], "0000000000000001", 10)
        row["labels"] = [[0.0, 0.0]]
        with self.assertRaisesRegex(ProtocolError, "forbidden outcome"):
            build_public_record(row, role="D0", past_horizon_us=2, future_horizon_us=3)

    def test_nested_source_payload_is_rejected(self):
        row = meta(PARENTS["D0"], "0000000000000001", 10)
        row["source_record_id"] = {"labels": [9]}
        with self.assertRaisesRegex(ProtocolError, "source_record_id"):
            build_public_record(row, role="D0", past_horizon_us=2, future_horizon_us=3)

    def test_windows_drive_path_is_rejected(self):
        with self.assertRaisesRegex(ProtocolError, "safe relative"):
            parent_from_db_path("C:/data/2021.05.13.17.53.42_veh-35_00005_00645.db")

    def test_db_shard_and_parent_must_match(self):
        row = meta(PARENTS["D0"], "0000000000000001", 10)
        row["db_path"] = "data/cache/train_x/2021.09.09.00.00.00_veh-99_00000_00100.db"
        with self.assertRaisesRegex(ProtocolError, "disagree"):
            build_public_record(row, role="D0", past_horizon_us=2, future_horizon_us=3)


class SplitTests(unittest.TestCase):
    def rows(self):
        return [
            meta(PARENTS[role], f"{index:016x}", 10_000_000)
            for index, role in enumerate(("D0", "V0", "A", "B"), start=1)
        ]

    def assignments(self):
        return {parent: role for role, parent in PARENTS.items()}

    def test_four_roles_are_deterministic_and_disjoint(self):
        first = make_log_splits(self.rows(), parent_roles=self.assignments(), **formal_kwargs())
        second = make_log_splits(reversed(self.rows()), parent_roles=self.assignments(), **formal_kwargs())
        self.assertEqual(first["status"], "PRECONDITION_BLOCKED")
        self.assertEqual(first["structural_status"], "STRUCTURAL_READY")
        self.assertFalse(first["formal_ready"])
        self.assertEqual(first["manifest_sha256"], second["manifest_sha256"])
        self.assertEqual(first["role_parent_counts"], {"D0": 1, "V0": 1, "A": 1, "B": 1})
        parents = [set(row["parent_log"] for row in first["manifests"][role]) for role in PARENTS]
        self.assertEqual(sum(len(item) for item in parents), len(set().union(*parents)))

    def test_all_role_exclusion_fails_closed(self):
        with self.assertRaisesRegex(ProtocolError, "all-role excluded"):
            make_log_splits(
                self.rows(),
                parent_roles=self.assignments(),
                all_role_exclusions=[PARENTS["A"]],
                unseen_b_exclusions=[],
                formal_evidence=formal_kwargs()["formal_evidence"],
            )

    def test_unseen_b_exclusion_fails_closed(self):
        with self.assertRaisesRegex(ProtocolError, "unseen-B excluded"):
            make_log_splits(
                self.rows(),
                parent_roles=self.assignments(),
                unseen_b_exclusions=[PARENTS["B"]],
                all_role_exclusions=[],
                formal_evidence=formal_kwargs()["formal_evidence"],
            )

    def test_missing_anchor_blocks_without_fabrication(self):
        rows = self.rows()
        rows[-1]["anchor_timestamp_us"] = None
        result = make_log_splits(rows, parent_roles=self.assignments(), **formal_kwargs())
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")
        self.assertIsNone(result["manifests"]["B"][0]["anchor_id"])

    def test_empty_required_role_blocks(self):
        rows = self.rows()[:-1]
        assignments = self.assignments()
        del assignments[PARENTS["B"]]
        result = make_log_splits(rows, parent_roles=assignments, **formal_kwargs())
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")
        self.assertIn("empty required roles: B", result["blockers"])

    def test_duplicate_identity_is_rejected(self):
        rows = self.rows()
        rows.append(copy.deepcopy(rows[0]))
        with self.assertRaisesRegex(ProtocolError, "duplicate public record"):
            make_log_splits(rows, parent_roles=self.assignments(), **formal_kwargs())

    def test_conflicting_timestamp_for_stable_identity_is_rejected(self):
        rows = self.rows()
        conflict = copy.deepcopy(rows[0])
        conflict["anchor_timestamp_us"] += 10_000_000
        with self.assertRaisesRegex(ProtocolError, "conflicting timestamp"):
            make_log_splits(rows + [conflict], parent_roles=self.assignments(), **formal_kwargs())

    def test_formal_horizon_override_is_rejected(self):
        with self.assertRaisesRegex(ProtocolError, "horizons are frozen"):
            make_log_splits(
                self.rows(), parent_roles=self.assignments(), past_horizon_us=0,
                future_horizon_us=1, **formal_kwargs()
            )

    def test_extra_formal_evidence_payload_is_rejected(self):
        kwargs = formal_kwargs()
        kwargs["formal_evidence"]["labels"] = {"future_trajectory": [[77, 88]]}
        with self.assertRaisesRegex(ProtocolError, "exactly the approved"):
            make_log_splits(self.rows(), parent_roles=self.assignments(), **kwargs)

    def test_unverified_provenance_blocks_ready(self):
        rows = self.rows()
        rows[0]["anchor_verified"] = False
        result = make_log_splits(rows, parent_roles=self.assignments(), **formal_kwargs())
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")

    def test_overlapping_evaluation_windows_are_rejected(self):
        rows = self.rows()
        rows.append(meta(PARENTS["A"], "0000000000000009", 11_000_000))
        with self.assertRaisesRegex(ProtocolError, "overlapping evaluation windows"):
            make_log_splits(rows, parent_roles=self.assignments(), **formal_kwargs())

    def test_touching_half_open_windows_do_not_overlap(self):
        rows = self.rows()
        rows.append(meta(PARENTS["A"], "0000000000000009", 15_000_000))
        result = make_log_splits(rows, parent_roles=self.assignments(), **formal_kwargs())
        self.assertEqual(result["structural_status"], "STRUCTURAL_READY")
        self.assertEqual(result["role_record_counts"]["A"], 2)


class SchemaTests(unittest.TestCase):
    def artifact(self):
        objects = []
        required = {
            "ego_pose": ["token", "timestamp", "x", "y", "qw", "qx", "qy", "qz", "log_token"],
            "lidar_box": ["token", "lidar_pc_token", "track_token", "x", "y", "vx", "vy", "yaw"],
            "lidar_pc": ["token", "next_token", "prev_token", "ego_pose_token", "scene_token", "timestamp"],
            "log": ["token", "logfile", "location", "map_version"],
            "scene": ["token", "log_token", "name"],
            "track": ["token", "category_token"],
        }
        for table, columns in required.items():
            objects.append({"type": "table", "name": table, "columns": [{"name": name} for name in columns]})
        return {"schema_sha256": "abc", "objects": objects}

    def test_captured_contract_fields_are_accepted(self):
        result = validate_schema_contract(self.artifact())
        self.assertEqual(result["status"], "SCHEMA_COMPATIBLE")

    def test_missing_required_field_is_rejected(self):
        artifact = self.artifact()
        artifact["objects"][0]["columns"] = []
        with self.assertRaisesRegex(ProtocolError, "missing required fields"):
            validate_schema_contract(artifact)

    def test_saved_summary_format_is_accepted(self):
        artifact = self.artifact()
        tables = {
            item["name"]: [column["name"] for column in item["columns"]]
            for item in artifact["objects"]
        }
        result = validate_schema_contract(
            {"schema_result": {"schema_sha256": "abc", "tables": tables}}
        )
        self.assertEqual(result["schema_sha256"], "abc")


if __name__ == "__main__":
    unittest.main()
