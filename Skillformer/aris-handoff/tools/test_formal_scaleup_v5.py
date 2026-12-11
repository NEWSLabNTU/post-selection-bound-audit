"""Synthetic tests for the scale-up store (R03 v5, K v4, training v4); every file stays in tempfile.

Key claim under test: the v5 per-parent .npy store reproduces the v3 JSON
records, targets, exclusions and order exactly, with the same boundaries.
"""
import csv
import io
import json
import math
import os
import types
import sqlite3
import sys
import tempfile
import time
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_data_boundary_v3 as boundary3
import formal_data_boundary_v5 as boundary4
import formal_data_extract_v3 as extract3
import formal_data_extract_v5 as extract4
import formal_data_load_v3 as load3
import formal_data_load_v5 as load4
import formal_data_store_v5 as store
import formal_k_select_v2 as kselect2
import formal_k_select_v3 as kselect3
import formal_nuplan_source_v3 as source
from test_formal_data_v3 import FakeProcessor, bomb, fake_nuplan_modules

TOOLS = Path(__file__).resolve().parent
ROLES = ("D0", "V0", "A", "B")
NAMES = {role: ["2021.01.0%d.00.00.0%d_veh-%d%d" % (k, j, k, j) for j in (1, 2)] for k, role in enumerate(ROLES, 1)}
REAL_V3 = extract3._run_worker
REAL_V4 = extract4._parent_worker


class Targets:
    """Deterministic, anchor-dependent targets so misalignment would be visible."""

    def read_targets(self, anchor, future, pose):
        base = (anchor["timestamp_us"] % 9973) / 100.0
        return (np.arange(60, dtype=np.float32).reshape(30, 2) + base).astype(np.float32)


def inputs_factory(scope):
    return source.NuPlanInputs(scope, FakeProcessor, lambda *_: object())


def v3_worker(scope, output, deadline):
    with patch.dict(sys.modules, fake_nuplan_modules()), patch.object(source.NuPlanTargets, "read_targets", bomb):
        return REAL_V3(scope, output, deadline, input_factory=inputs_factory,
                       target_factory=(lambda item: Targets()) if scope.role != "A" else bomb)


def v4_worker(scope, parent, role_dir, deadline, budget):
    with patch.dict(sys.modules, fake_nuplan_modules()), patch.object(source.NuPlanTargets, "read_targets", bomb):
        return REAL_V4(scope, parent, role_dir, deadline, budget, input_factory=inputs_factory,
                       target_factory=(lambda item: Targets()) if scope.role != "A" else bomb)


def v4_failing_worker(scope, parent, role_dir, deadline, budget):
    if parent == scope.parents[1]:
        raise boundary4.BoundaryError("synthetic failure in the second parent")
    return v4_worker(scope, parent, role_dir, deadline, budget)


def v4_slow_worker(scope, parent, role_dir, deadline, budget):
    time.sleep(30)


class VaryingProcessor:
    """Agent count 1-20, lane count 0-60 and partial masks vary with the anchor time."""

    def __init__(self, scenario, iteration=0):
        self.scenario = scenario
        key = int(round(scenario.ego.rear_axle.x * 1000)) // 7
        self.count, self.lanes = 1 + key % 20, key % 61
        self.agent_tokens = ["ego"] + ["track-a" if i == 1 else "t%d" % i for i in range(1, self.count)]

    def collect_agents(self):
        poses = list(self.scenario.get_ego_past_trajectory(0, 2.0, 20))
        values = np.full((self.count, 20, 9), 0.375, dtype=np.float32)
        values[0, :, 0] = [item.rear_axle.x for item in poses]
        values[0, :, 1] = [item.rear_axle.y for item in poses]
        return values

    def get_map_features(self):
        return np.full((self.lanes, 20, 32), 0.625, dtype=np.float32) + np.arange(32, dtype=np.float32) / 7.0


