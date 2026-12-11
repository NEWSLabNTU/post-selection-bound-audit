import json
import sys
import tempfile
from pathlib import Path
from unittest import mock

FORMAL = Path(r"D:\Codex\NewsLab RTX5090\数据集\writer_adapter_2026-10-22")
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(FORMAL), str(HERE)]

from gate_s_runtime import GateSConfig, GateSCoordinator, run_recording


def main():
    cfg = GateSConfig.load(HERE / "GATE_S_CONFIG_CANDIDATE.json")
    with tempfile.TemporaryDirectory(dir=HERE) as td:
        root = Path(td) / "writer"
        c = GateSCoordinator(root, cfg)
        ledger_required = cfg.stage_peak_bound()["required_free_before_empty_stage_bytes"]
        runtime_required = cfg.reserve_free_bytes + cfg.stage_data_budget_bytes
        with mock.patch("adapter.bounded_writer.shutil.disk_usage") as usage:
            usage.return_value = mock.Mock(free=runtime_required)
            c._space_preflight(staged_file_bytes=0)
        print(json.dumps({
            "runtime_preflight_accepted_free": runtime_required,
            "ledger_required_free": ledger_required,
            "accepted_shortfall": ledger_required - runtime_required,
        }, sort_keys=True))

        state = c._read_state()
        original_replace = __import__("adapter.bounded_writer", fromlist=["os"]).os.replace
        try:
            with mock.patch("adapter.bounded_writer.os.replace", side_effect=OSError("synthetic replace failure")):
                for _ in range(3):
                    try:
                        c._write_state(state)
                    except OSError:
                        pass
            leftovers = sorted(p.name for p in root.glob(".budget_state.*.tmp"))
        finally:
            assert original_replace
        print(json.dumps({"orphan_state_tmp_count_after_3_failures": len(leftovers), "names": leftovers}, sort_keys=True))

    raw = json.loads((HERE / "GATE_S_CONFIG_CANDIDATE.json").read_text(encoding="utf-8"))
    raw.update({
        "max_recordings": 1,
        "stage_data_budget_bytes": 500000,
        "fixed_data_budget_bytes": 500000,
        "reserve_free_bytes": 1,
        "filesystem_allocation_quantum": 1,
        "manifest_hard_limit_bytes": 65536,
        "recording_hard_limit_bytes": 500000,
        "scenario_pickle_hard_limit_bytes": 100000,
        "summary_hard_limit_bytes": 20000,
        "mapping_hard_limit_bytes": 20000,
        "audit_log_hard_limit_bytes": 4096,
        "control_state_hard_limit_bytes": 16384,
    })
    cfg2_path = HERE / "repro_cfg.json"
    cfg2_path.write_text(json.dumps(raw), encoding="utf-8")
    cfg2 = GateSConfig.load(cfg2_path)
    with tempfile.TemporaryDirectory(dir=HERE) as td, mock.patch(
        "adapter.bounded_writer.shutil.disk_usage", return_value=mock.Mock(free=10**15)
    ):
        dest = run_recording(Path(td) / "writer", cfg2, "r", [(f"s{i}", {}) for i in range(5)], [])
        manifest = json.loads((dest / "recording_manifest.json").read_text(encoding="utf-8"))
        print(json.dumps({
            "claimed_max_artifacts": cfg2.max_artifacts_per_recording(),
            "actual_artifact_files_including_final_manifest": len(manifest["artifacts"]) + 1,
            "scenario_count": 5,
        }, sort_keys=True))
    cfg2_path.unlink()


if __name__ == "__main__":
    main()
