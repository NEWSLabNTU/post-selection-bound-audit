"""Rank actors at the common raw-frame-20 forecast origin using CL250 arithmetic."""

import numpy as np


def rank_history(ids, position, valid, heading_at_anchor, center_id):
    """Return center first, then ranked neighbours, retaining the external reserve."""
    ids = list(ids)
    center = ids.index(center_id)
    history = np.asarray(position, dtype=np.float32)[:, :21]
    masks = np.asarray(valid, dtype=bool)[:, :21]
    if history.shape[:2] != (len(ids), 21) or masks.shape != (len(ids), 21):
        raise ValueError("The CL250 roster requires 21 history rows per track")
    if not masks[center, 20]:
        raise ValueError(f"Forecast center {center_id} is invalid at raw frame 20")
    angle = -np.float32(heading_at_anchor)
    cosine, sine = np.cos(angle), np.sin(angle)
    rotation = np.array([[cosine, sine], [-sine, cosine]], dtype=np.float32)
    relative = history - history[center, 20]
    relative[..., :2] = np.matmul(relative[..., :2], rotation)
    relative[~masks] = 0
    keep = masks.any(axis=1)
    kept = [track_id for track_id, present in zip(ids, keep) if present]
    distance = np.linalg.norm(relative[keep, -1, :2].astype(np.float64), axis=-1)
    distance[~masks[keep, -1]] = 1e10
    order = np.argsort(distance)
    ranked = [kept[i] for i in order]
    if ranked[0] != center_id:
        raise ValueError(f"Native distance sort does not put forecast center {center_id} first")
    return ranked


def ranked_track_ids(scene, center_id):
    """Read original-order IDs and observed history from a native WOMD Scenario."""
    center_id = int(center_id)
    ids = [track.id for track in scene.tracks]
    observed = [track.states[:21] for track in scene.tracks]
    position = np.asarray([[(s.center_x, s.center_y, s.center_z) for s in states]
                           for states in observed], dtype=np.float32)
    valid = np.asarray([[s.valid for s in states] for states in observed], dtype=bool)
    heading = observed[ids.index(center_id)][20].heading
    return rank_history(ids, position, valid, heading, center_id)
