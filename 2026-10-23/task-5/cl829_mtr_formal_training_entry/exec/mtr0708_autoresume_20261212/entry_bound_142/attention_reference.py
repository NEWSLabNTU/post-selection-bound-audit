"""Acceptance-only PyTorch backwards for the unchanged MTR attention v2 forwards."""

from contextlib import contextmanager
from unittest.mock import patch

import numpy as np
import torch


def edges(key_counts, query_batch, pairs):
    """Return flat slot, query and global key arrays in original slot order."""
    cpu_pairs = pairs.detach().cpu().numpy().astype(np.int64, copy=False)
    counts = key_counts.detach().cpu().numpy().astype(np.int64, copy=False)
    batch = query_batch.detach().cpu().numpy().astype(np.int64, copy=False)
    if np.any(batch < 0) or np.any(batch >= len(counts)):
        raise ValueError('Out-of-range attention query batch')
    offsets = counts.cumsum() - counts
    flat = np.flatnonzero(cpu_pairs.ravel() >= 0)
    queries = flat // pairs.shape[1]
    local_keys = cpu_pairs.ravel()[flat]
    if np.any(local_keys >= counts[batch[queries]]):
        raise ValueError('Out-of-range local attention key')
    return flat, queries, local_keys + offsets[batch[queries]]


def tensor_indices(indices, like):
    return torch.as_tensor(indices, dtype=torch.int64, device=like.device)


def group_sum(output, targets, values):
    """Gather in stable per-target order and sum without CUDA scatter/atomics."""
    if len(targets) == 0:
        return output
    order = np.argsort(targets, kind='stable')
    keys, starts, counts = np.unique(targets[order], return_index=True, return_counts=True)
    heads, dim = output.shape[1:]
    working_elements = 2 << 20
    for degree in np.unique(counts):
        groups = np.flatnonzero(counts == degree)
        group_limit = max(1, working_elements // (int(degree) * heads * dim))
        offsets = np.arange(degree)
        for start in range(0, len(groups), group_limit):
            selection = groups[start:start + group_limit]
            positions = order[(starts[selection, None] + offsets[None]).ravel()]
            terms = values(positions).reshape(len(selection), int(degree), heads, dim)
            output.index_copy_(0, tensor_indices(keys[selection], output), terms.sum(dim=1))
    return output


def weight_backward(key_counts, query_batch, pairs, query, key, cotangent):
    flat, queries, keys = edges(key_counts, query_batch, pairs)
    gradient = cotangent.reshape(-1, cotangent.shape[-1])

    def values(inputs, source_ids, positions):
        features = inputs.index_select(0, tensor_indices(source_ids[positions], inputs))
        coefficients = gradient.index_select(0, tensor_indices(flat[positions], gradient))
        return features * coefficients.unsqueeze(-1)

    dq = group_sum(torch.zeros_like(query), queries, lambda positions: values(key, keys, positions))
    dk = group_sum(torch.zeros_like(key), keys, lambda positions: values(query, queries, positions))
    return dq, dk


def value_backward(key_counts, query_batch, pairs, weights, value, cotangent):
    flat, queries, keys = edges(key_counts, query_batch, pairs)
    heads, dim = value.shape[1:]
    coefficients = weights.reshape(-1, heads)
    da = torch.zeros_like(coefficients)
    chunk_rows = max(1, (2 << 20) // (heads * dim))
    for lo in range(0, len(flat), chunk_rows):
        region = slice(lo, lo + chunk_rows)
        g = cotangent.index_select(0, tensor_indices(queries[region], cotangent))
        v = value.index_select(0, tensor_indices(keys[region], value))
        da.index_copy_(0, tensor_indices(flat[region], da), (g * v).sum(dim=-1))

    def contributions(positions):
        g = cotangent.index_select(0, tensor_indices(queries[positions], cotangent))
        a = coefficients.index_select(0, tensor_indices(flat[positions], coefficients))
        return g * a.unsqueeze(-1)

    dv = group_sum(torch.zeros_like(value), keys, contributions)
    return da.reshape_as(weights), dv


def _weight_backward(ctx, grad):
    _, key_counts, batch, pairs, query, key = ctx.for_backwards[6:]
    return (None, None, None, None, *weight_backward(key_counts, batch, pairs, query, key, grad))


def _value_backward(ctx, grad):
    _, key_counts, batch, pairs, weight, value = ctx.for_backwards[6:]
    return (None, None, None, None, *value_backward(key_counts, batch, pairs, weight, value, grad))


@contextmanager
def replacement(v2):
    """Replace backward methods in this test process. Forward methods remain the same objects."""
    with patch.object(v2.AttentionWeightComputation, 'backward', staticmethod(_weight_backward)), \
            patch.object(v2.AttentionValueComputation, 'backward', staticmethod(_value_backward)):
        yield
