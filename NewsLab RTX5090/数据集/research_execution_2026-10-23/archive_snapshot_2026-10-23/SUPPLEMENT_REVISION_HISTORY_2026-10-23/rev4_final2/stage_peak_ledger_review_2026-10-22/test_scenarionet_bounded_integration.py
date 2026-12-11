import json
import ast
import importlib.util
import pickle
import sys
import tempfile
import types
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADAPTER_ROOT = HERE.parent / "adapter_candidate_rev4"
sys.path.insert(0, str(ADAPTER_ROOT))
sys.path.insert(0, str(HERE))

from gate_s_runtime import GateSConfig, GateSCoordinator
from scenarionet_bounded_integration import (
    run_scenarionet_converter_recording,
    write_to_directory,
    write_to_directory_single_worker,
)


class FakeScenario(dict):
    def to_dict(self):
        return dict(self)


class FakeSD:
    ID = "id"
    METADATA = "metadata"
    updated = []

    @staticmethod
    def get_export_file_name(dataset_name, dataset_version, scenario_id):
        return f"sd_{dataset_name}_{dataset_version}_{scenario_id}.pkl"

    @classmethod
    def update_summaries(cls, value):
        cls.updated.append(value[cls.ID])

    @staticmethod
    def sanity_check(value, check_self_type=True):
        if not isinstance(value, dict) or not check_self_type:
            raise AssertionError("bad synthetic scenario")


