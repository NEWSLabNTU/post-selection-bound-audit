"""R06 optimizer/update accounting tests with a tiny synthetic numeric model."""
import unittest
from unittest.mock import patch

import numpy as np
import torch

import formal_s6_train_v2 as training
from formal_native_model_v2 import pack_inputs
from test_training_fixtures_v2 import input_rows


class TinyScene(torch.nn.Module):
    def __init__(self, ns, config, q, head, codec):
        super().__init__()
        self.linear = torch.nn.Linear(1, 2)
        self.codec = None

    def predict(self, packed):
        x = packed[0][:, 0, :, 0].mean(dim=1, keepdim=True)
        return self.linear(x)[:, None, :].expand(-1, 30, -1), None

    def loss(self, packed, target):
        return torch.nn.functional.smooth_l1_loss(self.predict(packed)[0], target)


class S6LoopTests(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        self.rows = input_rows("2021.01.01.00.00.00_veh-1")
        self.target = torch.ones(2, 30, 2)
        self.spec = dict(seed=1001, head="raw_waypoint", q="ego_only", learning_rate=3e-4,
                         updates=20, shared_resource_timing=False)

    def test_exact_U_checkpoint_selection_and_FLOPs_proxy(self):
        validation = [float(x) for x in range(20, 0, -1)]
        validation[6] = 0.01
        with patch.object(training, "SceneModel", TinyScene), patch.object(training, "evaluate", side_effect=validation):
            state, result = training.train_s6({}, None, self.rows, self.target, self.rows, self.target,
                                              self.spec, None, torch.device("cpu"), lambda: None)
        self.assertEqual(result["actual_updates"], 20)
        self.assertEqual(len(result["losses"]), 20)
        self.assertEqual(len(result["validations"]), 20)
        self.assertEqual(result["best_update"], 7)
        self.assertEqual(result["best_V0_ADE"], 0.01)
        counter = result["accounting"]
        self.assertEqual(counter["fixed_batch_size"], 32)
        self.assertEqual(counter["training_flops_proxy"], 20 * counter["fixed_batch_forward_backward_flops"])
        self.assertLessEqual(max(row["learning_rate_used"] for row in result["losses"]), 3e-4)
        self.assertEqual(set(state), {"linear.weight", "linear.bias"})

    def test_invalid_U_and_learning_rate_fail_before_model_creation(self):
        for key, value in (("updates", 21), ("learning_rate", 0.1), ("seed", 10)):
            spec = dict(self.spec); spec[key] = value
            with patch.object(training, "SceneModel", side_effect=AssertionError("model initialized")) as made:
                with self.assertRaises(ValueError):
                    training.train_s6({}, None, self.rows, self.target, self.rows, self.target,
                                      spec, None, torch.device("cpu"), lambda: None)
                made.assert_not_called()

    def test_validation_weights_records_and_handles_partial_last_batch(self):
        class ZeroScene(torch.nn.Module):
            def predict(self, packed):
                return torch.zeros(len(packed[0]), 30, 2), None
        rows = [self.rows[0]] * 33
        target = torch.zeros(33, 30, 2); target[:, :, 0] = 1; target[-1, :, 0] = 10
        value = training.evaluate(ZeroScene(), rows, target, torch.device("cpu"), lambda: None)
        self.assertAlmostEqual(value, 42 / 33)

    def test_constant_batch_size_even_at_epoch_boundaries(self):
        torch.manual_seed(7)
        iterator = training.batches(3, 32)
        for _ in range(3):
            values = next(iterator)
            self.assertEqual(len(values), 32)
            self.assertEqual(set(values), {0, 1, 2})

    def test_budget_failure_stops_before_update(self):
        def denied():
            raise ValueError("expired")
        with patch.object(training, "SceneModel", side_effect=AssertionError("model initialized")) as made:
            with self.assertRaisesRegex(ValueError, "expired"):
                training.train_s6({}, None, self.rows, self.target, self.rows, self.target,
                                  self.spec, None, torch.device("cpu"), denied)
            made.assert_not_called()


if __name__ == "__main__":
    unittest.main()