def varied_ego(path, token):
    stamp = (1000000 + int(token, 16) * 50000) / 1000000
    return types.SimpleNamespace(rear_axle=types.SimpleNamespace(x=stamp, y=0.1 * math.sin(stamp) + 1 / 3,
                                                                 heading=0.3 * math.cos(stamp)))


def varied_modules():
    modules = fake_nuplan_modules()
    modules["nuplan.database.nuplan_db.nuplan_scenario_queries"].get_ego_state_for_lidarpc_token_from_db = varied_ego
    return modules


class PoseTargets:
    def read_targets(self, anchor, future, pose):
        base = np.arange(60, dtype=np.float64).reshape(30, 2) * pose[2] + pose[1]
        return base.astype(np.float32)


def varied_inputs(scope):
    return source.NuPlanInputs(scope, VaryingProcessor, lambda *_: object())


def v3_varied_worker(scope, output, deadline):
    with patch.dict(sys.modules, varied_modules()):
        return REAL_V3(scope, output, deadline, input_factory=varied_inputs,
                       target_factory=(lambda item: PoseTargets()) if scope.role != "A" else bomb)


def v5_varied_worker(scope, parent, role_dir, deadline, budget):
    with patch.dict(sys.modules, varied_modules()):
        return REAL_V4(scope, parent, role_dir, deadline, budget, input_factory=varied_inputs,
                       target_factory=(lambda item: PoseTargets()) if scope.role != "A" else bomb)


def make_db(path, parent, offset, skip=(), frames=361):
    with closing(sqlite3.connect(str(path))) as db:
        db.execute("CREATE TABLE log(logfile TEXT)")
        db.execute("INSERT INTO log VALUES (?)", (parent,))
        db.execute("CREATE TABLE ego_pose(token BLOB, timestamp INTEGER)")
        db.execute("CREATE TABLE lidar_pc(token BLOB, timestamp INTEGER, ego_pose_token BLOB)")
        for index in range(frames):
            if index in skip:
                continue
            token = index.to_bytes(8, "big")
            stamp = 1000000 + offset + index * 50000
            db.execute("INSERT INTO ego_pose VALUES (?, ?)", (token, stamp - 7000))
            db.execute("INSERT INTO lidar_pc VALUES (?, ?, ?)", (token, stamp, token))
        db.commit()


