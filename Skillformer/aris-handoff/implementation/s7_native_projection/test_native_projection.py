import copy
import inspect
import json
import unittest

import numpy as np
import torch

from s7_native_projection.native_projection import (
    NativeProjectionError, freeze_prediction_set, run_native_projection,
    score_frozen_prediction_set, score_native_pairs,
)


class RankTwoDecoder(torch.nn.Module):
    """Decoder range is the plane spanned by two fixed [2,2] trajectories."""

    def __init__(self):
        super().__init__()
        basis = torch.tensor([[1.0, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 1.0]]).T
        self.basis = torch.nn.Parameter(basis)

    def forward(self, z):
        return (self.basis @ z).reshape(2, 2)


RAW_RUN = {
    "run_id": "full__raw_waypoint__seed7__trialT", "q": "full", "head": "raw_waypoint", "seed": 7,
    "codec_id": "NO_PHYSICAL_CODEC", "trial": "T", "scene_encoder_sha256": "0" * 64,
}


def predictions():
    return [
        {"record_id": 1, "parent_log_id": "log-a", "prediction": np.asarray([[1.0, 2.0], [1.0, 2.0]])},
        {"record_id": 2, "parent_log_id": "log-b", "prediction": np.asarray([[0.0, 0.0], [2.0, 0.0]])},
    ]


def project(records=None, **overrides):
    kwargs = {
        "mode": "engineering", "run_identity": RAW_RUN, "projection_codec_id": "codec-1", "records": records or predictions(),
        "decoder": RankTwoDecoder(), "encode_raw_prediction": lambda raw: np.zeros(2),
        "global_posterior_mean": np.ones(2), "gaussian_count": 2, "gaussian_seed": 5,
        "gaussian_mean": 0.0, "gaussian_std": 1.0, "dedup_tolerance": 1e-8,
        "method": "lbfgs", "learning_rate": 1.0, "max_iter": 50,
        "objective_tolerance": 1e-12, "gradient_tolerance": 1e-8,
    }
    kwargs.update(overrides)
    return run_native_projection(**kwargs)


