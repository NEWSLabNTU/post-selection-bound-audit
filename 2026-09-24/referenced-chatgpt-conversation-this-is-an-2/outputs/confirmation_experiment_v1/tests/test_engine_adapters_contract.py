"""Meaningful protocol tests: shapes, mode selection, and no target dependence."""
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from confirmation_experiment_v1._engine.adapters import at_path, direct_xy, prediction_call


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


class NativeTopScoreSingletonTests(unittest.TestCase):
    @staticmethod
    def specification(**changes):
        spec = dict(output_contract="top_score_singleton_xy", trajectory_path=[],
                    xy_channels=5, predict_kwargs={"num_query": 1})
        spec.update(changes)
        return spec

    def test_five_channel_native_output_preserves_xy_means(self):
        raw = np.arange(150, dtype=np.float32).reshape(1, 1, 30, 5)
        result = direct_xy(raw, self.specification(), 30)
        self.assertEqual(result.shape, (1, 30, 2))
        self.assertEqual(result.dtype, np.float64)
        np.testing.assert_array_equal(result, raw[:, 0, :, :2])

    def test_future_data_cannot_change_already_selected_native_mode(self):
        prediction = np.full((1, 1, 30, 5), 4.0)
        spec = self.specification(trajectory_path=["prediction"])
        # The native top-score choice has already happened. Extra future data
        # in the enclosing output cannot be used to pick a lower-error mode.
        outputs = [dict(prediction=prediction, future=np.zeros((1, 30, 2))),
                   dict(prediction=prediction, future=np.full((1, 30, 2), 100.0))]
        for raw in outputs:
            np.testing.assert_array_equal(direct_xy(raw, spec, 30), prediction[:, 0, :, :2])
        with self.assertRaises(TypeError):
            direct_xy(prediction, self.specification(), 30,
                      ground_truth=np.zeros((1, 30, 2)))

    def test_contract_does_not_guess_or_squeeze_mode_axes(self):
        shapes = [(1, 30, 5), (1, 2, 30, 5), (2, 1, 30, 5),
                  (1, 1, 20, 5), (1, 1, 30, 2)]
        for shape in shapes:
            with self.subTest(shape=shape), self.assertRaises(ValueError):
                direct_xy(np.zeros(shape), self.specification(), 30)

    def test_singleton_axis_without_exact_top_score_call_is_rejected(self):
        invalid = [None, [], {}, {"num_query": True}, {"num_query": False},
                   {"num_query": 0}, {"num_query": 2}, {"num_query": 1.0},
                   {"num_query": 1, "use_future": False}]
        raw = np.zeros((1, 1, 30, 5))
        for kwargs in invalid:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                direct_xy(raw, self.specification(predict_kwargs=kwargs), 30)
        spec = self.specification()
        del spec["predict_kwargs"]
        with self.assertRaises(ValueError):
            direct_xy(raw, spec, 30)

    def test_nonfinite_native_prediction_in_any_channel_is_rejected(self):
        for channel, value in [(0, np.inf), (1, np.nan), (4, -np.inf)]:
            raw = np.zeros((1, 1, 30, 5))
            raw[0, 0, 4, channel] = value
            with self.subTest(channel=channel), self.assertRaises(ValueError):
                direct_xy(raw, self.specification(), 30)


class PredictionCallTests(unittest.TestCase):
    def test_bound_native_method_receives_declared_kwargs_and_identity(self):
        calls = []
        sentinel = object()

        class Native:
            def predict(self, mappings, device, num_query=-1):
                calls.append((mappings, device, num_query))
                return sentinel

        mappings = [{"agents": np.zeros((19, 20, 9))}]
        device = object()
        result = prediction_call(Native().predict, mappings, device,
                                 dict(predict_kwargs={"num_query": 1}))
        self.assertIs(result, sentinel)
        self.assertEqual(len(calls), 1)
        self.assertIs(calls[0][0], mappings)
        self.assertIs(calls[0][1], device)
        self.assertEqual(calls[0][2], 1)
        self.assertNotIn("labels", calls[0][0][0])

    def test_no_device_branch_supports_keyword_only_native_override(self):
        calls = []

        def predict(mappings, *, num_query=-1):
            calls.append((mappings, num_query))
            return "native-output"

        mappings = [{"agents": np.zeros((19, 20, 9))}]
        result = prediction_call(predict, mappings, object(),
                                 dict(call_with_device=False,
                                      predict_kwargs={"num_query": 1}))
        self.assertEqual(result, "native-output")
        self.assertIs(calls[0][0], mappings)
        self.assertEqual(calls[0][1], 1)

    def test_old_no_override_call_retains_native_default(self):
        def predict(mappings, device, num_query=-1):
            return num_query

        self.assertEqual(prediction_call(predict, [], "cpu", {}), -1)

    def test_missing_required_argument_fails_before_native_body(self):
        calls = []

        def predict(mappings, device, required_native_option):
            calls.append(True)

        with self.assertRaisesRegex(ValueError, "native signature"):
            prediction_call(predict, [], "cpu", {})
        self.assertEqual(calls, [])

    def test_duplicate_or_unsupported_kwargs_fail_before_native_body(self):
        calls = []

        def predict(mappings, device, num_query=-1):
            calls.append(True)

        for kwargs in [{"mappings": []}, {"device": "cpu"}, {"unknown": 1}]:
            with self.subTest(kwargs=kwargs), self.assertRaisesRegex(ValueError, "native signature"):
                prediction_call(predict, [], "cpu", dict(predict_kwargs=kwargs))
        self.assertEqual(calls, [])

    def test_malformed_keyword_names_and_objects_fail_before_native_body(self):
        calls = []

        def predict(mappings, device, num_query=-1):
            calls.append(True)

        for kwargs in [None, [], {1: 1}, {"invalid-name": 1}]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                prediction_call(predict, [], "cpu", dict(predict_kwargs=kwargs))
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
