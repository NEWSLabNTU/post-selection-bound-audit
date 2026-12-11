from pathlib import Path
import tempfile
from types import SimpleNamespace as Args
import unittest
from unittest.mock import patch
import numpy as np

from confirmation_experiment_v1 import data, extract


def make_pool(scenario, folder, iteration):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    sid = scenario.token + "__0"
    n = scenario.n
    pool = np.zeros((n, 20, 9), dtype=np.float32)
    pool[:, :, 0] = np.arange(1, n + 1)[:, None]
    ego = np.zeros((20, 9), dtype=np.float32)
    base = np.concatenate([ego[None], pool[:18]])
    path = folder / (sid + ".npz")
    np.savez_compressed(path, pool=pool, ego=ego, matrix=np.ones((2, 20, 128), dtype=np.float32),
                        labels=np.ones((30, 3), dtype=np.float32), baseline_agents=base,
                        dist2=np.arange(1, n + 1, dtype=np.float32))
    tokens = ["agent-%d" % i for i in range(n)]
    data.write_json(path.with_suffix(".json"), dict(schema=1, N=n, K=18, timestamp_us=scenario.anchor,
        npz_sha256=data.sha256(path), pipeline_config_NUM_AGENTS=19, ego_slots=1,
        pipeline_variant="local_token_aware_ego_in_NUM_AGENTS", agent_tokens=tokens,
        baseline_tokens=["ego"] + tokens[:18], baseline_tensor_equal=True, baseline_tokens_equal=True,
        scene_id=sid, scenario_token=scenario.token, iteration=0))
    return path


class ExtractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.database = self.root / "selected.db"
        self.database.write_bytes(b"fixture-db")
        self.plan_path = self.root / "plan.json"
        self.groups = []
        for index in range(2):
            group = "2022.01.01.00.00.00_veh-%d" % (index + 1)
            candidates = []
            for child in range(2):
                token = "%016x" % (index * 2 + child + 1)
                candidates.append(dict(database=str(self.database), database_bytes=self.database.stat().st_size,
                    database_mtime_ns=self.database.stat().st_mtime_ns, group=group,
                    logfile=group + "_00001_00200", location="fixture", scenario_token=token,
                    scene_id=token + "__0", iteration=0, seed_timestamp_us=10000000,
                    database_timestamp_range_us=[0, 20000000],
                    scenario_type="starting_left_turn", scenario_types=["starting_left_turn"]))
            self.groups.append(dict(group=group, candidates=candidates))
        data.write_json(self.plan_path, data.signed(dict(protocol="independent_recording_transfer_confirmation_v1",
            groups=self.groups, requested_size=2, selection_seed=20261001, model_seed=20260930,
            excluded_recordings=[], data_root=str(self.root), selection_rule="fixture")))
        self.runtime = dict(extract_scenario=make_pool, source_sha256={"extract.py": "fixture"},
                            past_time_horizon=2., future_time_horizon=3.)
        self.args = Args(plan=self.plan_path, output=self.root / "pools", project=self.root,
                         map_root=self.root / "maps", map_version="v1")

    def tearDown(self):
        self.temp.cleanup()

    def scenario(self, candidate, plan, args, runtime):
        # First candidate of each parent is N<=K; second has nonempty r1 shell.
        n = 18 if int(candidate["scenario_token"], 16) % 2 else 21
        anchor = 7000000
        return Args(token=candidate["scenario_token"], n=n, anchor=anchor,
                    get_time_point=lambda i: Args(time_us=anchor))

    def test_native_reuse_selection_resumes_and_freezes(self):
        with patch.object(extract, "native_runtime", return_value=self.runtime), patch.object(
                extract, "native_scenario", side_effect=self.scenario):
            state = extract.extract_pools(self.args)
            self.assertEqual(len(state["accepted"]), 2)
            self.assertEqual([r["status"] for r in state["attempts"]],
                             ["no_full_r1_shell_N_le_K", "accepted"] * 2)
            self.assertEqual(state["accepted"][0]["seed_minus_iteration_anchor_us"], 3000000)
            with patch.object(extract, "native_scenario", side_effect=AssertionError("must not rerun")):
                again = extract.extract_pools(self.args)
            self.assertEqual(len(again["accepted"]), 2)
        args = Args(plan=self.plan_path, pools=self.args.output, output=self.root / "panel", model_seed=20260930)
        panel = extract.freeze_panel(args)
        self.assertEqual(panel["total_r1_swaps"], 108)
        self.assertEqual(panel["seed"], 20260930)
        self.assertEqual(panel["selection_seed"], 20261001)
        self.assertEqual(panel["selected_recording_groups"], 2)
        self.assertFalse(panel["model_inference_performed"])
        self.assertEqual(extract.freeze_panel(args)["signature"], panel["signature"])

    def test_technical_error_stops_and_records_without_replacement(self):
        with patch.object(extract, "native_runtime", return_value=self.runtime), patch.object(
                extract, "native_scenario", side_effect=RuntimeError("map missing")):
            with self.assertRaises(RuntimeError):
                extract.extract_pools(self.args)
        state = data.verified(self.args.output / "extraction_audit.json")
        self.assertEqual(state["status"], "stopped_technical_error")
        self.assertEqual(len(state["attempts"]), 1)
        self.assertEqual(state["accepted"], [])
        with self.assertRaises(ValueError):
            extract.freeze_panel(Args(plan=self.plan_path, pools=self.args.output, output=self.root / "panel"))

    def test_changed_database_stops_before_native_call(self):
        self.database.write_bytes(b"changed")
        with patch.object(extract, "native_runtime", return_value=self.runtime), patch.object(
                extract, "native_scenario") as native:
            with self.assertRaises(ValueError):
                extract.extract_pools(self.args)
            native.assert_not_called()

    def test_builder_rejects_do_not_trigger_unrestricted_query(self):
        with patch.object(extract, "native_runtime", return_value=self.runtime), patch.object(
                extract, "native_scenario", return_value=None):
            with self.assertRaises(ValueError):
                extract.extract_pools(self.args)
        state = data.verified(self.args.output / "extraction_audit.json")
        self.assertEqual(state["status"], "insufficient_native_eligible_recordings")
        self.assertEqual(len(state["attempts"]), 4)
        self.assertEqual({r["status"] for r in state["attempts"]}, {"builder_not_returned"})

    def test_known_history_boundary_is_input_rejection(self):
        for group in self.groups:
            for row in group["candidates"]:
                row["database_timestamp_range_us"] = [6000000, 20000000]
        plan = data.verified(self.plan_path)
        plan.pop("signature")
        plan["groups"] = self.groups
        data.write_json(self.plan_path, data.signed(plan))
        with patch.object(extract, "native_runtime", return_value=self.runtime), patch.object(
                extract, "native_scenario", side_effect=self.scenario), patch.dict(
                self.runtime, {"extract_scenario": lambda *a: self.fail("must not extract outside history bounds")}):
            with self.assertRaises(ValueError):
                extract.extract_pools(self.args)
        state = data.verified(self.args.output / "extraction_audit.json")
        self.assertEqual({a["status"] for a in state["attempts"]}, {"history_future_outside_database_bounds"})


if __name__ == "__main__":
    unittest.main()
