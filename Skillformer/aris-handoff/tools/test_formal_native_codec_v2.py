"""R06 native/codec numerical regressions on synthetic arrays only."""
import copy
import importlib.util
import unittest
from typing import Tuple
from unittest.mock import patch

import numpy as np
import torch

import formal_native_model_v2 as native
from formal_codec_train_v2 import physical_stats, codec_loss, codec_ade, train_codec
from formal_s6_train_v2 import measure_flops
from test_training_fixtures_v2 import source_entries, input_rows


class NativeCodecTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.native_available = importlib.util.find_spec("einops") is not None
        if cls.native_available:
            cls.ns, cls.config = native.native_types(source_entries())
        else:
            entry = source_entries()["codec"]
            data = native.read_verified(entry["path"], entry["sha256"])
            cls.ns = dict(torch=torch, nn=torch.nn, Tuple=Tuple)
            native.definitions(data, {"TrajectoryVAE", "extract_physical_features", "compute_jacobian_loss"}, cls.ns)

    def require_native(self):
        if not self.native_available:
            self.skipTest("existing einops unavailable; no installation allowed")

    def rows(self):
        row = input_rows("2021.01.01.00.00.00_veh-1", 1)[0]
        for key in ("agents", "matrix", "agent_valid_mask", "map_valid_mask"):
            row[key] = np.asarray(row[key])
        row["agent_valid_mask"][1, 5:10] = False
        row["agents"][1, 5:10] = 0
        return [row]

    def test_wrong_source_hash_precedes_definition_execution(self):
        entries = source_entries(); entries["codec"]["sha256"] = "0" * 64
        with patch.object(native, "definitions", side_effect=AssertionError("executed unverified code")) as called:
            with self.assertRaises(ValueError):
                native.native_types(entries)
            called.assert_not_called()

    def test_native_shapes_and_reduced_q_hide_removed_channels(self):
        self.require_native()
        rows = self.rows()
        changed = copy.deepcopy(rows)
        changed[0]["agents"][1:] += 100
        changed[0]["matrix"] += 200
        for q in ("ego_only", "ego_map", "full"):
            torch.manual_seed(1001)
            model = native.SceneModel(self.ns, self.config, q, "raw_waypoint").eval()
            if q == "ego_map":
                changed[0]["matrix"] = rows[0]["matrix"].copy()
            with torch.no_grad():
                a = model.predict(native.pack_inputs(rows, torch.device("cpu")))[0]
                b = model.predict(native.pack_inputs(changed, torch.device("cpu")))[0]
            self.assertEqual(tuple(a.shape), (1, 30, 2))
            self.assertTrue(torch.isfinite(a).all())
            if q != "full":
                self.assertTrue(torch.equal(a, b))

    def test_partial_presence_masks_precede_embedding_and_remain_closed(self):
        self.require_native()
        rows = self.rows()
        rows[0]["map_valid_mask"][0, 3:7] = False
        rows[0]["matrix"][0, 3:7] = 0
        changed = copy.deepcopy(rows)
        changed[0]["agents"][~changed[0]["agent_valid_mask"]] = 10000
        changed[0]["matrix"][~changed[0]["map_valid_mask"]] = -10000
        model = native.SceneModel(self.ns, self.config, "full", "raw_waypoint").eval()
        with torch.no_grad():
            a = model.predict(native.pack_inputs(rows, torch.device("cpu")))[0]
            b = model.predict(native.pack_inputs(changed, torch.device("cpu")))[0]
        self.assertTrue(torch.equal(a, b))

    def test_latent_heads_freeze_codec_but_preserve_scene_gradients(self):
        self.require_native()
        packed = native.pack_inputs(self.rows(), torch.device("cpu"))
        for head in ("output_only_frozen_D", "joint_original"):
            model = native.SceneModel(self.ns, self.config, "ego_only", head, self.ns["TrajectoryVAE"]())
            model.train()
            self.assertFalse(model.codec.training)
            loss = model.loss(packed, torch.ones(1, 30, 2))
            loss.backward()
            self.assertGreater(model.regressor.weight.grad.norm().item(), 0)
            self.assertTrue(all(not p.requires_grad and p.grad is None for p in model.codec.parameters()))

    def test_FLOPs_measurement_changes_no_weights_rng_or_gradients(self):
        self.require_native()
        model = native.SceneModel(self.ns, self.config, "ego_only", "raw_waypoint")
        packed = native.pack_inputs(self.rows(), torch.device("cpu"))
        before = {key: value.clone() for key, value in model.state_dict().items()}
        rng = torch.get_rng_state().clone()
        result = measure_flops(model, packed, torch.ones(1, 30, 2), lambda: None)
        self.assertGreater(result["fixed_batch_forward_backward_flops"], 0)
        self.assertTrue(torch.equal(rng, torch.get_rng_state()))
        self.assertTrue(all(torch.equal(value, model.state_dict()[key]) for key, value in before.items()))
        self.assertTrue(all(p.grad is None for p in model.parameters()))

    def test_D0_stats_match_registered_legacy_feature_definition(self):
        d0 = torch.stack((torch.zeros(30, 2), torch.arange(60).reshape(30, 2))).float()
        stats = physical_stats(d0)
        speeds = torch.diff(d0, dim=1).norm(dim=-1).mean(1)
        self.assertEqual(stats["v_mean"], speeds.mean().item())
        self.assertEqual(stats["v_std"], speeds.std().item())
        self.assertEqual(stats["lat_mean"], 29.0)
        feature = self.ns["extract_physical_features"](d0, stats)
        self.assertTrue(torch.isfinite(feature).all())
        with self.assertRaises(ValueError):
            physical_stats(d0[:1])

    def test_codec_loss_has_exact_four_terms_and_nonzero_jacobian_gradient(self):
        model = self.ns["TrajectoryVAE"]()
        target = torch.randn(3, 30, 2); stats = physical_stats(target)
        rng = torch.get_rng_state()
        actual = codec_loss(model, target, stats, self.ns)
        torch.set_rng_state(rng)
        pred, mu, logvar, z = model(target)
        expected = (10 * torch.nn.functional.mse_loss(pred, target)
                    + 3 * torch.nn.functional.mse_loss(mu[:, :2], self.ns["extract_physical_features"](target, stats))
                    + 0.2 * self.ns["compute_jacobian_loss"](model, z)
                    + 0.01 * (-0.5 * (1 + logvar - mu.square() - logvar.exp()).sum() / len(target)))
        self.assertTrue(torch.equal(actual, expected))
        actual.backward()
        self.assertGreater(model.decoder[0].weight.grad.norm().item(), 0)

    def test_codec_selection_is_record_weighted_posterior_mean(self):
        class ZeroCodec(torch.nn.Module):
            def encode(self, target):
                return torch.zeros(len(target), 8), None
            def decode(self, mean):
                return torch.zeros(len(mean), 30, 2)
        targets = torch.zeros(129, 30, 2); targets[:, :, 0] = 1; targets[-1, :, 0] = 10
        value = codec_ade(ZeroCodec(), targets, torch.device("cpu"), lambda: None)
        self.assertAlmostEqual(value, 138 / 129)

    def test_one_epoch_codec_D0_fit_unchanged_when_V0_values_change(self):
        d0 = torch.randn(4, 30, 2); v0 = torch.randn(3, 30, 2)
        state1, report1 = train_codec(self.ns, d0, v0, 1, torch.device("cpu"), lambda: None)
        state2, report2 = train_codec(self.ns, d0, v0 + 100, 1, torch.device("cpu"), lambda: None)
        self.assertEqual(report1["physical_stats"], report2["physical_stats"])
        self.assertTrue(all(torch.equal(state1[key], state2[key]) for key in state1))
        self.assertNotEqual(report1["best_V0_ADE"], report2["best_V0_ADE"])


if __name__ == "__main__":
    unittest.main()
