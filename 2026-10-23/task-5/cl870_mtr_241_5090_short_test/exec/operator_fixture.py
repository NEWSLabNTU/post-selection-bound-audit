import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd()))
from trial_import_route_r4 import install_route_packages

install_route_packages(Path.cwd() / "src")
import torch
from unitraj.models.mtr.ops.attention import attention_utils_v2 as native
from unitraj.models.mtr.ops.knn import knn_utils


def fixture():
    torch.set_num_threads(1)
    if torch.cuda.device_count() != 1 or torch.cuda.get_device_capability() != (12, 0):
        raise ValueError("Expected a single 5090")
    rng = torch.Generator().manual_seed(870)
    shape = (4, 2, 16)
    query, key, value = [torch.randn(shape, generator=rng, dtype=torch.float64).requires_grad_() for _ in range(3)]
    weight = torch.randn((4, 3, 2), generator=rng, dtype=torch.float64).requires_grad_()
    attention_seed = torch.randn(weight.shape, generator=rng, dtype=torch.float64)
    result_seed = torch.randn(shape, generator=rng, dtype=torch.float64)
    idx = torch.tensor([[0, 1, -1], [1, 1, 0], [1, 0, -1], [0, 1, 0]])
    offsets = torch.tensor([0, 0, 2, 2])[:, None]
    global_idx = idx.clamp_min(0) + offsets
    valid = idx >= 0
    weight_expected = torch.einsum("qhd,qlhd->qlh", query, key[global_idx]) * valid.unsqueeze(-1)
    result_expected = torch.einsum("qlh,qlhd->qhd", weight * valid.unsqueeze(-1), value[global_idx])
    ref_grad = (*torch.autograd.grad(weight_expected, (query, key), attention_seed),
                *torch.autograd.grad(result_expected, (weight, value), result_seed))
    q, k, w, v = (x.detach().float().cuda().requires_grad_() for x in (query, key, weight, value))
    count = torch.tensor([2, 2], device="cuda", dtype=torch.int32)
    batch = torch.tensor([0, 0, 1, 1], device="cuda", dtype=torch.int32)
    indices = idx.int().cuda()
    score = native.attention_weight_computation(count, count, batch, indices, q, k)
    result = native.attention_value_computation(count, count, batch, indices, w, v)
    gradients = (*torch.autograd.grad(score, (q, k), attention_seed.float().cuda()),
                 *torch.autograd.grad(result, (w, v), result_seed.float().cuda()))
    labels = ("weight_forward", "value_forward", "query_grad", "key_grad", "weight_grad", "value_grad")
    checks = {}
    for name, actual, expected in zip(labels, (score, result, *gradients), (weight_expected, result_expected, *ref_grad)):
        cpu = actual.detach().cpu().double()
        checks[name] = float((cpu - expected).abs().max())
        torch.testing.assert_close(cpu, expected.detach(), rtol=2e-5, atol=2e-5)
    wrong = indices.clone()
    wrong[0, 0] = 1
    bad = native.attention_weight_computation(count, count, batch, wrong, q, k).detach().cpu().double()
    rejected = not torch.allclose(bad, weight_expected.detach(), rtol=2e-5, atol=2e-5)
    points = torch.tensor([[0.,0,0], [5.,0,0], [10.,0,0], [20.,0,0]], device="cuda")
    probes = torch.tensor([[4.,0,0], [1.,0,0], [18.,0,0], [11.,0,0]], device="cuda")
    starts = torch.tensor([0, 2, 4], device="cuda", dtype=torch.int32)
    knn = knn_utils.knn_batch_mlogk(probes, points, batch, starts, 1).cpu().flatten().tolist()
    print("CL870_OPERATOR", json.dumps({"errors": checks, "atol": 2e-5, "rtol": 2e-5,
                                       "changed_index_rejected": rejected, "knn": knn, "expected_knn": [1,0,1,0]}),
          flush=True)
    if not rejected or knn != [1, 0, 1, 0]:
        raise ValueError("The bounded CUDA operator fixture failed")


if __name__ == "__main__":
    fixture()