class NativeProjectionTests(unittest.TestCase):
    def test_no_target_argument_and_target_fields_rejected(self):
        self.assertNotIn("targets", inspect.signature(run_native_projection).parameters)
        for field in ("target", "future", "labels"):
            bad = predictions()
            bad[0][field] = np.zeros((2, 2))
            with self.assertRaises(NativeProjectionError):
                project(bad)

    def test_projection_matches_least_squares_and_start_pool(self):
        artifact = project()
        record = artifact["records"][1]
        self.assertEqual(record["status"], "valid")
        self.assertEqual(record["requested_start_count"], 4)
        # Range = {[[x, y], [x, y]]}; least-squares projection averages both rows.
        np.testing.assert_allclose(record["projected_trajectory"], [[1.0, 0.0], [1.0, 0.0]], atol=1e-5)
        self.assertTrue(record["decoder_parameters_unchanged"])
        first = artifact["records"][0]["projection"]["start_results"]
        second = record["projection"]["start_results"]
        self.assertEqual([item["initial_latent"] for item in first[2:]], [item["initial_latent"] for item in second[2:]])

    def test_raw_head_only_and_formal_locked(self):
        with self.assertRaises(NativeProjectionError):
            project(run_identity=dict(RAW_RUN, head="output_only_frozen_D"))
        with self.assertRaises(NativeProjectionError):
            project(mode="formal")

    def test_solver_config_errors_raise_before_any_record(self):
        for bad in ({"learning_rate": 0.0}, {"max_iter": 0}, {"gaussian_count": -1}, {"gaussian_std": 0.0}, {"method": "sgd"}):
            with self.assertRaises(NativeProjectionError):
                project(**bad)
        for codec in ("", "NO_PHYSICAL_CODEC"):
            with self.assertRaises(NativeProjectionError):
                project(projection_codec_id=codec)
        with self.assertRaises(NativeProjectionError):
            project(run_identity=dict(RAW_RUN, codec_id="codec-2"))

    def test_scoring_role_b_is_locked_and_codec_is_recorded(self):
        artifact = project()
        self.assertEqual(artifact["projection_codec_id"], "codec-1")
        with self.assertRaises(NativeProjectionError):
            score_native_pairs(artifact=artifact, targets={}, expected_digest=artifact["frozen_digest"], scoring_role="B")

    def test_nonconverged_projection_is_counted_not_paired(self):
        artifact = project(method="adam", learning_rate=1e-4, max_iter=2, objective_tolerance=0.0, gradient_tolerance=0.0)
        self.assertEqual(artifact["status_counts"], {"projection_not_converged": 2})
        targets = {1: np.zeros((2, 2)), 2: np.zeros((2, 2))}
        scores = score_native_pairs(artifact=artifact, targets=targets, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC")
        self.assertEqual(scores["coverage"]["paired_records"], 0)
        self.assertEqual(scores["coverage"]["raw_scored_records"], 2)
        self.assertIsNotNone(scores["raw_all"]["ade"])

    def test_nonfinite_raw_prediction_is_recorded(self):
        records = predictions()
        records[0]["prediction"] = np.full((2, 2), np.nan)
        artifact = project(records)
        self.assertEqual(artifact["records"][0]["status"], "raw_prediction_nonfinite")
        json.dumps(artifact, allow_nan=False)


class FreezeScoringTests(unittest.TestCase):
    def test_pair_sign_and_population(self):
        artifact = project()
        targets = {1: np.asarray([[1.0, 2.0], [1.0, 2.0]]), 2: np.asarray([[1.0, 0.0], [1.0, 0.0]])}
        scores = score_native_pairs(artifact=artifact, targets=targets, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC")
        rows = {row["record_id"]: row for row in scores["per_record"]}
        self.assertAlmostEqual(rows[2]["projected_minus_raw"]["ade"], -1.0, places=5)
        self.assertAlmostEqual(rows[1]["projected_minus_raw"]["ade"], 0.0, places=5)
        self.assertEqual(scores["coverage"]["paired_records"], 2)

    def test_tampering_or_unrecorded_digest_refuses_scoring(self):
        artifact = project()
        tampered = copy.deepcopy(artifact)
        tampered["records"][0]["projected_trajectory"][0][0] += 1.0
        with self.assertRaises(NativeProjectionError):
            score_native_pairs(artifact=tampered, targets={}, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC")
        with self.assertRaises(NativeProjectionError):
            score_native_pairs(artifact=artifact, targets={}, expected_digest="", scoring_role="SYNTHETIC")
        claimed = dict(artifact, target_read=True)
        with self.assertRaises(NativeProjectionError):
            score_native_pairs(artifact=claimed, targets={}, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC")

    def test_digest_survives_json_round_trip(self):
        artifact = project()
        reloaded = json.loads(json.dumps(artifact))
        score_native_pairs(artifact=reloaded, targets={}, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC")

    def test_head_prediction_set_round_trip_and_missing_targets(self):
        identity = dict(RAW_RUN, head="output_only_frozen_D", codec_id="codec-1", run_id="x")
        artifact = freeze_prediction_set(mode="engineering", run_identity=identity, records=predictions())
        scores = score_frozen_prediction_set(
            artifact=artifact, targets={1: np.zeros((2, 2)), 99: np.zeros((2, 2))}, expected_digest=artifact["frozen_digest"],
            scoring_role="SYNTHETIC",
        )
        self.assertEqual(scores["coverage"]["by_status"], {"missing_target": 1, "scored": 1})
        self.assertEqual(scores["coverage"]["targets_without_prediction"], 1)
        self.assertAlmostEqual(scores["summary"]["ade"], np.sqrt(5.0))

    def test_run_identity_must_be_exact(self):
        with self.assertRaises(NativeProjectionError):
            freeze_prediction_set(mode="engineering", run_identity=dict(RAW_RUN, extra="x"), records=predictions())


if __name__ == "__main__":
    unittest.main()
