"""Exercise 50 matched native updates and diagnostic failure paths on CPU."""
import hashlib
import json
import struct
import sys
from pathlib import Path
from unittest.mock import patch

import torch
from torch.optim.optimizer import register_optimizer_step_post_hook

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3] / "tools")]
from raw_cpu_anomaly_v3 import fixture, sources
import formal_s6_train_v2 as original
import formal_s6_train_v3 as diagnostic

CPU = torch.device("cpu")
SPEC = {"seed": 1001, "q": "full", "head": "raw_waypoint", "learning_rate": 3e-4,
        "updates": 19200, "shared_resource_timing": True}


def fingerprint(value):
    h = hashlib.sha256()

    def visit(item):
        if isinstance(item, torch.Tensor):
            h.update(repr((str(item.dtype), tuple(item.shape))).encode())
            h.update(memoryview(item.detach().cpu().contiguous().reshape(-1).view(torch.uint8).numpy()))
        elif isinstance(item, dict):
            for key, child in item.items():
                visit(key)
                visit(child)
        elif isinstance(item, (tuple, list)):
            for child in item:
                visit(child)
        else:
            h.update(repr((type(item).__name__, item)).encode())
    visit(value)
    return h.hexdigest()


class StopAfter50(Exception):
    pass


def run_native(module, model_class, ns, config, path):
    generated, target = fixture("baseline")
    data = [dict(generated[0], record_id=f"synthetic-{i}") for i in range(3)]
    targets = target.expand(len(data), -1, -1).clone()
    traces = []
    captured = {}
    base_batches, base_flops = original.batches, original.measure_flops

    class RecordingModel(model_class):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            captured["model"] = self

        def loss(self, packed, truth):
            loss = super().loss(packed, truth)
            captured["loss"] = loss.detach()
            return loss

    def post_step(optimizer, args, kwargs):
        captured["optimizer"] = optimizer
        captured["step"] = captured.get("step", 0) + 1

    def check():
        step = captured.get("step", 0)
        if step > len(traces):
            traces.append({"step": step, "loss_bits": struct.pack("!f", captured["loss"].item()).hex(),
                           "parameters_sha256": fingerprint(dict(captured["model"].named_parameters())),
                           "optimizer_sha256": fingerprint(captured["optimizer"].state_dict())})
        if len(traces) == 50:
            raise StopAfter50()

    def flops(model, packed, truth, budget):
        return base_flops(model, tuple(value[:1] for value in packed), truth[:1], budget)

    hook = register_optimizer_step_post_hook(post_step)
    try:
        with patch.multiple(module, SceneModel=RecordingModel, batches=lambda count, _: base_batches(count, 1),
                            measure_flops=flops):
            try:
                kwargs = {"progress_dir": path} if module is diagnostic else {}
                module.train_s6(ns, config, data, targets, data, targets, SPEC, None, CPU, check, **kwargs)
            except StopAfter50:
                pass
    finally:
        hook.remove()
    assert len(traces) == 50
    return traces


class InjectGradient(torch.autograd.Function):
    @staticmethod
    def forward(ctx, value, mode):
        ctx.mode = mode
        return value.clone()

    @staticmethod
    def backward(ctx, grad):
        fill = float("nan") if ctx.mode == "bad_grad" else 1e30
        return torch.full_like(grad, fill), None


class TinyModel(torch.nn.Module):
    def __init__(self, mode, *_):
        super().__init__()
        self.mode = mode
        self.bad = torch.nn.Parameter(torch.tensor([1., 2.]))
        self.good = torch.nn.Parameter(torch.tensor([2., 3.]))

    def loss(self, packed, target):
        bad = InjectGradient.apply(self.bad, self.mode) if self.mode in {"bad_grad", "norm_overflow"} else self.bad
        value = (bad + self.good).square().mean()
        return value * float("nan") if self.mode == "bad_loss" else value

    def predict(self, packed):
        base = float("nan") if self.mode == "bad_validation" else 0.0
        return torch.full((len(packed), 30, 2), base), None


def run_tiny(module, mode, path):
    records = [{"record_id": f"synthetic-{i}"} for i in range(32)]
    targets = torch.zeros(32, 30, 2)
    with patch.multiple(module, SceneModel=TinyModel, pack_inputs=lambda rows, device: rows,
                        measure_flops=lambda *args: {"fixed_batch_forward_backward_flops": 1}):
        try:
            module.train_s6(mode, None, records, targets, records, targets, dict(SPEC, updates=120),
                            None, CPU, lambda: None,
                            **({"progress_dir": path} if module is diagnostic else {}))
        except (RuntimeError, ValueError) as exc:
            return type(exc).__name__, str(exc)
    return None


def test_observations(root):
    done = root / "cadence"
    assert run_tiny(diagnostic, "finite", done) is None
    rows = [json.loads(line) for line in (done / "progress.jsonl").read_bytes().splitlines()]
    assert [row["step"] for row in rows if row["event"] == "update"] == [100]
    assert [row["step"] for row in rows if row["event"] == "validation"] == list(range(6, 121, 6))
    last = torch.load(done / "last_validation_state.pt", map_location="cpu", weights_only=True)
    assert last["step"] == 120 and last["model"] and last["optimizer"]["state"]
    assert not (done / ".last_validation_state.pending").exists()
    details = {}
    for name in ("bad_grad", "norm_overflow", "bad_loss", "bad_validation"):
        path = root / name
        expected = run_tiny(original, name, None)
        actual = run_tiny(diagnostic, name, path)
        assert actual == expected and actual is not None, (name, expected, actual)
        row = json.loads((path / "nonfinite.json").read_bytes())
        assert len(row["record_ids"]) == 32
        if name == "bad_grad":
            assert row["nonfinite_gradient_parameters"] == [{"name": "bad", "weight_abs_max": 2.0}]
        elif name == "norm_overflow":
            assert row["nonfinite_gradient_parameters"] == [] and row["gradient_norm_before_clip"] == "inf"
        details[name] = {"exception": actual, "diagnostic": row}
    return {"update_rows": [100], "validation_rows": 20, "last_validation_snapshot_step": 120,
            "failure_injections": details}


def main():
    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    out = HERE / "test-evidence" / "RAW_DIAGNOSTICS_B_V1"
    out.mkdir(parents=True)
    observations = test_observations(out)
    model, ns, config, _ = sources()
    before = run_native(original, model, ns, config, None)
    after = run_native(diagnostic, model, ns, config, out / "equivalence_progress")
    assert before == after
    result = {"status": "PASS", "torch": str(torch.__version__), "device": "cpu",
              "steps_per_arm": 50, "fixture_batch": 1, "registered_schedule_horizon": 19200,
              "bitwise_trace": before, "observations": observations}
    with (out / "SUMMARY.json").open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "bitwise_trace"}))


if __name__ == "__main__":
    main()
