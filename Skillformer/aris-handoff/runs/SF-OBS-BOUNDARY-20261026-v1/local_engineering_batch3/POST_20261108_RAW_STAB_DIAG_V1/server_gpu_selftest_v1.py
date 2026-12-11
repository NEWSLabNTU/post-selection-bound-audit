# -*- coding: utf-8 -*-
"""Server-side GPU self-test for native v4 / trainer v6 / recorder (synthetic data only; no dataset access).

Runs on the laboratory server with our own environment, from a mirrored copy of the local tree:
- the CPU-cheap unit tests of `test_raw_stab_diag_wsl_v1` (sampler, model v4, QK layer, attention validity,
  post-update checks including the device-grouping check, recorder, gates, entropy);
- the real-CUDA AdamW-layout test with a short ego_only v6 run;
- a short full-q v6 run on CUDA for each diagnostic variant B / L / Q with a recorder: 20 updates, diagnostics
  every 5 updates, rolling snapshots; it records peak GPU memory and time per update.

The slow CPU bit-for-bit training comparisons are not repeated here. They ran locally on the same torch version.

Footprint: at most 4 CPU threads; the remote command runs this under `nice -n 19` and `timeout`. The GPU part
runs only if at least `MIN_FREE_MIB` MiB are free. All outputs stay inside the test's own directory.
usage: python -I -B server_gpu_selftest_v1.py REPORT.json
"""
from __future__ import annotations

import json
import sys
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import torch  # noqa: E402

import test_raw_stab_diag_wsl_v1 as t  # noqa: E402

torch.set_num_threads(4)
MIN_FREE_MIB = 4096
CPU_TESTS = [
    "Sampler.test_sampler_equals_v2_batches",
    "ModelV4.test_mask_none_fix", "ModelV4.test_qk_layer_semantics_and_no_fast_path_bypass",
    "ModelV4.test_v4_standard_and_qk_keep_v3_parameters",
    "TrainerV6.test_variant_rules", "TrainerV6.test_post_update_finiteness",
    "TrainerV6.test_post_update_check_never_stacks_across_devices",
    "TrainerV6.test_attention_validity_irregular_padding_and_empty_lanes",
    "TrainerV6.test_entropy_fields_are_positive_entropy",
    "Recorder.test_files_cap_peak_and_io_errors", "Recorder.test_gate_table",
]
GPU_TESTS = ["TrainerV6.test_cuda_default_adamw_layout_and_short_training", "ServerGPU.test_full_q_variants_on_cuda"]


class ServerGPU(unittest.TestCase):
    def test_full_q_variants_on_cuda(self):
        cuda = torch.device("cuda")
        out = {}
        for variant, lr in (("B", 3e-4), ("L", 1e-4), ("Q", 3e-4)):
            args = t.data(learning_rate=lr, diagnostic_variant=variant, diagnostic_observation=True)
            args[8] = cuda
            memory = t.MemoryRecorder()
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
            started = time.monotonic()
            _, result = t.trainer6.train_s6(*args, recorder=memory, diag_every=5, snapshot_every=10)
            torch.cuda.synchronize()
            seconds = time.monotonic() - started
            self.assertEqual(len(result["losses"]), 20)
            self.assertTrue(all(isinstance(row["loss"], float) for row in result["losses"]))
            self.assertEqual([p["completed_updates"] for p in memory.snapshots["rolling"]], [10, 20])
            diag = next(row for row in memory.diagnostics if row["kind"] == "scheduled")
            self.assertEqual(len(diag["attention"]), 7)
            if variant == "Q":
                self.assertLessEqual(diag["attention"]["encoder.1.spacial"]["pooled"]["abs_logit"]["max"], 128 ** 0.5 + 1e-3)
            sampler = t.trainer6.restore_snapshot(memory.snapshots["rolling"][0], *t.trainer6.build(
                args[0], args[1], args[6], args[7], cuda))
            self.assertEqual(len(next(sampler)), 32)
            out[variant] = {"seconds_incl_20_V0_and_4_diagnostics": round(seconds, 2),
                            "peak_allocated_mib": torch.cuda.max_memory_allocated() // (1 << 20),
                            "peak_reserved_mib": torch.cuda.max_memory_reserved() // (1 << 20),
                            "step0_V0": result["step0_V0_ADE"], "final_loss": result["losses"][-1]["loss"],
                            "rescaled": result["gradient_norm_rescaled_count"],
                            "block1_abs_logit_max": diag["attention"]["encoder.1.spacial"]["pooled"]["abs_logit"]["max"],
                            "roadgraph_abs_logit_max": diag["attention"]["roadgraph.0"]["pooled"]["abs_logit"]["max"]}
        t.RESULTS["server_full_q_variants_on_cuda"] = out


def main(out_path):
    report = {"python": sys.version.split()[0], "torch": torch.__version__, "cuda_available": torch.cuda.is_available()}
    names = list(CPU_TESTS)
    if torch.cuda.is_available():
        free, total = torch.cuda.mem_get_info()
        report.update(device=torch.cuda.get_device_name(0), free_mib_before=free // (1 << 20),
                      total_mib=total // (1 << 20))
        if free // (1 << 20) >= MIN_FREE_MIB:
            names += GPU_TESTS
        else:
            report["gpu_tests_skipped"] = "free memory below %d MiB" % MIN_FREE_MIB
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for name in names:
        cls, method = name.split(".")
        suite.addTest((ServerGPU if cls == "ServerGPU" else getattr(t, cls))(method))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    report.update(status="PASS" if result.wasSuccessful() and torch.cuda.is_available()
                  and "gpu_tests_skipped" not in report else "FAIL",
                  tests_run=result.testsRun, failures=[str(c) + ": " + e[-1500:] for c, e in result.failures],
                  errors=[str(c) + ": " + e[-1500:] for c, e in result.errors],
                  skipped=[str(c) for c, _ in result.skipped], selected=names, results=t.RESULTS)
    text = json.dumps(report, indent=1, sort_keys=True, default=str)
    print(text)
    with open(out_path, "x", encoding="utf-8") as stream:
        stream.write(text + "\n")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