class World:
    """Two parents per role, frozen controls, and helpers to write v3/v4 control sets."""

    def __init__(self, root, short=None):
        self.root = root
        self.dbs = {}
        for role, names in NAMES.items():
            for number, parent in enumerate(names):
                path = root / (parent + "_00000_00360.db")
                # The second parent loses frames inside one future window and one history window.
                skip = set(range(150, 156)) | set(range(210, 216)) if number == 1 else ()
                make_db(path, parent, offset=number * 1234, skip=skip, frames=30 if parent == short else 361)
                info = path.stat()
                self.dbs[parent] = {"parent_log": parent, "path": str(path), "size_bytes": info.st_size,
                                    "mtime_ns": info.st_mtime_ns, "map_name": "fake"}
        rows = io.StringIO()
        writer = csv.DictWriter(rows, ("recording_id", "role", "vehicle_day", "db_shards"), lineterminator="\n")
        writer.writeheader()
        writer.writerows({"recording_id": name, "role": role, "vehicle_day": name[:10] + name[-6:], "db_shards": 1}
                         for role, names in NAMES.items() for name in names)
        self.raw = {"parents": rows.getvalue().encode(), "contract": b"synthetic contract\n"}
        frozen = {"protocol_id": boundary3.CONTRACT, "allocation_id": "run03", "status": "FROZEN_BY_EXPLICIT_USER_DECISION",
                  "roles": {role: {"parent_logs": 2, "vehicle_days": 2} for role in ROLES},
                  "source_files": [{"path": "parents.csv", "sha256": boundary3.digest(self.raw["parents"])}],
                  "scientific_contract": {"sha256": boundary3.digest(self.raw["contract"])}}
        self.raw["freeze"] = boundary3.canonical(frozen)

    def controls(self, tag, request, auths):
        raw = dict(self.raw, request=boundary3.canonical(request))
        hashes = {key: boundary3.digest(value) for key, value in raw.items()}
        policy = {"role_freeze": {"sha256": hashes["freeze"]}}
        for key, auth in auths.items():
            policy[key] = dict(auth, request_sha256=hashes["request"],
                               control_sha256={k: hashes[k] for k in ("freeze", "parents", "contract")})
        raw["policy"] = boundary3.canonical(policy)
        entries = {}
        for key, value in raw.items():
            path = self.root / ("%s.%s.ctl" % (tag, key))
            path.write_bytes(value)
            entries[key] = (path, boundary3.digest(value))
        return entries

    def extraction(self, tag, role, version, **extra):
        code = boundary3.CODE_FILES if version == 3 else boundary4.CODE_FILES
        code_sha = {name: boundary3.digest((TOOLS / name).read_bytes()) for name in code}
        request = {"contract_id": boundary3.CONTRACT, "allocation_id": "run03", "role": role,
                   "parent_logs": NAMES[role], "targets": role in {"D0", "V0"},
                   "db_files": [self.dbs[name] for name in NAMES[role]], "all_registered_shards_included": True,
                   "sampling_rule": "nearest_grid_v3", "max_records": 100, "max_seconds": 120, "code_sha256": code_sha}
        if version == 4:
            request.update(store="per_parent_npy_v5", per_parent_max_seconds=60)
        expires = extra.pop("expires_at", "2050-01-01T00:00:00+00:00")
        request.update(extra)
        auth = {"authorized": True, "expires_at": expires, "roles": [role],
                "db_identity_mode": "approved_path_size_mtime_and_log_identity", "sampling_rule": "nearest_grid_v3",
                "tool_sha256": code_sha}
        return self.controls(tag, request, {"formal_data_extraction": auth})

    def loading(self, tag, artifacts, key="formal_data_extraction", roles=None):
        code_sha = {name: boundary3.digest((TOOLS / name).read_bytes()) for name in boundary4.CODE_FILES}
        request = {"contract_id": boundary3.CONTRACT, "allocation_id": "run03", "code_sha256": code_sha,
                   "data_artifacts": artifacts}
        auth = {"authorized": True, "expires_at": "2050-01-01T00:00:00+00:00",
                "roles": roles or sorted(artifacts), "tool_sha256": code_sha}
        return boundary3.load_controls(self.controls(tag, request, {key: auth}))


def manifest_artifacts(output, role, kinds=("inputs", "targets")):
    parts = {}
    for kind in kinds:
        path = output / role / (kind + "_manifest.json")
        parts[kind] = {"path": str(path), "sha256": boundary3.digest(path.read_bytes()), "parent_logs": NAMES[role]}
    return parts


def assert_records_equal(test, left, right):
    test.assertEqual(set(left), set(right))
    for key in left:
        if isinstance(left[key], np.ndarray) or isinstance(right[key], np.ndarray):
            a, b = np.asarray(left[key]), np.asarray(right[key])
            test.assertEqual((a.dtype, a.shape), (b.dtype, b.shape), key)
            np.testing.assert_array_equal(a, b, err_msg=key)
        else:
            test.assertEqual(left[key], right[key], key)


class ScaleUpTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.world = World(self.root)

    def run_v3(self, role):
        output = self.root / ("v3_" + role)
        with patch.object(extract3, "_run_worker", v3_worker):
            extract3.run(self.world.extraction("v3" + role, role, 3), output)
        return output

    def run_v4(self, role, worker=v4_worker, tag="", **extra):
        output = self.root / ("v4_" + role + tag)
        with patch.object(extract4, "_parent_worker", worker):
            report = extract4.run(self.world.extraction("v4" + role + tag, role, 4, **extra), output)
        return output, report

    def v3_rows(self, output, role):
        return load3.decode_inputs((output / "inputs.json").read_bytes(), role=role, allowed_parents=set(NAMES[role]),
                                   freeze_sha256=boundary3.digest(self.world.raw["freeze"]))

    def test_A_store_matches_v3_records_order_and_exclusions(self):
        v3, (v4, report) = self.run_v3("A"), self.run_v4("A")
        data, hashes = self.world.loading("loadA", {"A": manifest_artifacts(v4, "A", ("inputs",))})
        sequence = load4.InputSequence(data, hashes, role="A", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        expected = self.v3_rows(v3, "A")
        self.assertGreater(len(expected), 4)
        self.assertEqual(sequence.record_ids, [row["record_id"] for row in expected])
        for left, right in zip(expected, sequence):
            assert_records_equal(self, left, right)
        streamed = [row for _, rows in load4.iter_input_parents(data, hashes, role="A",
                                                                authorization_key="formal_data_extraction") for row in rows]
        self.assertEqual(sorted(row["record_id"] for row in streamed), sequence.record_ids)
        v3_exclusions = json.loads((v3 / "exclusions.json").read_bytes())["exclusions"]
        v4_exclusions = [row for parent in NAMES["A"]
                         for row in json.loads((v4 / "A" / "exclusions" / (parent + ".json")).read_bytes())["exclusions"]]
        self.assertEqual(v3_exclusions, v4_exclusions)
        self.assertTrue(v4_exclusions)
        self.assertFalse((v4 / "A" / "targets").exists())
        self.assertEqual(report["records"], len(expected))

    def test_D0_targets_match_v3(self):
        v3, (v4, _) = self.run_v3("D0"), self.run_v4("D0")
        data, hashes = self.world.loading("loadD0", {"D0": manifest_artifacts(v4, "D0")})
        sequence = load4.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        targets = load4.load_targets(data, hashes, role="D0", authorization_key="formal_data_extraction", inputs=sequence)
        v3_targets = {row["record_id"]: row for row in json.loads((v3 / "targets.json").read_bytes())["records"]}
        self.assertEqual(sequence.record_ids, sorted(v3_targets))
        for index, key in enumerate(sequence.record_ids):
            np.testing.assert_array_equal(targets[index], np.asarray(v3_targets[key]["xy"], dtype=np.float32))
        for left, right in zip(self.v3_rows(v3, "D0"), sequence):
            assert_records_equal(self, left, right)

    def test_extraction_is_deterministic(self):
        (first, one), (second, two) = self.run_v4("V0", tag="a"), self.run_v4("V0", tag="b")
        self.assertEqual(one["inputs_manifest_sha256"], two["inputs_manifest_sha256"])
        self.assertEqual(one["targets_manifest_sha256"], two["targets_manifest_sha256"])

    def test_failed_second_parent_leaves_no_manifest(self):
        with self.assertRaisesRegex(boundary4.BoundaryError, "second parent"):
            self.run_v4("A", worker=v4_failing_worker)
        role_dir = self.root / "v4_A" / "A"
        self.assertTrue((role_dir / "inputs" / NAMES["A"][0]).is_dir())
        self.assertFalse((role_dir / "inputs_manifest.json").exists())

    def test_per_parent_time_limit_terminates_child(self):
        started = time.monotonic()
        with self.assertRaisesRegex(boundary4.BoundaryError, "time budget"):
            self.run_v4("A", worker=v4_slow_worker, per_parent_max_seconds=3)
        self.assertLess(time.monotonic() - started, 25)
        self.assertFalse((self.root / "v4_A" / "A" / "inputs_manifest.json").exists())

    def test_v4_scope_requires_store_and_limits(self):
        for extra, message in (({"store": "per_parent_npy_v4"}, "per-parent v5 store"),
                               ({"per_parent_max_seconds": 0}, "per_parent_max_seconds"),
                               ({"per_parent_max_seconds": 500}, "exceeds the role limit"),
                               ):
            with self.assertRaisesRegex(boundary4.BoundaryError, message):
                boundary4.load_scope(self.world.extraction("bad", "A", 4, **extra))
        with self.assertRaisesRegex(boundary4.BoundaryError, "B and unknown roles"):
            boundary4.load_scope(self.world.extraction("badB", "B", 4))

    def test_loader_refusals(self):
        v4, _ = self.run_v4("D0")
        artifacts = {"D0": manifest_artifacts(v4, "D0")}
        data, hashes = self.world.loading("refuse", artifacts)
        with self.assertRaisesRegex(boundary4.BoundaryError, "B file loading"):
            load4.authenticated_manifest(data, hashes, role="B", authorization_key="formal_data_extraction", kind="inputs")
        with self.assertRaisesRegex(boundary4.BoundaryError, "target loading is unavailable"):
            load4.authenticated_manifest(data, hashes, role="A", authorization_key="formal_data_extraction", kind="targets")
        kdata, khashes = self.world.loading("k", artifacts, key="input_only_K")
        with self.assertRaisesRegex(boundary4.BoundaryError, "no target-file capability"):
            load4.authenticated_manifest(kdata, khashes, role="D0", authorization_key="input_only_K", kind="targets")
        partial = dict(artifacts["D0"]["inputs"], parent_logs=NAMES["D0"][:1])
        pdata, phashes = self.world.loading("partial", {"D0": {"inputs": partial, "targets": artifacts["D0"]["targets"]}})
        with self.assertRaisesRegex(boundary4.BoundaryError, "exactly the approved parents"):
            load4.InputSequence(pdata, phashes, role="D0", authorization_key="formal_data_extraction")
        target = v4 / "D0" / "inputs" / NAMES["D0"][1] / "matrix.npy"
        blob = bytearray(target.read_bytes())
        blob[-1] ^= 1
        target.write_bytes(bytes(blob))
        with self.assertRaisesRegex(boundary4.BoundaryError, "SHA-256 mismatch"):
            load4.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        streamed = load4.iter_input_parents(data, hashes, role="D0", authorization_key="formal_data_extraction")
        next(streamed)  # The first parent is intact; the tampered second parent fails when reached.
        with self.assertRaisesRegex(boundary4.BoundaryError, "SHA-256 mismatch"):
            next(streamed)

    def test_padding_and_recheck(self):
        v4, _ = self.run_v4("A")
        data, hashes = self.world.loading("pad", {"A": manifest_artifacts(v4, "A", ("inputs",))})
        sequence = load4.InputSequence(data, hashes, role="A", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        sequence.recheck()
        directory = v4 / "A" / "inputs" / NAMES["A"][0]
        arrays, _ = store.load_group(directory, json.loads((v4 / "A" / "inputs_manifest.json").read_bytes())
                                     ["parents"][0]["files"], "inputs")
        changed = {name: np.array(value) for name, value in arrays.items()}
        changed["matrix"][0, int(changed["lane_count"][0]):] = 1.0
        with self.assertRaisesRegex(boundary4.BoundaryError, "padding"):
            store.unpack_input(changed, 0, NAMES["A"][0])
        path = directory / "agents.npy"
        stat = path.stat()
        import os
        os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns + 10 ** 9))
        with self.assertRaisesRegex(boundary4.BoundaryError, "changed after loading"):
            sequence.recheck()

    def test_K_streaming_selection_equals_v2(self):
        rng = np.random.default_rng(7)
        rows, chunks = [], []
        for number in range(6):
            chunk = []
            for index in range(70):
                record = {"record_id": "%064x" % int(rng.integers(1 << 60)), "agents": rng.normal(size=(3, 20, 9)),
                          "matrix": rng.normal(size=(4, 20, 32)), "agent_valid_mask": np.ones((3, 20), bool),
                          "map_valid_mask": np.ones((4, 20), bool)}
                chunk.append(record)
                rows.append(record)
            chunks.append(("parent%d" % number, chunk))
        rows.sort(key=lambda row: row["record_id"])
        functions = {"erase_channels": lambda agents, matrix, **kwargs: (agents, matrix),
                     "observation_features": lambda view: {"E": view[0][:, :, :2].mean(axis=(0, 1)),
                                                           "M": view[1][:, :, :2].mean(axis=(0, 1)),
                                                           "N": view[0][:, :, 2:4].std(axis=(0, 1))},
                     "_fit_normalizer": lambda values: (values.mean(axis=0), np.where(values.std(axis=0) < 1e-12, 1.0,
                                                                                      values.std(axis=0)))}
        d0_rows, a_rows = rows[:300], rows[300:]
        d0_ids, a_ids = {row["record_id"] for row in d0_rows}, {row["record_id"] for row in a_rows}
        d0_chunks = [(name, [row for row in chunk if row["record_id"] in d0_ids]) for name, chunk in chunks]
        a_chunks = [(name, [row for row in chunk if row["record_id"] in a_ids]) for name, chunk in chunks]
        check = lambda: None
        old = kselect2.select_k(d0_rows, a_rows, None, check, functions=functions)
        new = kselect3.select_k(iter(d0_chunks), iter(a_chunks), None, check, functions=functions)
        self.assertEqual(boundary3.canonical(old), boundary3.canonical(new))

    def test_training_batches_equal_v3_rows(self):
        try:
            import torch
            from formal_native_model_v2 import pack_inputs
            from formal_training_run_v4 import load_d0_v0
        except ImportError as exc:
            self.skipTest("training dependency missing: %s" % exc)
        outputs = {role: self.run_v4(role)[0] for role in ("D0", "V0")}
        artifacts = {role: manifest_artifacts(outputs[role], role) for role in ("D0", "V0")}
        data, hashes = self.world.loading("train", artifacts, key="formal_training", roles=["D0", "V0"])
        datasets = load_d0_v0({"data": data, "hashes": hashes, "authorization_key": "formal_training"})
        for rows, _ in datasets.values():
            self.addCleanup(rows.close)
        for role in ("D0", "V0"):
            v3 = self.run_v3(role)
            expected = self.v3_rows(v3, role)
            rows, targets = datasets[role]
            self.assertEqual(rows.record_ids, [row["record_id"] for row in expected])
            batch_old = pack_inputs(expected[:5], torch.device("cpu"))
            batch_new = pack_inputs(rows[:5], torch.device("cpu"))
            for left, right in zip(batch_old, batch_new):
                self.assertTrue(torch.equal(left, right))
            v3_targets = {row["record_id"]: row["xy"] for row in json.loads((v3 / "targets.json").read_bytes())["records"]}
            self.assertTrue(torch.equal(targets, torch.as_tensor(np.stack([v3_targets[key] for key in rows.record_ids]),
                                                                 dtype=torch.float32)))

    def test_derived_gates_bind_v4_tools_and_new_file_sets(self):
        import formal_k_boundary_v4 as kgate
        import formal_training_boundary_v4 as tgate
        self.assertIs(kgate.validate_tools, boundary4.validate_tools)
        self.assertIs(tgate.validate_tools, boundary4.validate_tools)
        self.assertEqual(kgate.K_FILES, ("formal_k_boundary_v4.py", "formal_k_math_v2.py",
                                         "formal_k_select_v3.py", "formal_k_run_v4.py"))
        self.assertEqual(tgate.TRAINING_FILES[:2], ("formal_training_boundary_v4.py", "formal_training_run_v4.py"))
        try:
            import formal_calibration_run_v3 as calibration
            import formal_k_run_v4 as krun
        except ImportError as exc:
            self.skipTest("training dependency missing: %s" % exc)
        self.assertEqual(calibration.CALIBRATION_FILE, "formal_calibration_run_v3.py")
        source_text = (TOOLS / "formal_k_run_v4.py").read_text(encoding="utf-8")
        self.assertIn("from formal_data_load_v5 import iter_input_parents", source_text)
        self.assertNotIn("load_inputs", source_text)
        self.assertTrue(callable(krun.selection_worker))


    def run_varied(self, role, version, tag=""):
        output = self.root / ("varied%d_%s%s" % (version, role, tag))
        if version == 3:
            with patch.object(extract3, "_run_worker", v3_varied_worker):
                extract3.run(self.world.extraction("var3" + role + tag, role, 3), output)
        else:
            with patch.object(extract4, "_parent_worker", v5_varied_worker):
                extract4.run(self.world.extraction("var5" + role + tag, role, 4), output)
        return output

    def test_varied_shapes_masks_and_poses_match_v3(self):
        v3, v5 = self.run_varied("D0", 3), self.run_varied("D0", 5)
        data, hashes = self.world.loading("varD0", {"D0": manifest_artifacts(v5, "D0")})
        sequence = load4.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        expected = self.v3_rows(v3, "D0")
        shapes = {(len(row["agents"]), len(row["matrix"])) for row in expected}
        self.assertGreaterEqual(len(shapes), 3, shapes)
        self.assertGreater(max(a for a, _ in shapes), 1, shapes)
        self.assertEqual(sequence.record_ids, [row["record_id"] for row in expected])
        for left, right in zip(expected, sequence):
            assert_records_equal(self, left, right)
        targets = load4.load_targets(data, hashes, role="D0", authorization_key="formal_data_extraction", inputs=sequence)
        v3_targets = {row["record_id"]: row["xy"] for row in json.loads((v3 / "targets.json").read_bytes())["records"]}
        np.testing.assert_array_equal(targets, np.stack([np.asarray(v3_targets[k], np.float32) for k in sequence.record_ids]))

    def test_empty_parent_matches_v3(self):
        other = tempfile.TemporaryDirectory()
        self.addCleanup(other.cleanup)
        self.root = Path(other.name)
        self.world = World(self.root, short=NAMES["A"][0])
        v3, (v5, report) = self.run_v3("A"), self.run_v4("A")
        manifest = json.loads((v5 / "A" / "inputs_manifest.json").read_bytes())
        self.assertEqual(manifest["parents"][0]["records"], 0)
        data, hashes = self.world.loading("emptyA", {"A": manifest_artifacts(v5, "A", ("inputs",))})
        sequence = load4.InputSequence(data, hashes, role="A", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        self.assertEqual(sequence.record_ids, [row["record_id"] for row in self.v3_rows(v3, "A")])
        self.assertEqual(report["records"], len(sequence))

    def test_role_record_budget_boundary(self):
        _, report = self.run_v4("A", tag="full")
        total = report["records"]
        self.run_v4("A", tag="exact", max_records=total)
        with self.assertRaisesRegex(boundary4.BoundaryError, "record budget"):
            self.run_v4("A", tag="short", max_records=total - 1)
        self.assertFalse((self.root / "v4_Ashort" / "A" / "inputs_manifest.json").exists())

    def test_expired_authorization_writes_nothing(self):
        with self.assertRaisesRegex(boundary4.BoundaryError, "expired"):
            self.run_v4("A", tag="expired", expires_at="2020-01-01T00:00:00+00:00")
        self.assertFalse((self.root / "v4_Aexpired").exists())

    def test_summary_provenance_and_no_pending_files(self):
        v5, report = self.run_v4("D0")
        summary = json.loads((v5 / "D0" / "summary.json").read_bytes())
        self.assertEqual(summary, json.loads(boundary3.canonical(report)))
        for key in ("processor_mapping", "map_scope", "target_validity_source", "actual_pose_nonoverlap",
                    "sampling_rule", "code_sha256", "numpy_version", "inputs_manifest_sha256", "targets_manifest_sha256"):
            self.assertIn(key, summary)
        manifest = json.loads((v5 / "D0" / "inputs_manifest.json").read_bytes())
        self.assertEqual(manifest["numpy_version"], np.__version__)
        self.assertEqual(list(v5.rglob("*.pending")), [])
        exclusion = json.loads((v5 / "D0" / "exclusions" / (NAMES["D0"][0] + ".json")).read_bytes())
        self.assertEqual(exclusion["A_future_validity"], "NOT_APPLICABLE")

    def test_manifest_tampering_is_refused(self):
        v5, _ = self.run_v4("A")
        path = v5 / "A" / "inputs_manifest.json"
        original = json.loads(path.read_bytes())
        first = dict(original["parents"][0], note="x")
        cases = [(dict(original, extra=1), "fields differ"), (dict(original, store="per_parent_npy_v4"), "store differs"),
                 (dict(original, code_sha256=dict(original["code_sha256"], **{"formal_data_store_v5.py": "0" * 64})),
                  "different reviewed code"),
                 (dict(original, control_sha256=dict(original["control_sha256"], parents="0" * 64)), "different role controls"),
                 (dict(original, parents=[first] + original["parents"][1:]), "entry differs")]
        for number, (tampered, message) in enumerate(cases):
            path.write_bytes(boundary3.canonical(tampered))
            data, hashes = self.world.loading("tamper%d" % number, {"A": manifest_artifacts(v5, "A", ("inputs",))})
            with self.assertRaisesRegex(boundary4.BoundaryError, message):
                load4.InputSequence(data, hashes, role="A", authorization_key="formal_data_extraction")

    def test_two_maps_per_parent_and_descriptor_limit(self):
        v5, _ = self.run_v4("A")
        data, hashes = self.world.loading("fd", {"A": manifest_artifacts(v5, "A", ("inputs",))})
        sequence = load4.InputSequence(data, hashes, role="A", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        self.assertEqual(sequence.mapped_arrays(), 2 * len(NAMES["A"]))
        try:
            import resource
        except ImportError:
            self.skipTest("POSIX resource limits only")
        with patch.object(resource, "getrlimit", return_value=(300, 4096)), patch.object(resource, "setrlimit") as setter:
            load4.ensure_descriptors(614)
            setter.assert_called_once_with(resource.RLIMIT_NOFILE, (614 + load4.DESCRIPTOR_MARGIN, 4096))
        with patch.object(resource, "getrlimit", return_value=(300, 500)):
            with self.assertRaisesRegex(boundary4.BoundaryError, "hard limit"):
                load4.ensure_descriptors(614)

    def test_recheck_detects_same_size_rewrite(self):
        v5, _ = self.run_v4("A")
        entry = json.loads((v5 / "A" / "inputs_manifest.json").read_bytes())["parents"][0]
        directory = v5 / "A" / entry["directory"]
        arrays, identities = store.load_group(directory, entry["files"], "inputs", mmap=True)
        self.assertEqual(sorted(identities), ["agents", "matrix"])
        del arrays
        import gc
        gc.collect()
        path = directory / "matrix.npy"
        info = path.stat()
        blob = bytearray(path.read_bytes())
        blob[-1] ^= 1
        path.write_bytes(bytes(blob))
        os.utime(path, ns=(info.st_atime_ns, info.st_mtime_ns))
        with self.assertRaisesRegex(boundary4.BoundaryError, "changed after loading"):
            store.recheck_identities(directory, identities)

    def test_training_rechecks_maps_before_checkpoint(self):
        source_text = (TOOLS / "formal_training_run_v4.py").read_text(encoding="utf-8")
        self.assertIn("rows.recheck()", source_text)
        self.assertLess(source_text.index("rows.recheck()"), source_text.index("torch.save(state, buffer)"))


if __name__ == "__main__":
    unittest.main()
