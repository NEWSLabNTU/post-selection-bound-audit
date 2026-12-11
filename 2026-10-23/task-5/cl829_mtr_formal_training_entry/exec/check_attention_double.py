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
