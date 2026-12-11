import unittest

import numpy as np

from s3_actions.conditional_interface import ActionError, fit_cell_actions, geometric_median_2d, to_jsonable_actions


class MedianTests(unittest.TestCase):
    def test_collinear_odd_sample_median(self):
        result = geometric_median_2d([[0, 0], [2, 0], [4, 0]])
        np.testing.assert_allclose(result["point"], [2, 0], atol=1e-8)

    def test_repeated_points(self):
        result = geometric_median_2d([[1, 2], [1, 2], [1, 2]])
        self.assertEqual(result["status"], "converged_repeated")
        np.testing.assert_array_equal(result["point"], [1, 2])

    def test_two_points_reports_nonunique(self):
        result = geometric_median_2d([[0, 0], [2, 0]])
        self.assertTrue(result["nonunique"])
        np.testing.assert_array_equal(result["point"], [1, 0])

    def test_nonoptimal_coincident_start_converges_correctly(self):
        result = geometric_median_2d([[0, 0], [0, 100], [100, 0]])
        np.testing.assert_allclose(result["point"], [21.13248654, 21.13248654], atol=1e-5)

    def test_even_collinear_reports_nonunique(self):
        result = geometric_median_2d([[0, 0], [1, 0], [2, 0], [3, 0]])
        self.assertTrue(result["nonunique"])
        np.testing.assert_allclose(result["point"], [1.5, 0])

    def test_invalid_solver_controls_rejected(self):
        with self.assertRaises(ActionError):
            geometric_median_2d([[0, 0], [1, 1]], tolerance=float("inf"))
        with self.assertRaises(ActionError):
            geometric_median_2d([[0, 0], [1, 1]], max_iter=1.5)


class ActionTests(unittest.TestCase):
    def fixture(self):
        y = np.asarray([
            [[0.0, 0.0], [0.0, 2.0]],
            [[2.0, 0.0], [0.0, 4.0]],
            [[4.0, 0.0], [0.0, 6.0]],
        ])
        reconstruction = y + 1.0
        posterior = np.asarray([[0.0, 0.0], [2.0, 2.0], [4.0, 4.0]])
        return y, reconstruction, posterior

    def fit(self, **overrides):
        y, reconstruction, posterior = self.fixture()
        kwargs = dict(
            role="A", trajectories_y=y, reconstructions=reconstruction,
            posterior_means=posterior, cell_ids=["c", "c", "c"],
            source_record_ids=["r0", "r1", "r2"],
            decode_latents=lambda z: np.tile(z[:2], (2, 1)), n_min=3,
        )
        kwargs.update(overrides)
        return fit_cell_actions(**kwargs)

    def test_actions_and_units(self):
        result = self.fit()
        cell = result["cells"]["c"]
        np.testing.assert_array_equal(cell["a"], [[2, 0], [0, 4]])
        np.testing.assert_array_equal(cell["b_minus_a"], np.ones((2, 2)))
        np.testing.assert_array_equal(cell["u"], [[2, 0], [0, 4]])
        np.testing.assert_array_equal(cell["s"], [[2, 2], [2, 2]])
        self.assertAlmostEqual(cell["V_m2"], 8 / 3)
        self.assertAlmostEqual(cell["R_m2"], 2.0)
        self.assertEqual(result["unit_V_R"], "meters_squared")

    def test_non_A_role_rejected(self):
        with self.assertRaisesRegex(ActionError, "role A only"):
            self.fit(role="B")

    def test_low_occupancy_blocks(self):
        result = self.fit(n_min=4)
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")
        self.assertNotIn("c", result["cells"])
        self.assertEqual(result["excluded_cells"]["c"]["source_record_ids"], ["r0", "r1", "r2"])

    def test_empty_A_rejected(self):
        with self.assertRaisesRegex(ActionError, "empty"):
            fit_cell_actions(
                role="A", trajectories_y=np.empty((0, 30, 2)),
                reconstructions=np.empty((0, 30, 2)), posterior_means=np.empty((0, 8)),
                cell_ids=[], source_record_ids=[], decode_latents=lambda z: np.empty((30, 2)), n_min=1,
            )

    def test_mixed_low_occupancy_preserves_excluded_identity(self):
        y, reconstruction, posterior = self.fixture()
        result = self.fit(cell_ids=["c", "c", "d"], n_min=2)
        self.assertEqual(result["excluded_cells"]["d"]["n_c"], 1)
        self.assertEqual(result["excluded_cells"]["d"]["source_record_ids"], ["r2"])

    def test_duplicate_source_identity_rejected(self):
        with self.assertRaisesRegex(ActionError, "unique"):
            self.fit(source_record_ids=["r", "r", "r2"])

    def test_wrong_decoder_shape_rejected(self):
        with self.assertRaisesRegex(ActionError, "wrong trajectory shape"):
            self.fit(decode_latents=lambda z: np.zeros((3, 2)))

    def test_json_export_roundtrip(self):
        exported = to_jsonable_actions(self.fit())
        self.assertIsInstance(exported["cells"]["c"]["a"], list)


if __name__ == "__main__":
    unittest.main()
