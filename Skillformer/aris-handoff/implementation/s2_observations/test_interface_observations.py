import copy
import unittest

import numpy as np
import torch

from s2_observations.interface_observations import (
    ObservationError, assign_nested_cells, erase_channels, fit_nested_cells, observation_features,
)
from s2_observations.wayformer_adapter import encode_with_observation_level


def sample(offset=0.0):
    agents = np.arange(3 * 4 * 9, dtype=np.float64).reshape(3, 4, 9) + offset
    matrix = np.arange(2 * 4 * 32, dtype=np.float64).reshape(2, 4, 32) + offset
    return agents, matrix, np.ones((3, 4), dtype=bool), np.ones((2, 4), dtype=bool)


class ErasureTests(unittest.TestCase):
    def test_full_preserves_all_nonidentity_inputs(self):
        agents, matrix, agent_mask, map_mask = sample()
        view = erase_channels(agents, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        expected_agents = agents.copy(); expected_agents[1:, :, 4] = 0
        np.testing.assert_array_equal(view["agents"], expected_agents)
        np.testing.assert_array_equal(view["matrix"], matrix)

    def test_ego_map_erases_neighbors_and_closes_attention(self):
        agents, matrix, agent_mask, map_mask = sample()
        view = erase_channels(agents, matrix, q="ego_map", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        np.testing.assert_array_equal(view["agents"][0], agents[0])
        self.assertTrue((view["agents"][1:] == 0).all())
        self.assertTrue(view["agent_attention_mask"][1:].all())
        np.testing.assert_array_equal(view["matrix"], matrix)

    def test_ego_only_erases_map_and_neighbors(self):
        agents, matrix, agent_mask, map_mask = sample()
        view = erase_channels(agents, matrix, q="ego_only", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        self.assertTrue((view["agents"][1:] == 0).all())
        self.assertTrue((view["matrix"] == 0).all())
        self.assertTrue(view["map_attention_mask"].all())

    def test_removed_channel_perturbation_is_invariant(self):
        agents, matrix, agent_mask, map_mask = sample()
        changed_agents = agents.copy(); changed_agents[1:] += 1e9
        changed_matrix = matrix.copy(); changed_matrix += 1e9
        a = erase_channels(agents, matrix, q="ego_only", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        b = erase_channels(changed_agents, changed_matrix, q="ego_only", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        self.assertEqual(a["visible_input_sha256"], b["visible_input_sha256"])

    def test_empty_tokens_do_not_make_nan(self):
        agents, matrix, agent_mask, map_mask = sample()
        agent_mask[1:] = False; map_mask[:] = False
        view = erase_channels(agents, matrix, q="ego_only", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        features = observation_features(view)
        self.assertTrue(all(np.isfinite(value).all() for value in features.values()))

    def test_labels_cannot_enter_feature_api(self):
        agents, matrix, agent_mask, map_mask = sample()
        view = erase_channels(agents, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        view["labels"] = np.ones((30, 3))
        with self.assertRaisesRegex(ObservationError, "unapproved"):
            observation_features(view)

    def test_neighbor_numeric_identity_is_neutralized(self):
        agents, matrix, agent_mask, map_mask = sample()
        changed = agents.copy(); changed[1:, :, 4] += 1000
        first = erase_channels(agents, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        second = erase_channels(changed, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        self.assertEqual(first["visible_input_sha256"], second["visible_input_sha256"])
        np.testing.assert_array_equal(observation_features(first)["N"], observation_features(second)["N"])
        np.testing.assert_array_equal(first["agents"][0, :, 4], agents[0, :, 4])

    def test_float32_dtype_is_preserved(self):
        agents, matrix, agent_mask, map_mask = sample()
        view = erase_channels(agents.astype(np.float32), matrix.astype(np.float32), q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        self.assertEqual(view["agents"].dtype, np.float32)
        self.assertEqual(view["matrix"].dtype, np.float32)

    def test_wrong_feature_schema_is_rejected(self):
        agents, matrix, agent_mask, map_mask = sample()
        with self.assertRaisesRegex(ObservationError, "9-feature"):
            erase_channels(agents[:, :, :4], matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)


class GroupingTests(unittest.TestCase):
    def views(self):
        rows = []
        for index in range(16):
            agents, matrix, agent_mask, map_mask = sample(float(index * 10))
            rows.append(erase_channels(agents, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask))
        return rows

    def test_nested_fit_is_deterministic_and_input_only(self):
        first = fit_nested_cells(self.views(), k_e=2, k_m=2, k_n=1, n_min=1, seed=7)
        second = fit_nested_cells(self.views(), k_e=2, k_m=2, k_n=1, n_min=1, seed=7)
        self.assertEqual(first["cell_ids"], second["cell_ids"])
        self.assertEqual(first["status"], "ENGINEERING_READY")
        self.assertFalse(first["formal_ready"])

    def test_low_occupancy_blocks_without_merging(self):
        result = fit_nested_cells(self.views(), k_e=2, k_m=2, k_n=1, n_min=10, seed=7)
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")
        self.assertTrue(result["low_occupancy"])

    def test_bad_masks_and_nan_reject(self):
        agents, matrix, agent_mask, map_mask = sample()
        agents[0, 0, 0] = np.nan
        with self.assertRaisesRegex(ObservationError, "NaN"):
            erase_channels(agents, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)

    def test_degenerate_k_is_protocol_error(self):
        agents, matrix, agent_mask, map_mask = sample()
        view = erase_channels(agents, matrix, q="full", agent_valid_mask=agent_mask, map_valid_mask=map_mask)
        with self.assertRaisesRegex(ObservationError, "distinct"):
            fit_nested_cells([view] * 4, k_e=2, k_m=1, k_n=1, n_min=1, seed=7)

    def test_iteration_exhaustion_blocks(self):
        result = fit_nested_cells(self.views(), k_e=2, k_m=2, k_n=1, n_min=1, seed=7, max_iter=1)
        self.assertEqual(result["status"], "PRECONDITION_BLOCKED")

    def test_frozen_assignment_reuses_fit_statistics(self):
        fitted = fit_nested_cells(self.views(), k_e=2, k_m=2, k_n=1, n_min=1, seed=7)
        assigned = assign_nested_cells(self.views()[:3], fitted)
        self.assertTrue(assigned["fit_statistics_reused"])
        self.assertFalse(assigned["refit_performed"])
        self.assertEqual(set(assigned["cell_ids_by_q"]), {"full", "ego_map", "ego_only"})


class FakeEncoder:
    def __init__(self):
        self.last_embedding = None
        self.last_mask = None

    def forward_history_embedding(self, agents, device):
        values = torch.as_tensor(np.stack([row[0, :, :2] for row in agents]), dtype=torch.float32)
        values = torch.cat([values, values], dim=-1).unsqueeze(2)
        return values, torch.zeros(values.shape[:3], dtype=torch.bool)

    def forward_interact_embedding(self, agents, device):
        batch = len(agents); time = agents[0].shape[1]; count = max(row.shape[0] for row in agents)
        marker = float(sum(np.asarray(row[1:]).sum() for row in agents))
        values = torch.full((batch, time, count, 4), marker)
        return values, torch.zeros(values.shape[:3], dtype=torch.bool)

    def forward_road_embedding(self, matrix, device):
        batch = len(matrix); time = 4; count = max(row.shape[0] for row in matrix)
        marker = float(sum(np.asarray(row).sum() for row in matrix))
        values = torch.full((batch, time, count, 4), marker)
        return values, torch.zeros(values.shape[:3], dtype=torch.bool)

    def encoder(self, embedding, mask):
        self.last_embedding = embedding.clone(); self.last_mask = mask.clone()
        return embedding.reshape(embedding.shape[0], -1, embedding.shape[-1])


class WayformerAdapterTests(unittest.TestCase):
    def batch(self):
        agents, matrix, agent_mask, map_mask = sample()
        return [agents.astype(np.float32)], [matrix.astype(np.float32)], [agent_mask], [map_mask]

    def test_ego_only_output_invariant_to_neighbor_and_map(self):
        agents, matrix, agent_masks, map_masks = self.batch()
        changed_agents = [agents[0].copy()]; changed_agents[0][1:] += 1e9
        changed_matrix = [matrix[0] + 1e9]
        first = encode_with_observation_level(FakeEncoder(), agents, matrix, "cpu", q="ego_only", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        second = encode_with_observation_level(FakeEncoder(), changed_agents, changed_matrix, "cpu", q="ego_only", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        self.assertTrue(torch.equal(first, second))

    def test_ego_map_ignores_neighbors_but_uses_map(self):
        agents, matrix, agent_masks, map_masks = self.batch()
        changed_agents = [agents[0].copy()]; changed_agents[0][1:] += 1e9
        first = encode_with_observation_level(FakeEncoder(), agents, matrix, "cpu", q="ego_map", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        second = encode_with_observation_level(FakeEncoder(), changed_agents, matrix, "cpu", q="ego_map", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        self.assertTrue(torch.equal(first, second))
        changed_map = [matrix[0] + 1.0]
        third = encode_with_observation_level(FakeEncoder(), agents, changed_map, "cpu", q="ego_map", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        self.assertFalse(torch.equal(first, third))

    def test_full_uses_all_components(self):
        agents, matrix, agent_masks, map_masks = self.batch()
        changed_agents = [agents[0].copy()]; changed_agents[0][1:] += 1.0
        first = encode_with_observation_level(FakeEncoder(), agents, matrix, "cpu", q="full", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        second = encode_with_observation_level(FakeEncoder(), changed_agents, matrix, "cpu", q="full", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        self.assertFalse(torch.equal(first, second))

    def test_full_encoder_ignores_neighbor_identity_column(self):
        agents, matrix, agent_masks, map_masks = self.batch()
        changed = [agents[0].copy()]; changed[0][1:, :, 4] += 1000
        first = encode_with_observation_level(FakeEncoder(), agents, matrix, "cpu", q="full", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        second = encode_with_observation_level(FakeEncoder(), changed, matrix, "cpu", q="full", agent_valid_masks=agent_masks, map_valid_masks=map_masks)[0]
        self.assertTrue(torch.equal(first, second))

    def test_partial_validity_fails_closed(self):
        agents, matrix, agent_masks, map_masks = self.batch()
        agent_masks[0][1, 0] = False
        with self.assertRaisesRegex(ObservationError, "partially valid"):
            encode_with_observation_level(FakeEncoder(), agents, matrix, "cpu", q="full", agent_valid_masks=agent_masks, map_valid_masks=map_masks)

    def test_native_nan_fails_closed(self):
        agents, matrix, agent_masks, map_masks = self.batch()
        agents[0][0, 0, 0] = np.nan
        with self.assertRaisesRegex(ObservationError, "NaN"):
            encode_with_observation_level(FakeEncoder(), agents, matrix, "cpu", q="full", agent_valid_masks=agent_masks, map_valid_masks=map_masks)


if __name__ == "__main__":
    unittest.main()
