"""Attention-closed bridge from S2 q levels to the existing Wayformer encoder."""

from __future__ import annotations

from typing import Any

import numpy as np

from .interface_observations import ObservationError, NEIGHBOR_IDENTITY_COLUMN, Q_LEVELS


def encode_with_observation_level(
    encoder: Any,
    agents: Any,
    matrix: Any,
    device: Any,
    *,
    q: str,
    agent_valid_masks: Any,
    map_valid_masks: Any,
):
    """Run the existing encoder with removed components absent from attention.

    The existing Wayformer separately exposes road, interaction, and ego-history
    embedding functions.  For reduced q, this bridge creates zero-length token
    axes instead of zero-valued live tokens, then calls the unchanged transformer.
    A single q is required for the whole batch to avoid mixed-mask ambiguity.
    """
    if q not in Q_LEVELS:
        raise ObservationError(f"unknown observation level: {q}")
    try:
        import torch
    except ImportError as exc:  # pragma: no cover - environment failure path
        raise ObservationError("torch is required for Wayformer integration") from exc

    if len(agents) != len(matrix) or len(agents) != len(agent_valid_masks) or len(agents) != len(map_valid_masks):
        raise ObservationError("batch and validity-mask lengths disagree")
    clean_agents = []
    clean_matrix = []
    for batch_index, (agent_row, map_row, agent_mask, map_mask) in enumerate(
        zip(agents, matrix, agent_valid_masks, map_valid_masks)
    ):
        agent_row = np.asarray(agent_row).copy()
        map_row = np.asarray(map_row).copy()
        agent_mask = np.asarray(agent_mask)
        map_mask = np.asarray(map_mask)
        if agent_mask.dtype != np.bool_ or agent_mask.shape != agent_row.shape[:2]:
            raise ObservationError(f"batch {batch_index} agent validity mask mismatch")
        if map_mask.dtype != np.bool_ or map_mask.shape != map_row.shape[:2]:
            raise ObservationError(f"batch {batch_index} map validity mask mismatch")
        if agent_row.ndim != 3 or agent_row.shape[2] != 9 or agent_row.dtype != np.float32:
            raise ObservationError("native agents must be finite float32 with 9 features")
        if map_row.ndim != 3 or map_row.shape[2] != 32 or map_row.dtype != np.float32:
            raise ObservationError("native matrix must be finite float32 with 32 features")
        if not np.isfinite(agent_row).all() or not np.isfinite(map_row).all():
            raise ObservationError("native inputs contain NaN or Inf")
        if not agent_mask[0].all():
            raise ObservationError("native adapter requires fully valid ego history")
        if np.any(agent_mask.any(axis=1) != agent_mask.all(axis=1)):
            raise ObservationError("native adapter does not support partially valid agent histories")
        if np.any(map_mask.any(axis=1) != map_mask.all(axis=1)):
            raise ObservationError("native adapter does not support partially valid map elements")
        agent_row = agent_row[agent_mask.all(axis=1)]
        map_row = map_row[map_mask.all(axis=1)]
        if agent_row.shape[0] > 1 and agent_row.shape[2] > NEIGHBOR_IDENTITY_COLUMN:
            agent_row[1:, :, NEIGHBOR_IDENTITY_COLUMN] = 0
        if q in {"full", "ego_map"} and map_row.shape[0] == 0:
            raise ObservationError("retained map component has no fully valid element")
        clean_agents.append(agent_row)
        clean_matrix.append(map_row)

    history, history_mask = encoder.forward_history_embedding(clean_agents, device)
    if history.ndim != 4 or history_mask.shape != history.shape[:3]:
        raise ObservationError("Wayformer history embedding shape mismatch")
    batch, time, _, hidden = history.shape

    def empty_component():
        return (
            history.new_empty((batch, time, 0, hidden)),
            torch.empty((batch, time, 0), dtype=torch.bool, device=history.device),
        )

    if q == "full":
        interaction, interaction_mask = encoder.forward_interact_embedding(clean_agents, device)
    else:
        interaction, interaction_mask = empty_component()
    if q in {"full", "ego_map"}:
        road, road_mask = encoder.forward_road_embedding(clean_matrix, device)
    else:
        road, road_mask = empty_component()

    embedding = torch.cat([road, interaction, history], dim=2)
    padding_mask = torch.cat([road_mask, interaction_mask, history_mask], dim=2).bool()
    if embedding.shape[:3] != padding_mask.shape:
        raise ObservationError("combined Wayformer attention mask shape mismatch")
    memory_mask = padding_mask.reshape(batch, -1)
    memory = encoder.encoder(embedding, padding_mask)
    return memory, memory_mask
