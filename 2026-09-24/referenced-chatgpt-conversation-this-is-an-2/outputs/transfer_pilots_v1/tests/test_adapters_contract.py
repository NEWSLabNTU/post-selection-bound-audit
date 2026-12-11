"""Meaningful protocol tests: shapes, mode selection, and no target dependence."""
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from adapters import at_path, direct_xy


class DirectOutputContractTests(unittest.TestCase):
    def test_single_explicit_xy_channels(self):
        raw = np.arange(90, dtype=np.float64).reshape(1, 30, 3)
        spec = dict(output_contract="single_xy", trajectory_path=[], xy_channels=3)
        np.testing.assert_array_equal(direct_xy(raw, spec, 30), raw[..., :2])

    def test_multimodal_uses_highest_model_score(self):
        trajectories = np.zeros((1, 3, 30, 2))
        trajectories[:, 1] = 4.0
        trajectories[:, 2] = 9.0
        # Mode 0 would have the lowest error for zero GT, but GT is never an
        # argument. The highest model score must select mode 2.
        raw = (trajectories, np.asarray([[0.2, 0.1, 0.7]]))
        spec = dict(output_contract="multimodal_xy", trajectory_path=[0], score_path=[1], xy_channels=2)
        np.testing.assert_array_equal(direct_xy(raw, spec, 30), trajectories[:, 2])

    def test_nested_declared_tuple_dictionary_output(self):
        xy = np.ones((1, 30, 2))
        raw = ({"prediction": xy},)
        spec = dict(output_contract="single_xy", trajectory_path=[0, "prediction"], xy_channels=2)
        np.testing.assert_array_equal(direct_xy(raw, spec, 30), xy)

    def test_no_implicit_layout_guess(self):
        spec = dict(output_contract="single_xy", trajectory_path=[], xy_channels=2)
        for shape in [(30, 2), (1, 3, 30, 2), (1, 20, 2), (1, 30, 5)]:
            with self.subTest(shape=shape), self.assertRaises(ValueError):
                direct_xy(np.zeros(shape), spec, 30)

    def test_invalid_scores_are_rejected(self):
        spec = dict(output_contract="multimodal_xy", trajectory_path=[0], score_path=[1], xy_channels=2)
        for scores in [np.zeros(3), np.zeros((1, 2)), np.asarray([[0, np.nan, 1]])]:
            with self.subTest(shape=scores.shape), self.assertRaises(ValueError):
                direct_xy((np.zeros((1, 3, 30, 2)), scores), spec, 30)

    def test_missing_scores_or_path_rejected(self):
        with self.assertRaises(ValueError):
            direct_xy(np.zeros((1, 30, 2)), dict(output_contract="single_xy", xy_channels=2), 30)
        with self.assertRaises(ValueError):
            direct_xy(np.zeros((1, 2, 30, 2)), dict(output_contract="multimodal_xy", trajectory_path=[], xy_channels=2), 30)

    def test_nonfinite_trajectory_rejected(self):
        raw = np.zeros((1, 30, 2))
        raw[0, 3, 0] = np.inf
        with self.assertRaises(ValueError):
            direct_xy(raw, dict(output_contract="single_xy", trajectory_path=[], xy_channels=2), 30)

    def test_paths_cannot_index_tensor_axes(self):
        with self.assertRaises(ValueError):
            at_path(np.zeros((1, 30, 2)), [0])


if __name__ == "__main__":
    unittest.main()