def fake_convert(source, version, bias=0):
    return FakeScenario(id=str(source), metadata={"version": version}, payload=source + bias)


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        raw = json.loads((HERE / "GATE_S_CONFIG_CANDIDATE.json").read_text(encoding="utf-8"))
        raw.update({
            "max_recordings": 1,
            "stage_data_budget_bytes": 160000,
            "fixed_data_budget_bytes": 200000,
            "reserve_free_bytes": 1,
            "manifest_hard_limit_bytes": 8192,
            "recording_hard_limit_bytes": 160000,
            "scenario_pickle_hard_limit_bytes": 30000,
            "summary_hard_limit_bytes": 8000,
            "mapping_hard_limit_bytes": 8000,
            "audit_log_hard_limit_bytes": 4096,
            "control_state_hard_limit_bytes": 16384,
            "writer_allocation_hard_limit_bytes": 1000000,
            "directory_entry_allocation_upper_bound_bytes": 8192,
        })
        raw.pop("status", None)
        scratch = HERE / "_integration_tmp"
        scratch.mkdir(exist_ok=True)
        self.dir = Path(tempfile.mkdtemp(dir=scratch))
        cfg_path = self.dir / "cfg.json"
        cfg_path.write_text(json.dumps(raw), encoding="utf-8")
        self.cfg = GateSConfig.load(cfg_path)
        self.root = self.dir / "writer"
        FakeSD.updated = []

    def test_real_named_entry_preserves_materialized_semantics(self):
        out = run_scenarionet_converter_recording(
            self.root,
            self.cfg,
            "r1",
            fake_convert,
            [1, 2],
            "v1",
            "nuplan",
            scenario_description=FakeSD,
            audit_events=[{"event": "synthetic-entry"}],
            bias=10,
        )
        self.assertFalse((self.root / "r1_tmp").exists())
        self.assertTrue((out / "control" / "audit.jsonl").is_file())
        with open(out / "dataset_summary.pkl", "rb") as h:
            summary = pickle.load(h)
        with open(out / "dataset_mapping.pkl", "rb") as h:
            mapping = pickle.load(h)
        keys = [FakeSD.get_export_file_name("nuplan", "v1", str(i)) for i in (1, 2)]
        self.assertEqual(set(summary), set(keys))
        self.assertEqual(set(mapping), set(keys))
        rows = []
        for key in keys:
            # This is the exact ScenarioNet loader contract:
            # dataset_path / mapping[scenario_file_name] / scenario_file_name.
            with open(out / mapping[key] / key, "rb") as h:
                rows.append(pickle.load(h))
        self.assertEqual([row["payload"] for row in rows], [11, 12])
        self.assertEqual(FakeSD.updated, ["1", "2"])

    def test_operational_entry_enforces_stage_count(self):
        run_scenarionet_converter_recording(
            self.root, self.cfg, "r1", fake_convert, [], "v1", "nuplan",
            scenario_description=FakeSD, audit_events=[]
        )
        with self.assertRaises(Exception):
            run_scenarionet_converter_recording(
                self.root, self.cfg, "r2", fake_convert, [], "v1", "nuplan",
                scenario_description=FakeSD, audit_events=[]
            )

    def test_operational_runner_calls_patched_upstream_public_entry(self):
        stubs = {
            "metadrive": types.ModuleType("metadrive"),
            "metadrive.scenario": types.ModuleType("metadrive.scenario"),
            "scenarionet": types.ModuleType("scenarionet"),
            "scenarionet.builder": types.ModuleType("scenarionet.builder"),
            "scenarionet.builder.utils": types.ModuleType("scenarionet.builder.utils"),
            "scenarionet.common_utils": types.ModuleType("scenarionet.common_utils"),
            "scenarionet.converter": types.ModuleType("scenarionet.converter"),
            "scenarionet.converter.pg": types.ModuleType("scenarionet.converter.pg"),
            "scenarionet.converter.pg.utils": types.ModuleType("scenarionet.converter.pg.utils"),
        }
        stubs["metadrive.scenario"].ScenarioDescription = FakeSD
        stubs["scenarionet.builder.utils"].merge_database = lambda *a, **k: None
        stubs["scenarionet.common_utils"].save_summary_and_mapping = lambda *a, **k: None
        stubs["scenarionet.converter.pg.utils"].convert_pg_scenario = object()
        stubs["scenarionet.converter.pg.utils"].make_env = lambda *a, **k: None
        saved = {name: sys.modules.get(name) for name in stubs}
        sys.modules.update(stubs)
        try:
            spec = importlib.util.spec_from_file_location(
                "scenario_utils_candidate_runtime", HERE / "scenario_utils_candidate.py"
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            out = run_scenarionet_converter_recording(
                self.root, self.cfg, "r1", fake_convert, [3], "v1", "nuplan",
                scenario_description=FakeSD,
                audit_events=[{"event": "patched-public-entry"}],
                writer_entry=module.write_to_directory,
            )
            self.assertTrue((out / "dataset_summary.pkl").is_file())
            self.assertFalse((self.root / "r1_tmp").exists())
        finally:
            for name, prior in saved.items():
                if prior is None:
                    sys.modules.pop(name, None)
                else:
                    sys.modules[name] = prior

    def test_public_entry_requires_bounded_transaction_and_single_worker(self):
        common = dict(
            convert_func=fake_convert,
            scenarios=[],
            output_path="forbidden",
            dataset_version="v1",
            dataset_name="nuplan",
            scenario_description=FakeSD,
            scenario_hard_limit_bytes=self.cfg.scenario_pickle_hard_limit_bytes,
            summary_hard_limit_bytes=self.cfg.summary_hard_limit_bytes,
            mapping_hard_limit_bytes=self.cfg.mapping_hard_limit_bytes,
        )
        with self.assertRaises(ValueError):
            write_to_directory(**common)
        c = GateSCoordinator(self.root, self.cfg)
        tx = c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)
        with self.assertRaises(ValueError):
            write_to_directory(**common, bounded_transaction=tx, num_workers=2)

    def test_reviewed_residue_release_requires_external_disposition(self):
        c = GateSCoordinator(self.root, self.cfg)
        tx = c.begin_recording("r1", self.cfg.recording_hard_limit_bytes)
        with self.assertRaises(Exception):
            c.release_reviewed_reservation(tx.token)
        # Synthetic operator disposition; the runtime itself performs no delete.
        tx.staging_dir.rmdir()
        c.release_reviewed_reservation(tx.token)
        self.assertEqual(c.failed_reservations(), {})

    def test_patched_real_entry_returns_before_legacy_writer(self):
        tree = ast.parse((HERE / "scenario_utils_candidate.py").read_text(encoding="utf-8"))
        funcs = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
        public = funcs["write_to_directory"]
        worker = funcs["write_to_directory_single_worker"]
        self.assertIsInstance(public.body[0], ast.Return)
        self.assertIsInstance(worker.body[0], ast.If)
        self.assertIsInstance(worker.body[1], ast.Return)
        legacy_calls = [
            node for node in ast.walk(worker)
            if isinstance(node, ast.Attribute) and node.attr in {"makedirs", "dump"}
        ]
        self.assertTrue(legacy_calls, "fixture must still contain unreachable upstream writer code")


if __name__ == "__main__":
    unittest.main()
