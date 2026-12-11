"""Synthetic tests for the local B4 role allocation; no server, nuPlan data or stage B outputs."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b4_role_allocation import role_allocation as RA  # noqa: E402


def row(recording: str, city: str, split: str = "train_pool_v2", archive: str = "train_x") -> dict[str, str]:
    date = recording[:10]
    vehicle = recording.rsplit("_", 1)[1]
    return {"recording_id": recording, "vehicle_day": f"{date}_{vehicle}", "city": city, "split": split, "archive": archive}


def pools(days_per_city: dict[str, int], recordings_per_day: int = 2, v0_days: int = 2) -> dict[str, list[dict[str, str]]]:
    reservoir, v0 = [], []
    vehicle = 10
    for city, days in days_per_city.items():
        for day in range(days):
            vehicle += 1
            for index in range(recordings_per_day):
                reservoir.append(row(f"2021.05.{day + 1:02d}.1{index}.00.00_veh-{vehicle:02d}", city))
    for day in range(v0_days):
        v0.append(row(f"2021.06.{day + 1:02d}.10.00.00_veh-99", "boston", split="development_v2_full", archive="val"))
    return {"reservoir": reservoir, "v0": v0}


def timeline(valid_ranges: list[list[int]], origin: int = 3_000_000) -> dict:
    valid = sum(last - first + 1 for first, last in valid_ranges)
    return {"status": "ok", "origin_us": origin, "valid_k_ranges": valid_ranges, "valid_anchors": valid, "frames": 100, "grid_points": valid + 1}


def payload_for(pool_rows: dict, ranges: dict[str, list[list[int]]] | None = None, verified: bool = True) -> dict:
    recordings = []
    for name in ("reservoir", "v0"):
        for r in pool_rows[name]:
            recordings.append({
                "recording_id": r["recording_id"], "archive": r["archive"], "shards": [{}, {}],
                "pool": name, "vehicle_day": r["vehicle_day"], "city": r["city"],
                "metadata_check": {"metadata_verified": verified},
                "timeline": timeline((ranges or {}).get(r["recording_id"], [[0, 2]])),
            })
    return {"registration": {"pool_rows": pool_rows}, "recordings": recordings}


class TargetTests(unittest.TestCase):
    def test_largest_remainder_with_role_order_ties(self):
        expected = {
            # 3: quotas 1.5/0.6/0.9 -> floors 1/0/0, the two extra days go to B (.9) then A (.6).
            # 5: quotas 2.5/1.0/1.5 -> D0 and B tie at .5; the role order gives the extra day to D0.
            0: (0, 0, 0), 1: (1, 0, 0), 2: (1, 0, 1), 3: (1, 1, 1), 4: (2, 1, 1), 5: (3, 1, 1),
            10: (5, 2, 3), 20: (10, 4, 6), 21: (11, 4, 6), 22: (11, 4, 7), 31: (16, 6, 9),
        }
        for count, (d0, a, b) in expected.items():
            self.assertEqual(RA.day_targets(count), {"D0": d0, "A": a, "B": b}, count)
        for count in range(0, 200):
            targets = RA.day_targets(count)
            self.assertEqual(sum(targets.values()), count)
            for role in RA.RESERVOIR_ROLES:
                self.assertLess(abs(targets[role] - RA.ROLE_SHARES[role] * count), 1)

    def test_allocation_key_is_the_registered_formula(self):
        day = "2021.05.14_veh-30"
        self.assertEqual(RA.allocation_key(day), hashlib.sha256(f"SF-OBS-BOUNDARY-20261026-v1|role-split-v1|{day}".encode()).hexdigest())


class AllocationTests(unittest.TestCase):
    def test_whole_days_sorted_by_key_within_each_city(self):
        rows = pools({"boston": 5, "singapore": 4})
        result = RA.allocate(rows)
        for city, days in (("boston", 5), ("singapore", 4)):
            ordered = sorted({r["vehicle_day"] for r in rows["reservoir"] if r["city"] == city}, key=RA.allocation_key)
            targets = RA.day_targets(days)
            expected = ["D0"] * targets["D0"] + ["A"] * targets["A"] + ["B"] * targets["B"]
            observed = [next(a["role"] for a in result["day_assignments"] if a["vehicle_day"] == day) for day in ordered]
            self.assertEqual(observed, expected, city)
            self.assertEqual(result["city_plan"][city]["day_targets"], targets)
        for r in rows["reservoir"]:
            same_day = {result["roles"][x["recording_id"]] for x in rows["reservoir"] if x["vehicle_day"] == r["vehicle_day"]}
            self.assertEqual(len(same_day), 1)
        self.assertTrue(all(result["roles"][r["recording_id"]] == "V0" for r in rows["v0"]))

    def test_allocation_ignores_window_counts_and_row_order(self):
        rows = pools({"boston": 6, "pittsburgh": 3})
        first = RA.allocate(rows)["roles"]
        shuffled = {"reservoir": list(reversed(rows["reservoir"])), "v0": list(reversed(rows["v0"]))}
        self.assertEqual(RA.allocate(shuffled)["roles"], first)
        a = RA.build_manifests([payload_for(rows)])
        b = RA.build_manifests([payload_for(rows, {r["recording_id"]: [[0, 40]] for r in rows["reservoir"][:3]})])
        self.assertEqual({p["recording_id"]: p["role"] for p in a["parents"]}, {p["recording_id"]: p["role"] for p in b["parents"]})

    def test_fail_closed_identity_checks(self):
        rows = pools({"boston": 2})
        bad_city = json.loads(json.dumps(rows))
        bad_city["reservoir"][1]["city"] = "singapore"  # same vehicle-day, different city
        bad_day = json.loads(json.dumps(rows))
        bad_day["reservoir"][0]["vehicle_day"] = "2021.05.01_veh-77"
        malformed = json.loads(json.dumps(rows))
        malformed["reservoir"][0]["vehicle_day"] = "veh-11_2021.05.01"
        cross_pool = json.loads(json.dumps(rows))
        cross_pool["v0"].append(dict(cross_pool["reservoir"][0], recording_id=cross_pool["reservoir"][0]["recording_id"].replace(".10.", ".19.")))
        duplicate = json.loads(json.dumps(rows))
        duplicate["v0"].append(dict(duplicate["reservoir"][0]))
        for case in (bad_city, bad_day, malformed, cross_pool, duplicate, {"reservoir": []}):
            with self.assertRaises(RA.AllocationError):
                RA.allocate(case)


class ManifestTests(unittest.TestCase):
    def test_records_match_valid_anchor_counts(self):
        rows = pools({"boston": 3})
        target = rows["reservoir"][0]["recording_id"]
        built = RA.build_manifests([payload_for(rows, {target: [[0, 1], [4, 6]]})])
        records = [r for r in built["records"] if r["recording_id"] == target]
        self.assertEqual([r["anchor_timestamp_us"] for r in records], [3_000_000 + k * 5_000_000 for k in (0, 1, 4, 5, 6)])
        self.assertTrue(all(r["window_end_us"] - r["window_start_us"] == 5_000_000 for r in records))
        parent = next(p for p in built["parents"] if p["recording_id"] == target)
        self.assertEqual(parent["valid_anchors_provisional"], 5)
        summary = RA.summarize(built)
        self.assertEqual(sum(s["records_provisional"] for s in summary.values()), len(built["records"]))
        self.assertEqual(sum(s["parents"] for s in summary.values()), len(rows["reservoir"]) + len(rows["v0"]))

    def test_inconsistent_ranges_unverified_parents_and_coverage_fail_closed(self):
        rows = pools({"boston": 2})
        broken = payload_for(rows)
        broken["recordings"][0]["timeline"]["valid_anchors"] += 1
        with self.assertRaises(RA.AllocationError):
            RA.build_manifests([broken])
        with self.assertRaises(RA.AllocationError):
            RA.build_manifests([payload_for(rows, verified=False)])
        missing = payload_for(rows)
        missing["recordings"].pop()
        with self.assertRaises(RA.AllocationError):
            RA.build_manifests([missing])
        other = payload_for(rows)
        other["registration"] = {"pool_rows": pools({"boston": 3})}
        with self.assertRaises(RA.AllocationError):
            RA.build_manifests([payload_for(rows), other])

    def test_duplicates_and_identity_mismatches_fail_closed(self):
        rows = pools({"boston": 2})
        payload = payload_for(rows)
        split = [{"registration": payload["registration"], "recordings": payload["recordings"][:3]},
                 {"registration": payload["registration"], "recordings": payload["recordings"][2:]}]
        with self.assertRaises(RA.AllocationError):
            RA.build_manifests(split)  # one recording reported by two batches
        for field, value in (("pool", "v0"), ("city", "singapore"), ("vehicle_day", "2021.05.01_veh-77")):
            altered = payload_for(rows)
            altered["recordings"][0][field] = value
            with self.assertRaises(RA.AllocationError, msg=field):
                RA.build_manifests([altered])

    def test_empty_timeline_gives_no_records(self):
        rows = pools({"boston": 2})
        payload = payload_for(rows)
        payload["recordings"][0]["timeline"] = {"status": "no_frames", "frames": 0, "valid_anchors": 0, "valid_k_ranges": [], "grid_points": 0}
        built = RA.build_manifests([payload])
        self.assertEqual(next(p for p in built["parents"] if p["recording_id"] == payload["recordings"][0]["recording_id"])["valid_anchors_provisional"], 0)


class RunTests(unittest.TestCase):
    """run() with a stand-in validator: policy gate, hash pinning, output handling and the B check."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.rows = pools({"boston": 5, "singapore": 3})
        payload = payload_for(self.rows)
        half = len(payload["recordings"]) // 4
        chunks = [payload["recordings"][i * half:(i + 1) * half] for i in range(3)] + [payload["recordings"][3 * half:]]
        self.stdouts = []
        for index, chunk in enumerate(chunks, start=1):
            path = self.base / f"b{index}" / "stdout.json"
            path.parent.mkdir()
            path.write_text(json.dumps({"registration": payload["registration"], "recordings": chunk}), encoding="utf-8")
            self.stdouts.append(path)
        self.summary = self.base / "summary.json"
        self.summary.write_text(json.dumps({"coverage_check": {"stdout_sha256": {
            f"{i}/4": hashlib.sha256(p.read_bytes()).hexdigest() for i, p in enumerate(self.stdouts, start=1)}}}), encoding="utf-8")
        mini = [self.rows["reservoir"][0]["recording_id"], "2021.01.01.00.00.00_veh-01"]
        self.history = self.base / "history.json"
        self.history.write_text(json.dumps({"status": "PARTIAL", "historical_exclusion_source": {"known_mini_parents": mini},
                                            "formal_role_exclusions": {"B_union": {"parents": ["2021.01.01.00.00.00_veh-01"]}}}), encoding="utf-8")
        self.policy = self.base / "policy.json"
        self.write_policy("EXECUTED_ALL_4_BATCHES_VALID_COVERAGE_VALID")
        self.problems = []

    def tearDown(self):
        self.tmp.cleanup()

    def write_policy(self, status):
        self.policy.write_text(json.dumps({"timeline_full_preflight": {"status": status, "remote_execution_authorized": False,
                                                                       "validator_sha256": "v", "probe_sha256": "p"}}), encoding="utf-8")

    def loader(self, _tools, expected):
        self.assertEqual(set(expected), {"validate_timeline_probe_v2.py", "lab_timeline_probe_v2.py"})
        return types.SimpleNamespace(validate_coverage=lambda payloads, **kw: list(self.problems))

    def run_alloc(self, out="out"):
        return RA.run(self.stdouts, self.base / out, policy_path=self.policy, tools=self.base, summary_path=self.summary,
                      history_path=self.history, validator_loader=self.loader)

    def test_writes_hashed_outputs_and_flags_small_b(self):
        report = self.run_alloc()
        out = self.base / "out"
        for name, digest in report["files_sha256"].items():
            self.assertEqual(hashlib.sha256((out / name).read_bytes()).hexdigest(), digest)
        self.assertEqual(hashlib.sha256((out / "allocation.json").read_bytes()).hexdigest(), report["allocation_json_sha256"])
        self.assertLess(report["checks"]["B_parents"], RA.MIN_B_PARENTS)
        self.assertTrue(report["checks"]["test_namespace_release_needed"])
        self.assertFalse(report["frozen"])
        self.assertEqual(sum(report["history_caveat"]["allocated_by_role"].values()), 1)
        with self.assertRaises(RA.AllocationError):
            self.run_alloc()  # existing output directory

    def test_gates_fail_closed(self):
        self.write_policy("BATCH_4_OF_4_AUTHORIZED_ONCE")
        with self.assertRaises(RA.AllocationError):
            self.run_alloc("o1")
        self.write_policy("EXECUTED_ALL_4_BATCHES_VALID_COVERAGE_VALID")
        self.problems = ["batch 1/4: something"]
        with self.assertRaises(RA.AllocationError):
            self.run_alloc("o2")
        self.problems = []
        self.stdouts[0].write_text(self.stdouts[0].read_text(encoding="utf-8") + " ", encoding="utf-8")
        with self.assertRaises(RA.AllocationError):
            self.run_alloc("o3")  # stdout no longer matches the pinned hash
        self.assertFalse(any((self.base / name).exists() for name in ("o1", "o2", "o3")))

    def test_allocated_registered_exclusion_fails_closed(self):
        excluded = self.rows["reservoir"][0]["recording_id"]
        self.history.write_text(json.dumps({"status": "PARTIAL", "historical_exclusion_source": {"known_mini_parents": []},
                                            "formal_role_exclusions": {"B_union": {"parents": [excluded]}}}), encoding="utf-8")
        with self.assertRaises(RA.AllocationError):
            self.run_alloc()


if __name__ == "__main__":
    unittest.main()
