"""Four-window paired permutation test, with an in-memory model copy."""
import copy
from pathlib import Path

import numpy as np
import torch

from controls_r5 import read_bound_controls
from prechecks_r2 import batch_for
from wfledger.adapter import WayformerAdapter
from wfledger.history import SLOTS, load_cache_index, load_window
from wfledger.storage import json_new


def embedding_order(occupancy, permutation):
    if sorted(permutation) != list(range(1, occupancy + 1)):
        raise ValueError('permutation does not rearrange the same occupied non-target slots')
    slots = [0, *permutation, *range(occupancy + 1, SLOTS)]
    # The original adapter passes all cache slots; native Wayformer prepends
    # the gathered ego before encoding. Keep both representations of ego fixed.
    return slots, [0, *[slot + 1 for slot in slots]]


def diagnostic_rows(cache, cache_sha, adapter, controls, gpu, destination):
    rows = load_cache_index(cache, cache_sha)['windows']
    _, original_control, _ = read_bound_controls(controls, cache_sha, adapter.identity, rows)
    base = adapter.model.agents_positional_embedding
    if base.ndim != 4 or tuple(base.shape[:3]) != (1, 1, SLOTS + 1):
        raise ValueError('bound position parameter does not match the native agent tensor')
    reference_embedding = base.detach().clone()
    original = gpu.measure(adapter)
    copied = WayformerAdapter(copy.deepcopy(adapter.model), adapter.identity, adapter.device)
    adjusted = gpu.measure(copied)
    position = copied.model.agents_positional_embedding
    if base.data_ptr() == position.data_ptr() or not torch.equal(reference_embedding, position):
        raise ValueError('diagnostic position storage is not an isolated copy')
    results = []
    for row, prior in zip(rows, original_control['results']):
        window = load_window(cache, row)
        initial = original.forward(batch_for(window))
        for before in prior['permutations']:
            slots, embeddings = embedding_order(window.occupancy, before['order'])
            with torch.inference_mode():
                index = torch.tensor(embeddings, dtype=torch.long, device=base.device)
                position.copy_(reference_embedding.index_select(2, index))
            fields = {key: values[slots] for key, values in window.s0.items()}
            output = adjusted.forward(batch_for(window, fields))
            delta = initial[0][:, :, :30, :2].astype(np.float64) - output[0][:, :, :30, :2].astype(np.float64)
            maximum = float(np.hypot(delta[..., 0], delta[..., 1]).max())
            same = bool(np.array_equal(initial[2], output[2]))
            results.append(dict(wid=window.identity, anchor_us=window.key['anchor_us'], order=before['order'],
                                input_slot_order=slots, position_axis_order=embeddings, original=before,
                                max_xy_m=maximum, top1_same=same, passed=same and maximum <= 1e-3))
    if not torch.equal(reference_embedding, base):
        raise ValueError('original model position parameter changed')
    if len(rows) != 4 or len(results) != 16:
        raise ValueError('I2 requires the same four windows and sixteen permutations')
    path = Path(destination)
    json_new(path, dict(schema='cl788-i2-v1', cache_sha256=cache_sha, controls_sha256=controls['sha256'],
                        model=adapter.identity, rows=results, original_parameter_equal=True,
                        diagnostic_only=True, all_passed=all(item['passed'] for item in results)))
