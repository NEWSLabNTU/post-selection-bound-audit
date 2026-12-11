"""Probe the pinned raw model on isolated FP32 CPU fixtures."""
import json
import sys
import traceback
from pathlib import Path

import numpy as np
import torch
from torch.utils._python_dispatch import TorchDispatchMode
from torch.utils._pytree import tree_leaves

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "POST_20261106_A4_NATIVE_PREP_V1"))
from measure_native_resources_v1 import sources

CASES = ("baseline", "agent_all_masked", "frame_no_neighbors", "all_lanes_empty",
         "some_lanes_empty", "large_coordinates", "tiny_coordinates", "equal_prediction",
         "large_fourier", "zero_layernorm_variance", "fp32_extreme")


class FirstNonfinite(TorchDispatchMode):
    def __init__(self):
        self.first = None
        self.first_nan_or_posinf = None
        self.phase = "forward"

    def __torch_dispatch__(self, func, types, args=(), kwargs=None):
        output = func(*args, **(kwargs or {}))
        operator = str(func)
        if self.first_nan_or_posinf is not None or operator.split(".")[1] in {
                "empty", "empty_like", "empty_strided", "new_empty", "new_empty_strided", "resize_"}:
            return output
        for tensor in tree_leaves(output):
            if not isinstance(tensor, torch.Tensor) or not tensor.is_floating_point() or tensor.is_nested:
                continue
            finite = torch.isfinite(tensor)
            if bool(finite.all()):
                continue
            site = [frame for frame in traceback.extract_stack()
                    if frame.filename.endswith("formal_native_model_v2.py")
                    or frame.filename == "<verified-native-definitions>"]
            line = site[-1].line if site else None
            negative_inf_only = bool(torch.isneginf(tensor[~finite]).all())
            event = {"phase": self.phase, "operator": operator, "shape": list(tensor.shape),
                     "site": {"file": site[-1].filename, "line": site[-1].lineno, "source": line} if site else None,
                     "nan_count": int(torch.isnan(tensor).sum()),
                     "posinf_count": int(torch.isposinf(tensor).sum()),
                     "neginf_count": int(torch.isneginf(tensor).sum())}
            if self.first is None:
                self.first = event
            # The model uses -inf masks in attention and lane pooling. Record
            # the first raw nonfinite value and separately the first NaN/+inf.
            if not negative_inf_only:
                self.first_nan_or_posinf = event
                break
        return output


def fixture(case):
    rng = np.random.default_rng(1001)
    agents = rng.standard_normal((20, 20, 9), dtype=np.float32)
    lanes = rng.standard_normal((60, 20, 32), dtype=np.float32)
    agent_mask = np.ones((20, 20), dtype=bool)
    lane_mask = np.ones((60, 20), dtype=bool)
    if case == "agent_all_masked":
        agent_mask[1] = False
    elif case == "frame_no_neighbors":
        agent_mask[1:, 7] = False
    elif case == "all_lanes_empty":
        lanes, lane_mask = lanes[:0], lane_mask[:0]
    elif case == "some_lanes_empty":
        lane_mask[::3] = False
    elif case in ("large_coordinates", "tiny_coordinates", "fp32_extreme"):
        scale = {"large_coordinates": 1e12, "tiny_coordinates": 1e-35, "fp32_extreme": 1e38}[case]
        agents[..., :3] = np.sign(agents[..., :3]) * scale
        lanes[..., -2:] = np.sign(lanes[..., -2:]) * scale
    return [{"agents": agents, "matrix": lanes, "agent_valid_mask": agent_mask,
             "map_valid_mask": lane_mask}], torch.from_numpy(rng.standard_normal((1, 30, 2), dtype=np.float32))


def probe(case, model_type, ns, config, pack):
    torch.manual_seed(1001)
    device = torch.device("cpu")
    model = model_type(ns, config, "full", "raw_waypoint")
    rows, target = fixture(case)
    packed = pack(rows, device)
    if case == "equal_prediction":
        model.eval()
        # The recomputed loss runs with gradients enabled and with the same kernel path.
        target = model.predict(packed)[0].detach()
    elif case == "large_fourier":
        model.backbone.pos_emb_interact.register_forward_pre_hook(
            lambda module, args: (torch.full_like(args[0], 1e25),))
    elif case == "zero_layernorm_variance":
        model.backbone.encoder.norm.register_forward_pre_hook(
            lambda module, args: (args[0] - args[0].detach() + 1.0,))
    watch = FirstNonfinite()
    output = {"case": case, "loss": None, "loss_finite": None, "backward_completed": False,
              "gradient_elements_finite": None, "clip_norm_finite": None}
    try:
        with torch.autograd.detect_anomaly(check_nan=True), watch:
            loss = model.loss(packed, target)
            output["loss_finite"] = bool(torch.isfinite(loss))
            output["loss"] = float(loss) if output["loss_finite"] else str(loss.item())
            if output["loss_finite"]:
                watch.phase = "backward"
                loss.backward()
                output["backward_completed"] = True
                gradients = [p.grad for p in model.parameters() if p.grad is not None]
                output["gradient_elements_finite"] = all(bool(torch.isfinite(g).all()) for g in gradients)
                watch.phase = "clip"
                norm = torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0, error_if_nonfinite=True)
                output["clip_norm_finite"] = bool(torch.isfinite(norm))
    except RuntimeError as exc:
        output["runtime_error"] = str(exc)
        if watch.phase == "clip":
            output["clip_norm_finite"] = False
    output["first_nonfinite"] = watch.first
    output["first_nan_or_posinf"] = watch.first_nan_or_posinf
    if case == "equal_prediction":
        assert output["loss"] == 0.0
    return output


def main():
    torch.set_num_threads(2)
    torch.set_num_interop_threads(1)
    # Match the training/eval model paths; never import datasets or invoke CUDA.
    model_type, ns, config, pack = sources()
    cases = sys.argv[1:] or CASES
    assert all(case in CASES for case in cases)
    rows = [probe(case, model_type, ns, config, pack) for case in cases]
    result = {"torch": str(torch.__version__), "device": "cpu", "batch": 1, "seed": 1001, "cases": rows}
    evidence = HERE / "test-evidence"
    evidence.mkdir(exist_ok=True)
    with (evidence / "RAW_CPU_ANOMALY_V3.json").open("x", encoding="utf-8") as out:
        out.write(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
