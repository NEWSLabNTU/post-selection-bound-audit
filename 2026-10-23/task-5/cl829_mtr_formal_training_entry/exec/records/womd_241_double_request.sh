set -euo pipefail
umask 077
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free,mig.mode.current --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
root=/home/thsxw/mtr_formal_241/womd_double_20261202
mkdir -m 700 -- "$root"
mkdir -m 700 -- "$root/home" "$root/tmp" "$root/cache"
cd -- "$root"
cat > attention_reference.py <<'CL829_REF_SOURCE_EOF'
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
CL829_REF_SOURCE_EOF
cat > check_attention_double.py <<'CL829_REF_SOURCE_EOF'
"""Pre-threshold S1 check: both implementations use float64 throughout."""

import argparse
import json

import torch

from attention_reference import value_backward, weight_backward


def fixture():
    random = torch.Generator().manual_seed(20261006)
    key_counts = torch.tensor([3, 2], dtype=torch.int32)
    query_batch = torch.tensor([0, 0, 0, 1], dtype=torch.int32)
    pairs = torch.tensor([[0, 2, 0, -1], [2, 0, 1, -1], [-1, -1, -1, -1], [0, 1, 0, 1]], dtype=torch.int32)
    tensors = [torch.randn(*shape, generator=random, dtype=torch.float64) for shape in
               ((4, 2, 3), (5, 2, 3), (4, 4, 2), (4, 2, 3), (4, 4, 2))]
    return key_counts, query_batch, pairs, *tensors


def independent_autograd(key_counts, query_batch, pairs, query, key, weights, grad_value, grad_weight):
    query = query.clone().requires_grad_()
    key = key.clone().requires_grad_()
    value = key.detach().clone().requires_grad_()
    weight = weights.clone().requires_grad_()
    loss_weight, loss_value = query.sum() * 0, value.sum() * 0
    for q, query_pairs in enumerate(pairs.tolist()):
        batch = int(query_batch[q])
        offset = int(key_counts[:batch].sum())
        for slot, local_k in enumerate(query_pairs):
            if local_k >= 0:
                k = offset + local_k
                score = (query[q] * key[k]).sum(dim=-1)
                loss_weight = loss_weight + (score * grad_weight[q, slot]).sum()
                loss_value = loss_value + (weight[q, slot, :, None] * value[k] * grad_value[q]).sum()
    return (*torch.autograd.grad(loss_weight, (query, key)), *torch.autograd.grad(loss_value, (weight, value)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--corrupt-one-pair', action='store_true')
    args = parser.parse_args()
    counts, batch, pairs, query, key, weights, grad_v, grad_w = fixture()
    expected = independent_autograd(counts, batch, pairs, query, key, weights, grad_v, grad_w)
    evaluated_pairs = pairs.clone()
    if args.corrupt_one_pair:
        evaluated_pairs[0, 0] = 1
    observed = (*weight_backward(counts, batch, evaluated_pairs, query, key, grad_w),
                *value_backward(counts, batch, evaluated_pairs, weights, key, grad_v))
    # This is a float64 correctness check. No expression evaluates the float32 acceptance error.
    checks = {name: bool(torch.allclose(actual, expected_value, atol=1e-12, rtol=1e-12))
              for name, actual, expected_value in zip(('d_query', 'd_key', 'd_weight', 'd_value'), observed, expected)}
    print(json.dumps({'dtype': 'float64', 'agrees': checks, 'expected_all': True}, sort_keys=True))
    return int(not all(checks.values()))


if __name__ == '__main__':
    raise SystemExit(main())
CL829_REF_SOURCE_EOF
sha256sum attention_reference.py check_attention_double.py
/usr/bin/timeout 100s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$root/home" TMPDIR="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" TORCH_HOME="$root/cache" CUDA_CACHE_PATH="$root/cache" CUDA_CACHE_DISABLE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B -u ./check_attention_double.py
