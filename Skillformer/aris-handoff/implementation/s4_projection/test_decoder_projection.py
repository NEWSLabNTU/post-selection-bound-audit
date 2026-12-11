import unittest

import numpy as np
import torch

from s4_projection.decoder_projection import (
    ProjectionError, build_cell_start_pool, build_native_start_pool,
    project_trajectory, to_jsonable_projection,
)


class LinearDecoder(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.weight = torch.nn.Parameter(torch.eye(4))

    def forward(self, z):
        return (self.weight @ z).reshape(2, 2)


class StartPoolTests(unittest.TestCase):
    def test_cell_pool_count_and_dedup_ledger(self):
        posterior = np.asarray([[0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 1]], dtype=np.float32)
        pool = build_cell_start_pool(
            posterior, target_a=np.zeros((2, 2), dtype=np.float32),
            encode_target_a=lambda target: np.zeros(4), gaussian_count=2, gaussian_seed=7,
        )
        self.assertEqual(pool["requested_count"], 7)
        self.assertEqual(pool["expected_requested_count"], 7)
        self.assertLess(pool["unique_count"], pool["requested_count"])
        self.assertEqual(len(pool["requested_to_unique"]), 7)

    def test_native_pool_is_R_plus_two(self):
        pool = build_native_start_pool(
            raw_prediction=np.zeros((2, 2)), encode_raw_prediction=lambda raw: np.zeros(2),
            global_posterior_mean=np.ones(2), gaussian_count=3, gaussian_seed=4,
        )
        self.assertEqual(pool["requested_count"], 5)

    def test_native_dedup_tolerance_is_validated(self):
        with self.assertRaises(ProjectionError):
            build_native_start_pool(
                raw_prediction=np.zeros((2, 2)), encode_raw_prediction=lambda raw: np.zeros(2),
                global_posterior_mean=np.ones(2), gaussian_count=0, gaussian_seed=4,
                dedup_tolerance=float("inf"),
            )


class ProjectionTests(unittest.TestCase):
    def pool(self):
        return build_native_start_pool(
            raw_prediction=np.zeros((2, 2)), encode_raw_prediction=lambda raw: np.zeros(4),
            global_posterior_mean=np.full(4, 2), gaussian_count=1, gaussian_seed=2,
        )

    def project(self, method="adam", objective="squared_frobenius_over_h", target_kind="raw_prediction", target=None, decoder=None, **overrides):
        if target is None:
            target = np.asarray([[1, 2], [3, 4]], dtype=np.float32)
        kwargs = dict(
            decoder=decoder or LinearDecoder(), target=target,
            start_pool=self.pool(), objective=objective, method=method,
            learning_rate=0.2 if method == "adam" else 1.0, max_iter=100,
            objective_tolerance=1e-10, gradient_tolerance=1e-6,
            role="engineering" if target_kind == "raw_prediction" else "A", target_kind=target_kind,
        )
        kwargs.update(overrides)
        return project_trajectory(**kwargs)

    def test_adam_squared_projection_and_decoder_freeze(self):
        result = self.project()
        self.assertTrue(result["decoder_parameters_unchanged"])
        self.assertFalse(result["latent_box_used"])
        self.assertLess(result["best_objective"], 1e-3)

    def test_lbfgs_projection(self):
        result = self.project(method="lbfgs")
        self.assertLess(result["best_objective"], 1e-6)

    def test_v_uses_A_sample_ade(self):
        samples = np.asarray([[[0, 0], [0, 0]], [[0, 0], [0, 0]], [[10, 0], [10, 0]]], dtype=np.float32)
        result = self.project(objective="mean_A_ade", target_kind="A_samples_for_v", target=samples)
        self.assertTrue(np.isfinite(result["best_objective"]))

    def test_role_B_is_rejected(self):
        with self.assertRaisesRegex(ProjectionError, "role B"):
            project_trajectory(
                LinearDecoder(), target=np.zeros((3, 2, 2)), start_pool=self.pool(),
                objective="mean_A_ade", method="adam", learning_rate=0.1, max_iter=2,
                objective_tolerance=0, gradient_tolerance=0, role="B", target_kind="A_samples_for_v",
            )

    def test_a_target_requires_A(self):
        with self.assertRaisesRegex(ProjectionError, "role A"):
            project_trajectory(
                LinearDecoder(), target=np.zeros((2, 2)), start_pool=self.pool(),
                objective="squared_frobenius_over_h", method="adam", learning_rate=0.1, max_iter=2,
                objective_tolerance=0, gradient_tolerance=0, role="V0", target_kind="a",
            )

    def test_json_export(self):
        exported = to_jsonable_projection(self.project(method="lbfgs"))
        self.assertIsInstance(exported["best_latent"], list)

    def test_best_visited_not_only_final(self):
        pool = {
            "requested_count": 1,
            "requested_to_unique": [{"requested_index": 0, "label": "x", "unique_index": 0}],
            "unique_starts": [{"latent": np.ones(4, dtype=np.float32), "source_labels": ["x"]}],
        }
        result = self.project(
            target=np.zeros((2, 2)), start_pool=pool, learning_rate=10.0,
            max_iter=1, objective_tolerance=0, gradient_tolerance=0,
        )
        self.assertAlmostEqual(result["best_objective"], 2.0)

    def test_float64_decoder_supported(self):
        result = self.project(decoder=LinearDecoder().double(), method="lbfgs")
        self.assertEqual(result["decoder_dtype"], "torch.float64")

    def test_one_failed_start_does_not_abort_pool(self):
        class SelectiveDecoder(torch.nn.Module):
            def forward(self, z):
                if z[0] < 0:
                    raise RuntimeError("bad start")
                return z.reshape(2, 2)
        pool = {
            "requested_count": 2,
            "requested_to_unique": [
                {"requested_index": 0, "label": "bad", "unique_index": 0},
                {"requested_index": 1, "label": "good", "unique_index": 1},
            ],
            "unique_starts": [
                {"latent": -np.ones(4, dtype=np.float32), "source_labels": ["bad"]},
                {"latent": np.ones(4, dtype=np.float32), "source_labels": ["good"]},
            ],
        }
        result = self.project(decoder=SelectiveDecoder(), start_pool=pool, target=np.zeros((2, 2)), max_iter=2)
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")
        self.assertEqual(result["failure_count"], 1)
        to_jsonable_projection(result)

    def test_native_rejects_ade(self):
        with self.assertRaisesRegex(ProjectionError, "native raw"):
            self.project(objective="mean_A_ade", target=np.zeros((2, 2, 2)), target_kind="raw_prediction")

    def test_all_failed_starts_return_blocked_ledger(self):
        class BrokenDecoder(torch.nn.Module):
            def forward(self, z):
                raise RuntimeError("always broken")
        result = self.project(decoder=BrokenDecoder(), max_iter=1)
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")
        self.assertIsNone(result["best_objective"])
        self.assertEqual(result["failure_count"], result["unique_start_count"])
        to_jsonable_projection(result)

    def test_large_float32_gradient_norm_is_recorded_finitely(self):
        class HugeDecoder(torch.nn.Module):
            def forward(self, z):
                return (z * 1e10).reshape(2, 2)
        result = self.project(decoder=HugeDecoder(), target=np.zeros((2, 2)), max_iter=1)
        norms = [
            entry["gradient_norm"] for start in result["start_results"]
            for entry in start["trace"] if "gradient_norm" in entry
        ]
        self.assertTrue(norms and all(np.isfinite(value) for value in norms))
        to_jsonable_projection(result)


if __name__ == "__main__":
    unittest.main()
