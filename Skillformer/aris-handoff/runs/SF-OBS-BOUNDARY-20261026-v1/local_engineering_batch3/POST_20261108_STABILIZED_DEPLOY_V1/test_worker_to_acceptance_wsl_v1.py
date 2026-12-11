"""Real run v10 worker outputs checked by the acceptance-side validators (stabilization_artifacts_v1).

Closes the gap between the worker and readback acceptance: the request carries the codec pin for
both heads (as the real drafts do); raw must record codec None, output_only the loaded codec SHA.
/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_worker_to_acceptance_wsl_v1.py [REPORT.json]
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261106_SHARED_GPU_V1")]
import test_worker_layer_wsl_v1 as worker  # noqa: E402  (sets the training paths, CPU threads)
import stabilization_artifacts_v1 as art  # noqa: E402

CODEC = {"sha256": "c" * 64, "path": "/synthetic/checkpoint.pt"}
PREREG = "fixture-prereg"
REPORT = {}


def run(output, head, fail_at=None):
    scope, data = worker.scope_for(output)
    scope["request"]["codec"] = dict(CODEC)
    scope["request"]["training"]["head"] = head
    with patch.object(worker.native, "native_types", return_value=({"TrajectoryVAE": lambda: None}, None)), \
            patch.object(worker.run, "load_d0_v0", return_value=data), patch.object(worker.run, "check_budget"), \
            patch.object(worker.run, "load_codec_checkpoint", return_value=object()) as loaded, \
            patch.multiple(worker.trainer, SceneModel=worker.make_model(fail_at), pack_inputs=worker.pack), \
            patch.object(worker.legacy, "pack_inputs", worker.pack):
        try:
            return worker.run.training_worker(scope, None), loaded.call_count, scope["request"]
        except ValueError as exc:
            return exc, loaded.call_count, scope["request"]


class WorkerToAcceptance(unittest.TestCase):
    def check_success(self, head, stage, codec_loads, codec_sha):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "out"
            result, loads, request = run(output, head)
            self.assertEqual(result["status"], "CANDIDATE_WRITTEN")
            self.assertEqual(loads, codec_loads)
            provenance = json.loads((output / "provenance.json").read_bytes())
            log = output / art.LOG
            art.validate_log(provenance, log.read_bytes() if log.exists() else None)
            art.validate_curve(provenance["result"], provenance["training_request"], stage)
            curve_raw = (output / art.CURVE).read_bytes()
            checkpoint_sha = hashlib.sha256((output / "checkpoint.pt").read_bytes()).hexdigest()
            curve = art.validate_prefix_success(provenance, curve_raw, checkpoint_sha, PREREG)
            self.assertEqual(curve["identity"]["codec_sha256"], codec_sha)
            # adversarial: each identity field, the pin and the checkpoint SHA must be bound
            for key in ("attempt_id", "q", "seed", "learning_rate", "updates", "codec_sha256", "head"):
                changed = copy.deepcopy(provenance)
                if key == "attempt_id":
                    changed["attempt_id"] = "other"
                elif key == "codec_sha256":
                    changed["training_request"]["head"] = "raw_waypoint" if codec_sha else "output_only_frozen_D"
                else:
                    changed["training_request"][key] = {"q": "half", "seed": 7, "learning_rate": 1e-4,
                                                        "updates": 60, "head": "raw_waypoint" if codec_sha
                                                        else "output_only_frozen_D"}[key]
                with self.assertRaises(ValueError, msg=key):
                    art.validate_prefix_success(changed, curve_raw, checkpoint_sha, PREREG)
            with self.assertRaises(ValueError):
                art.validate_prefix_success(provenance, curve_raw, "0" * 64, PREREG)
            with self.assertRaises(ValueError):
                art.validate_prefix_success(provenance, curve_raw, checkpoint_sha, "other-prereg")
            with self.assertRaises(ValueError):
                art.validate_prefix_success(provenance, curve_raw.replace(b'"V0_ADE":', b'"V0_ADE": ', 1),
                                            checkpoint_sha, PREREG)
            with self.assertRaises((ValueError, KeyError, TypeError)):
                art.validate_curve(provenance["result"], provenance["training_request"],
                                   "raw" if stage == "output_only" else "output_only")
            REPORT[stage + "_success"] = {"codec_loads": loads, "identity_codec_sha256": codec_sha,
                                          "validations": len(curve["validations"]),
                                          "rescaled": provenance["result"]["gradient_norm_rescaled_count"]}
            return request

    def test_raw_success_with_codec_pin_in_request(self):
        request = self.check_success("raw_waypoint", "raw", 0, None)
        self.assertIn("codec", request)

    def test_output_only_success_records_loaded_codec(self):
        self.check_success("output_only_frozen_D", "output_only", 1, CODEC["sha256"])

    def test_failure_evidence_validates(self):
        for head, stage in (("raw_waypoint", "raw"), ("output_only_frozen_D", "output_only")):
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "out"
                error, _, request = run(output, head, fail_at=12)
                self.assertIsInstance(error, ValueError)
                curve_raw = (output / art.CURVE).read_bytes()
                failure_raw = (output / art.FAILURE).read_bytes()
                summary = art.validate_prefix_failure(curve_raw, failure_raw, request["training"], PREREG,
                                                      request["attempt_id"], request["codec"])
                self.assertEqual(summary["failure_record"]["phase"], "training")
                self.assertEqual(summary["prefix_curve"]["validations"], summary["failure_record"]["validations"])
                art.validate_events((output / art.LOG).read_bytes(), request["training"]["updates"])
                shorter = json.loads(curve_raw)
                shorter["validations"] = shorter["validations"][:-2]  # lags by two: impossible
                best = min(shorter["validations"], key=lambda item: item["V0_ADE"])
                shorter.update(best_update=best["update"], best_V0_ADE=best["V0_ADE"])
                shorter["checkpoint"] = dict(shorter["checkpoint"], best_update=best["update"],
                                             name="prefix_best_checkpoint_u%d.pt" % best["update"])
                for pair in ((curve_raw.replace(b'"CALIBRATION_PREFIX_ONLY"', b'"OTHER"'), failure_raw),
                             (curve_raw, failure_raw.replace(b'"FAILED_RUN_PROGRESS"', b'"OTHER"')),
                             (art.canonical(shorter), failure_raw)):
                    with self.assertRaises(ValueError):
                        art.validate_prefix_failure(*pair, request["training"], PREREG, request["attempt_id"],
                                                    request["codec"])
                with self.assertRaises(ValueError):  # curve from another attempt
                    art.validate_prefix_failure(curve_raw, None, request["training"], PREREG, "other",
                                                request["codec"])
                REPORT[stage + "_failure"] = summary


if __name__ == "__main__":
    assert sys.executable == "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python", sys.executable
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    REPORT.update(status="PASS" if program.result.wasSuccessful() else "FAIL", python=sys.version.split()[0])
    text = json.dumps(REPORT, indent=1, sort_keys=True, default=str)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
