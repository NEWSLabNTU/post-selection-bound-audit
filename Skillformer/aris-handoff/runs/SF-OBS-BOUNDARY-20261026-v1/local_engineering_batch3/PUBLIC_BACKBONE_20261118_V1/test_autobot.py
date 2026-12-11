"""Synthetic CPU checks. No dataset, checkpoint file, network or GPU reads."""
import unittest

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from autobot_model import AutoBotTrajectory, HEADS
from formal_data_boundary_v3 import canonical, digest
from scene_converter import OBSERVATIONS, convert_scene, pack_inputs, verify_alignment


def synthetic_pair(anchor=10_000_000, seed=7, *, empty_map=False):
    rng = np.random.default_rng(seed)
    parents = {"synthetic-parent"}
    identity = {"parent_log": next(iter(parents)), "anchor_timestamp_us": anchor}
    record_id = digest(canonical(identity))
    agents = rng.normal(size=(3, 20, 9)).astype("<f4")
    agent_mask = np.ones((3, 20), dtype=bool)
    agent_mask[1, 5:9] = False
    agent_mask[2] = False
    agents[1:, :, 4] = 0
    agents[~agent_mask] = 0
    matrix = rng.normal(size=(0 if empty_map else 2, 20, 32)).astype("<f4")
    map_mask = np.ones(matrix.shape[:2], dtype=bool)
    return (
        dict(identity, record_id=record_id, anchor_pose_timestamp_us=anchor + 14_000,
             history_lidar_timestamps_us=list(range(anchor - 2_000_000, anchor, 100_000)),
             history_pose_timestamps_us=list(range(anchor - 1_991_000, anchor, 100_000)),
             ego_global_pose=np.array([1000.25, -800.5, 1.5], dtype="<f8"),
             agents=agents, agent_valid_mask=agent_mask, matrix=matrix, map_valid_mask=map_mask),
        {"record_id": record_id, "xy": rng.normal(size=(30, 2)).astype("<f4"),
         "lidar_timestamps_us": list(range(anchor + 100_000, anchor + 3_000_001, 100_000)),
         "pose_timestamps_us": list(range(anchor + 110_000, anchor + 3_010_001, 100_000))},
    )


class FixtureCodec(nn.Module):
    def __init__(self):
        super().__init__()
        self.decoder = nn.Linear(8, 60)
        self.encoder = nn.Linear(60, 8)

    def decode(self, z):
        return self.decoder(z).reshape(-1, 30, 2)

    def encode(self, xy):
        return self.encoder(xy.flatten(1)), None


def tensors(rows, q):
    return tuple(torch.from_numpy(array) for array in pack_inputs(rows, q))


class SceneTest(unittest.TestCase):
    def setUp(self):
        self.allowed = {"synthetic-parent"}
        self.pair = synthetic_pair()

    def test_canonical_bytes_and_roster(self):
        pair2 = synthetic_pair(20_000_000, 8, empty_map=True)
        pairs = [self.pair, pair2]
        scenes = [convert_scene(*pair, allowed_parents=self.allowed) for pair in pairs]
        self.assertEqual(verify_alignment(scenes, pairs), 2)
        with self.assertRaisesRegex(ValueError, "record_id differs"):
            verify_alignment(scenes[::-1], pairs)
        with self.assertRaisesRegex(ValueError, "identical lengths"):
            verify_alignment(scenes[:1], pairs)
        with self.assertRaisesRegex(ValueError, "duplicate reference"):
            verify_alignment(scenes[:1] * 2, [self.pair] * 2)

    def test_byte_comparison_detects_signed_zero(self):
        self.pair[1]["xy"][0, 0] = 0.0
        scene = convert_scene(*self.pair, allowed_parents=self.allowed)
        self.pair[1]["xy"][0, 0] = -0.0
        with self.assertRaisesRegex(ValueError, "xy bytes"):
            verify_alignment([scene], [self.pair])

    def test_anchor_pose_snapshot_is_independent(self):
        scene = convert_scene(*self.pair, allowed_parents=self.allowed)
        self.pair[0]["ego_global_pose"][0] += 1
        with self.assertRaisesRegex(ValueError, "ego_global_pose bytes"):
            verify_alignment([scene], [self.pair])

    def test_rejects_wrong_target_id_and_times(self):
        input_row, target = self.pair
        with self.assertRaisesRegex(ValueError, "ID mismatch"):
            convert_scene(input_row, dict(target, record_id="bad"), allowed_parents=self.allowed)
        with self.assertRaisesRegex(ValueError, "missing_future_grid"):
            convert_scene(input_row, dict(target, pose_timestamps_us=[1]), allowed_parents=self.allowed)

    def test_model_view_copies_coordinates(self):
        row, _ = self.pair
        ego, agents, roads = pack_inputs([row], "full")
        self.assertEqual(ego[0, :, :2].tobytes(), row["agents"][0, :, :2].tobytes())
        self.assertEqual(agents[0, :, :2, :2].tobytes(), row["agents"][1:, :, :2].transpose(1, 0, 2).tobytes())
        self.assertEqual(roads[0, :2, :, :2].tobytes(), row["matrix"][..., [-1, -2]].tobytes())
        np.testing.assert_array_equal(agents[0, :, :2, 2], row["agent_valid_mask"][1:].T)
        np.testing.assert_array_equal(roads[0, :2, :, 2], row["map_valid_mask"])
        _, agents, roads = pack_inputs([row], "ego_only")
        self.assertEqual(agents.shape[2], 0)
        self.assertEqual(roads.shape[1], 0)

    def test_observation_erasure(self):
        row, _ = self.pair
        altered = dict(row, agents=row["agents"].copy(), matrix=row["matrix"].copy())
        altered["agents"][1:, :, :2] += 99
        altered["matrix"][..., -2:] -= 44
        for before, after in zip(tensors([row], "ego_only"), tensors([altered], "ego_only")):
            torch.testing.assert_close(before, after, atol=0, rtol=0)
        ego_map_changed_neighbors = dict(altered, matrix=row["matrix"])
        for before, after in zip(tensors([row], "ego_map"), tensors([ego_map_changed_neighbors], "ego_map")):
            torch.testing.assert_close(before, after, atol=0, rtol=0)
        self.assertFalse(torch.equal(tensors([row], "full")[1], tensors([altered], "full")[1]))
        self.assertFalse(torch.equal(tensors([row], "ego_map")[2], tensors([altered], "ego_map")[2]))


class AutoBotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        torch.manual_seed(13)
        pairs = [synthetic_pair(), synthetic_pair(20_000_000, 8, empty_map=True)]
        cls.rows = [row for row, _ in pairs]
        cls.target = torch.from_numpy(np.stack([target["xy"] for _, target in pairs]))

    def test_all_nine_cells_finite_and_receive_backbone_gradients(self):
        for q in OBSERVATIONS:
            packed = tensors(self.rows, q)
            for head in HEADS:
                with self.subTest(q=q, head=head):
                    codec = None if head == "raw_waypoint" else FixtureCodec()
                    model = AutoBotTrajectory(head, codec).train()
                    prediction, latent, loss = model(packed, self.target)
                    self.assertEqual(prediction.shape, (2, 30, 2))
                    self.assertTrue(torch.isfinite(prediction).all())
                    reference = F.smooth_l1_loss(prediction, self.target, beta=1, reduction="mean")
                    if head == "joint_original":
                        posterior, _ = codec.encode(self.target)
                        reference = F.mse_loss(latent, posterior) + 2 * reference
                    torch.testing.assert_close(loss, reference)
                    loss.backward()
                    required_gradients = [model.backbone.Q.grad, model.backbone.agents_dynamic_encoder[0].weight.grad]
                    if q != "ego_only":
                        required_gradients.append(model.backbone.map_encoder.road_pts_lin[0].weight.grad)
                    for grad in required_gradients:
                        self.assertIsNotNone(grad)
                        self.assertTrue(torch.isfinite(grad).all() and torch.count_nonzero(grad))
                    self.assertTrue(all(torch.isfinite(p.grad).all() for p in model.parameters() if p.grad is not None))
                    if codec is None:
                        self.assertIsNone(latent)
                    else:
                        self.assertEqual(latent.shape, (2, 8))
                        self.assertFalse(codec.training)
                        self.assertTrue(all(not p.requires_grad and p.grad is None for p in codec.parameters()))

    def test_empty_map_equals_no_map_in_mixed_batch(self):
        model = AutoBotTrajectory("raw_waypoint").eval()
        with torch.no_grad():
            with_map, _ = model.predict(tensors(self.rows, "ego_map"))
            without_map, _ = model.predict(tensors(self.rows, "ego_only"))
        torch.testing.assert_close(with_map[1], without_map[1], atol=1e-6, rtol=1e-6)
        self.assertFalse(torch.allclose(with_map[0], without_map[0]))

    def test_masked_agent_and_map_payload_cannot_change_prediction(self):
        packed = tensors(self.rows, "full")
        ego, agents, roads = (tensor.clone() for tensor in packed)
        agents[..., :2][~agents[..., 2].bool()] = torch.nan
        roads[..., :2][~roads[..., 2].bool()] = torch.nan
        model = AutoBotTrajectory("raw_waypoint").eval()
        with torch.no_grad():
            torch.testing.assert_close(model.predict(packed)[0], model.predict((ego, agents, roads))[0], atol=0, rtol=0)


if __name__ == "__main__":
    unittest.main()
