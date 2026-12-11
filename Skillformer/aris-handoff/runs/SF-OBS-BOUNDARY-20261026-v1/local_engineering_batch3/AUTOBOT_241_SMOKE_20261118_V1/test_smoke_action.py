"""Offline verification of the exact 241 launcher and source bundle."""
import hashlib
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from smoke_launch import source_payload, validate_success
from smoke_remote import AdmissionError, require_capacity, snapshot

HERE = Path(__file__).resolve().parent
PLAN = (HERE / "SMOKE_ACTION.json").read_bytes()
SHA = hashlib.sha256(PLAN).hexdigest()
ACTION = json.loads(PLAN)
CONFIG = ACTION["config"]


def sample_observation(free=5120):
    return dict(gpu_uuid=CONFIG["gpu_uuid"], gpu_name="NVIDIA GeForce RTX 5090", total_mib=32607,
                used_mib=32607-free, available_mib=free, utilization_pct=99,
                other_compute_processes=2, own_process_mib=None)


def perfect_events():
    def event(kind, **values):
        return dict(action_sha256=SHA, event=kind, **values)
    out = [event("admission", phase=p, observation=sample_observation()) for p in ("startup", "post_load")]
    out.append(event("runtime", device="cuda:0", torch=CONFIG["torch_version"], cuda="12.8",
                     capability=[12, 0], allocator="native", allocator_cap_mib=3072, tf32=False))
    for q in CONFIG["observations"]:
        for head in CONFIG["heads"]:
            out.append(event("cell_start", cell=[q, head]))
            m = dict(q=q, head=head, scope="SYNTHETIC_ENGINEERING_ONLY", device="cuda:0", dtype="torch.float32",
                     seed=CONFIG["seed"], batch_size=8, warmup_updates=5, timed_updates=20,
                     nonfinite_count=0, fixture_codec_frozen=head != "raw_waypoint", elapsed_seconds=2.0,
                     seconds_p50=0.1, seconds_p90=0.11, records_per_second=80.0,
                     peak_allocated_bytes=314572800, peak_reserved_bytes=419430400)
            out.append(event("cell_pass", cell=[q, head], observation=sample_observation(), measurement=m))
    out.append(event("complete", cells=9, updates=225))
    return out


def encode(events):
    return "\n".join(json.dumps(row) for row in events).encode()


class SmokeOfflineTest(unittest.TestCase):
    def test_valid_exact_results(self):
        self.assertEqual(validate_success(encode(perfect_events()), ACTION, SHA)["updates"], 225)

    def test_refuse_missing_cell_or_bad_peak(self):
        events = perfect_events()
        with self.assertRaisesRegex(ValueError, "event count"):
            validate_success(encode(events[:3] + events[5:]), ACTION, SHA)
        events[4]["measurement"]["peak_reserved_bytes"] = 4096 * 1024 ** 2
        with self.assertRaisesRegex(ValueError, "memory receipt"):
            validate_success(encode(events), ACTION, SHA)

    def test_admission_capacity_and_process_scope(self):
        with patch("smoke_remote.smi", side_effect=[
            [[CONFIG["gpu_uuid"], "NVIDIA GeForce RTX 5090", "32607", "27487", "5120", "99"]],
            [["41899", "23000"], ["41901", "3500"]],
        ]):
            obs = snapshot(CONFIG["gpu_uuid"])
        self.assertEqual(obs["other_compute_processes"], 2)
        self.assertNotIn("pid", obs)
        require_capacity(obs, 3072, 2048)
        with self.assertRaises(AdmissionError):
            require_capacity(sample_observation(5119), 3072, 2048)

    def test_bound_payload_compiles_and_loads_on_cpu(self):
        script = source_payload(ACTION, SHA)
        self.assertLess(len(script), 131072)
        compile(script, "<bound>", "exec")
        # The approved loader is exercised with the remote entry swapped for a CPU-only witness.
        base, call = script.rsplit(b"\nrun_remote(", 1)
        tail = b"""
def run_remote(action, action_sha, sources):
    load_sources(sources, action["bundle_sha256"])
    import torch
    from smoke_measure import prepare_fixture, measure_synthetic_cell
    torch.set_num_threads(1)
    c = action["config"]
    for q in c["observations"]:
        batch = prepare_fixture(q, c["seed"], 2)
        for head in c["heads"]:
            out = measure_synthetic_cell(q, head, torch.device("cpu"), seed=c["seed"],
                batch_size=2, warmup=0, timed_steps=1, fixture=batch)
            assert out["nonfinite_count"] == 0 and out["timed_updates"] == 1
    print("nine synthetic CPU cells")
"""
        result = subprocess.run(
            [ACTION["command_prefix"][0], "-I", "-S", "-B", "-u", "-"],
            input=base + tail + b"\nrun_remote(" + call, capture_output=True, timeout=40,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode(errors="replace"))
        self.assertIn(b"nine synthetic CPU cells", result.stdout)


if __name__ == "__main__":
    unittest.main()
