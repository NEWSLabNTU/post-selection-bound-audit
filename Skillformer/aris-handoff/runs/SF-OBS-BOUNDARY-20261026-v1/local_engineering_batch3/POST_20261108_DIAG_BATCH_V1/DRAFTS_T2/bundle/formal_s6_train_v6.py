# -*- coding: utf-8 -*-
"""S6 training v6: the v5 loop plus failure-site evidence and diagnostics, for the 2026-11-08 diagnostics.

Revision 3 (after Codex review 1, B1–B6, and review 2, B2: per-device finiteness reduction). Unchanged from v5, this is the training definition:
- seed handling, model construction order and v3 initialization (via native v4);
- AdamW(weight_decay=1e-4, eps=1e-4), OneCycleLR(max_lr=lr, total_steps=U), batch 32, SmoothL1 loss;
- norm-5 clipping on the optimizer parameter set with the FP64 total-norm fallback;
- fail-stop on a non-finite loss or gradient element;
- V0 evaluation every U/20 updates, the best-checkpoint rule and the prefix callback.

One rule is added for every run: after each optimizer step, every trainable parameter and every AdamW state tensor
must be finite, or the run stops (amendment section 3.1). It stops a bad trajectory earlier than v5 would. It
never changes a value.

Everything else is observation, active only when a `recorder` is given; `recorder` is the diagnostic switch:
- Requirements. A diagnostic run (`diagnostic_observation=True`) must have a recorder. A recorder needs
  `d0.record_ids` (the loader's canonical record-ID order, aligned with `d0[i]`).
- `ResumableBatches`. The exact v2 `batches()` sequence, with state that can be saved.
- Step-0 V0. Evaluated before the first update in eval mode with forked RNG. It is never a validation, a prefix
  point or a best-checkpoint candidate. Without a recorder it is not computed, so the first V0 access happens at
  U/20, as in v5.
- Per-update row. Loss, LR and beta1 used, FP32 pre-clip norm, FP64 norm on fallback steps, clip coefficient,
  fallback flag and the batch's D0 indices. Revision 4: the indices map one-to-one to record IDs through the
  loader's canonical `record_ids` order. The step-0 row records that order's count and SHA-256, and the failure
  detail keeps the failing batch's record IDs. Per-update rows no longer repeat 32 IDs each, which made a
  19,200-update log about 48 MB.
- Failure detail (JSON-safe). Update, phase reached, batch indices and record IDs, LR and beta1, the loss once
  computed (non-finite as a string), and per-parameter non-finite counts for gradients or for parameters and
  AdamW state after the update.
- Diagnostics every `diag_every` updates, and on an anomaly. An anomaly is a pre-clip norm that is non-finite
  or above `anomaly_norm`, at most once per `anomaly_gap` updates; the anomaly is decided before clipping.
  Pre-clip gradient norms (total, top 10, tracked tensors with q/k/v split) are read before any clipping or
  rescaling. Also recorded: relative updates against the pre-update weight norm, AdamW moment statistics, and
  attention statistics from an eval-mode, no-grad pass over the same batch (fast path off for that pass only,
  RNG forked). Attention statistics use the true token validity: the block's padding before the captured
  block's all-padded-row fallback, and `map_valid` for the roadgraph. They are reported pooled and per head.
- Snapshots. A rolling snapshot at every `snapshot_every` boundary, and a failure snapshot. Each carries
  RNG/sampler fields that match each other, the model variant, the backend flags and the update phase. A failure
  snapshot is directly replayable only when the failure came before the optimizer step; `restore_snapshot`
  refuses every other phase, a model-variant mismatch, and, unless told otherwise, a backend mismatch.
- Recording failures. When the run fails, the failure row, the failure snapshot and the flush are attempted
  independently. Their errors are reported. The original exception is re-raised.
- Diagnostic variants, only with `diagnostic_observation=True`:
  - B: lr 3e-4, standard attention;
  - L: lr 1e-4, standard attention;
  - Q: lr 3e-4, `qk_rms` attention.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time

import numpy as np
import torch
from einops import rearrange

from formal_data_boundary_v3 import require
from formal_native_model_v4 import SceneModel, attention_parts, pack_inputs
from formal_s6_train_v2 import evaluate, measure_flops, paired_seed

MAX_NORM = 5.0
EPS = 1e-6
ADAM_EPS = 1e-4
VARIANTS = {"B": (3e-4, "standard"), "L": (1e-4, "standard"), "Q": (3e-4, "qk_rms")}
TRACKED_PATTERNS = ("backbone.encoder.blocks.", "backbone.pos_emb_interact.", "backbone.pos_emb_road.",
                    "backbone.roadgraph.model.layers.0.self_attn.", "backbone.projection2.")
SUBSAMPLE_LIMIT = 1 << 22
REPLAYABLE_FAILURE = "before_optimizer_step"


class ResumableBatches:
    """The v2 `batches()` sequence: continuous shuffled epochs of `torch.randperm(count)`, fixed batch size."""

    def __init__(self, count, size, pending=None):
        require(count > 0, "empty D0 dataset")
        self.count, self.size = count, size
        self.pending = [] if pending is None else list(pending)

    def __iter__(self):
        return self

    def __next__(self):
        while len(self.pending) < self.size:
            self.pending.extend(torch.randperm(self.count).tolist())
        batch = self.pending[:self.size]
        del self.pending[:self.size]
        return batch

    def state(self):
        return {"count": self.count, "size": self.size, "pending": list(self.pending)}


def resolve_variant(spec):
    """Return (learning_rate, attention, variant or None), enforcing the diagnostic-only variants."""
    variant = spec.get("diagnostic_variant")
    if variant is None:
        return spec["learning_rate"], "standard", None
    require(spec.get("diagnostic_observation") is True, "diagnostic variants require diagnostic_observation=True")
    require(variant in VARIANTS, "unregistered diagnostic variant")
    learning_rate, attention = VARIANTS[variant]
    require(spec["learning_rate"] == learning_rate, "diagnostic variant and learning rate disagree")
    require(spec["head"] in ("raw_waypoint", "output_only_frozen_D"), "diagnostic variants cover the two main arms")
    return learning_rate, attention, variant


def clipped_parameters(model, optimizer):
    """Exactly the optimizer's trainable parameters that hold a gradient, with names (v5 rule)."""
    names = {id(parameter): name for name, parameter in model.named_parameters()}
    codec = getattr(model, "codec", None)
    if codec is not None:
        require(all(parameter.grad is None for parameter in codec.parameters()),
                "frozen codec parameters hold gradients")
    chosen = []
    for group in optimizer.param_groups:
        for parameter in group["params"]:
            require(parameter.requires_grad and id(parameter) in names, "optimizer parameter differs from model")
            if parameter.grad is not None:
                chosen.append((names[id(parameter)], parameter))
    return chosen


def nonfinite_report(named):
    rows = []
    for name, tensor in named:
        tensor = tensor.detach()
        if not tensor.is_floating_point():
            continue
        nan = int(torch.isnan(tensor).sum().item())
        posinf = int(torch.isposinf(tensor).sum().item())
        neginf = int(torch.isneginf(tensor).sum().item())
        if nan or posinf or neginf:
            rows.append({"name": name, "nan": nan, "posinf": posinf, "neginf": neginf, "numel": tensor.numel()})
    return rows


def preclip(model, optimizer, step, detail):
    """The v5 element check and FP32 total norm, before any clipping. On a non-finite element the
    per-parameter report goes into `detail`, then the run stops."""
    parameters = clipped_parameters(model, optimizer)
    if parameters:
        finite = torch.stack([torch.isfinite(parameter.grad).all() for _, parameter in parameters])
        if not bool(finite.all()):
            detail["nonfinite_gradient_parameters"] = nonfinite_report(
                [(name, parameter.grad) for name, parameter in parameters])
            require(False, f"nonfinite S6 gradient element at update {step}")
    grads = [parameter.grad for _, parameter in parameters]
    before = torch.nn.utils.get_total_norm(grads).item()
    return parameters, grads, before


def apply_clip(parameters, grads, before, step, counts):
    """v5 clipping given the pre-clip FP32 norm; returns (step record, fallback event or None)."""
    if math.isfinite(before):
        torch.nn.utils.clip_grad_norm_([parameter for _, parameter in parameters], MAX_NORM,
                                       error_if_nonfinite=False)
        if before > MAX_NORM:
            counts["ordinary_clipped"] = counts.get("ordinary_clipped", 0) + 1
        return {"grad_norm_fp32": before, "clip_coefficient": min(1.0, MAX_NORM / (before + EPS)),
                "rescaled": False}, None
    require(before == math.inf, f"invalid S6 total gradient norm at update {step}")
    norms = [torch.linalg.vector_norm(grad.detach(), dtype=torch.float64) for grad in grads]
    total = torch.linalg.vector_norm(torch.stack(norms)).item()
    require(math.isfinite(total) and total > 0, f"nonfinite FP64 S6 gradient norm at update {step}")
    coefficient = min(1.0, MAX_NORM / (total + EPS))
    with torch.no_grad():
        for grad in grads:
            grad.copy_((grad.to(torch.float64) * coefficient).to(grad.dtype))
    top = sorted(((name, norm.item()) for (name, _), norm in zip(parameters, norms)),
                 key=lambda pair: (-pair[1], pair[0]))[:10]
    event = {"update": step, "total_gradient_norm_fp32": "+inf", "total_gradient_norm_fp64": total,
             "clip_coefficient": coefficient,
             "top_parameter_norms": [{"parameter": name, "norm": norm} for name, norm in top]}
    return {"grad_norm_fp32": "+inf", "grad_norm_fp64": total, "clip_coefficient": coefficient,
            "rescaled": True}, event


def clip_s6_gradients(model, optimizer, step, counts, detail):
    """preclip + apply_clip (the v5 operation as one call; used by replay and tests)."""
    parameters, grads, before = preclip(model, optimizer, step, detail)
    return apply_clip(parameters, grads, before, step, counts)


def check_after_update(model, optimizer, step, detail):
    """Every trainable parameter and every floating AdamW state tensor (including `step`) must be finite."""
    named = [(name, p.detach()) for name, p in model.named_parameters() if p.requires_grad]
    states = []
    for name, p in model.named_parameters():
        for key, value in optimizer.state.get(p, {}).items():
            if isinstance(value, torch.Tensor) and value.is_floating_point():
                states.append((name + ":" + key, value.detach()))
    # Reduce per device, then combine in Python: non-capturable, non-fused AdamW keeps `step` on the CPU while
    # parameters and moments live on the model device, and torch.stack refuses mixed devices (review 2, B2).
    by_device = {}
    for _, tensor in named + states:
        by_device.setdefault(tensor.device, []).append(torch.isfinite(tensor).all())
    if not all(bool(torch.stack(flags).all()) for flags in by_device.values()):
        bad = nonfinite_report(named + states)
        detail["nonfinite_after_update"] = bad
        raise ValueError("nonfinite parameter or AdamW state after update %d: %s"
                         % (step, [row["name"] for row in bad][:20]))


def _quantiles(values, qs=(0.5, 0.99, 0.999)):
    """Quantiles from a deterministic stride subsample (no RNG); `max` and `n` from all values."""
    flat = values.detach().float().reshape(-1)
    if flat.numel() == 0:
        return None
    sample = flat if flat.numel() <= SUBSAMPLE_LIMIT else flat[::math.ceil(flat.numel() / SUBSAMPLE_LIMIT)]
    probs = torch.tensor(qs, dtype=sample.dtype, device=sample.device)
    out = dict(zip(["p%g" % (100 * q) for q in qs], torch.quantile(sample, probs).tolist()))
    out.update(max=float(flat.max()), n=int(flat.numel()), quantiles_subsampled=bool(sample.numel() < flat.numel()))
    return out


def tracked(model):
    return [(name, p) for name, p in model.named_parameters()
            if p.requires_grad and name.startswith(TRACKED_PATTERNS)]


def _split(name, tensor):
    """In-projection tensors split into q/k/v parts; others as is."""
    if name.endswith("in_proj_weight") or name.endswith("in_proj_bias"):
        third = tensor.shape[0] // 3
        return [(name + "[q]", tensor[:third]), (name + "[k]", tensor[third:2 * third]),
                (name + "[v]", tensor[2 * third:])]
    return [(name, tensor)]


def gradient_stats(model, optimizer):
    """Pre-clip gradient norms (FP64): total, global top 10, and the tracked tensors with q/k/v split."""
    named = clipped_parameters(model, optimizer)
    norms = [(name, torch.linalg.vector_norm(p.grad.detach(), dtype=torch.float64)) for name, p in named]
    total = torch.linalg.vector_norm(torch.stack([n for _, n in norms])).item() if norms else 0.0
    rows = {}
    for name, p in tracked(model):
        if p.grad is not None:
            for part, tensor in _split(name, p.grad.detach()):
                rows[part] = torch.linalg.vector_norm(tensor, dtype=torch.float64).item()
    top = sorted(((name, n.item()) for name, n in norms), key=lambda pair: (-pair[1], pair[0]))[:10]
    return {"preclip_total_norm_fp64": total, "tracked_grad_norms": rows,
            "top_grad_norms": [{"parameter": n, "norm": v} for n, v in top]}


def parameter_update_stats(before, model, optimizer):
    """Weight norms before the update, relative update ||delta|| / ||w_before||, AdamW moments and
    eps-dominance (share of entries with sqrt(v_hat) < eps) for the tracked tensors, plus a global summary."""
    out = {}
    beta2 = optimizer.param_groups[0]["betas"][1]
    for name, p in tracked(model):
        state = optimizer.state.get(p, {})
        step = float(state["step"]) if state.get("step") is not None else 0.0
        correction = 1 - beta2 ** step if step > 0 else 1.0
        parts_now = _split(name, p.detach())
        parts_old = _split(name, before[name])
        parts_m = _split(name, state["exp_avg"]) if "exp_avg" in state else [None] * len(parts_now)
        parts_v = _split(name, state["exp_avg_sq"]) if "exp_avg_sq" in state else [None] * len(parts_now)
        for (part, now), (_, old), m, v in zip(parts_now, parts_old, parts_m, parts_v):
            old_norm = torch.linalg.vector_norm(old, dtype=torch.float64).item()
            delta = torch.linalg.vector_norm(now.double() - old.double()).item()
            row = {"weight_norm_before": old_norm,
                   "relative_update": delta / old_norm if old_norm > 0 else None}
            if m is not None and v is not None:
                vhat_sqrt = (v[1].double() / correction).sqrt()
                row.update(exp_avg_norm=torch.linalg.vector_norm(m[1], dtype=torch.float64).item(),
                           sqrt_vhat=_quantiles(vhat_sqrt),
                           eps_dominated_share=float((vhat_sqrt < ADAM_EPS).double().mean()))
            out[part] = row
    dominated, count, ratios = 0.0, 0, []
    for p in (q for group in optimizer.param_groups for q in group["params"]):
        state = optimizer.state.get(p, {})
        if "exp_avg_sq" in state and state.get("step") is not None and float(state["step"]) > 0:
            correction = 1 - beta2 ** float(state["step"])
            vhat_sqrt = (state["exp_avg_sq"].double() / correction).sqrt().reshape(-1)
            dominated += (vhat_sqrt < ADAM_EPS).double().sum().item()
            count += vhat_sqrt.numel()
            ratios.append((vhat_sqrt / ADAM_EPS).float())
    out["_global"] = {"eps_dominated_share": dominated / count if count else None,
                      "sqrt_vhat_over_eps": _quantiles(torch.cat(ratios)) if ratios else None}
    return out


def _attention_summary(scores, actual, query_valid, key_valid, q_raw, k_raw):
    """Stats over truly valid query rows and keys.

    scores: raw logits [N, H, L, L] (no mask); actual: logits the layer softmaxes (with its additive mask);
    query_valid / key_valid: [N, L] true validity; q_raw / k_raw: [N, H, L, d] pre-normalization Q/K.
    """
    heads = scores.shape[1]
    qv = query_valid[:, None, :].expand(-1, heads, -1)                      # [N, H, L]
    pair = qv.unsqueeze(-1) & key_valid[:, None, None, :]                   # [N, H, L, L]
    kv = key_valid[:, None, None, :].expand_as(scores)

    def one(sl):
        s, a, q_ok, p_ok, k_ok = scores[:, sl], actual[:, sl], qv[:, sl], pair[:, sl], kv[:, sl]
        row = {"valid_query_rows": int(q_ok.sum().item())}
        if row["valid_query_rows"] == 0:
            return row
        row["abs_logit"] = _quantiles(s[p_ok].abs())
        masked = s.masked_fill(~k_ok, -math.inf)[q_ok]                        # [R, L]
        counts = k_ok[q_ok].sum(-1)
        if masked.shape[-1] >= 2:
            top2 = masked.topk(2, dim=-1).values
            gaps = (top2[:, 0] - top2[:, 1])[counts >= 2]
            row["top2_gap"] = _quantiles(gaps, (0.5,)) if gaps.numel() else None
        probs = torch.softmax(masked, dim=-1)
        entropy = -(probs * torch.log(probs.clamp_min(1e-30))).sum(-1)
        # Positive entropy (nats) over valid keys; the low tail shows attention collapsing onto a few keys.
        row["entropy_over_valid_keys"] = _quantiles(entropy, (0.01, 0.05, 0.5))
        row["entropy_min"] = float(entropy.min())
        used = torch.softmax(a, dim=-1)[q_ok]                                 # what the layer actually used
        row["masked_mass_max"] = float((used * (~k_ok[q_ok])).sum(-1).max())
        qr = q_raw[:, sl].pow(2).mean(-1).sqrt()[q_ok]
        kr = k_raw[:, sl].pow(2).mean(-1).sqrt()[key_valid[:, None, :].expand(-1, heads, -1)[:, sl]]
        row["q_rms_median"], row["k_rms_median"] = float(qr.median()), float(kr.median())
        return row

    return {"pooled": one(slice(None)), "per_head": [one(slice(h, h + 1)) for h in range(heads)]}


def attention_stats(model, packed):
    """Eval-mode, no-grad pass over `packed`. Block pre-hooks capture the true token padding before the captured
    block's all-padded-row fallback; layer pre-hooks read each attention layer's own input and mask."""
    blocks = list(model.backbone.encoder.blocks)
    road_layer = model.backbone.roadgraph.model.layers[0]
    results, handles, token_valid = {}, [], {}
    map_valid = packed[3].reshape(-1, packed[3].shape[-1])

    def block_hook(index):
        def hook(block, args):
            x, mask = args[0], (args[1] if len(args) > 1 else None)
            valid = torch.ones(x.shape[:3], dtype=torch.bool, device=x.device) if mask is None else ~mask
            token_valid[index] = rearrange(valid, block.in_pattern_mask)
        return hook

    def main_hook(index):
        def hook(layer, args, kwargs):
            x = args[0]
            mask = kwargs.get("src_mask")
            normalize = type(layer).__name__ == "QKRMSEncoderLayer"
            h = layer.norm1(x)
            q_raw, k_raw, _, scores_raw = attention_parts(layer, h, None, normalize=False)
            if normalize:
                _, _, _, scores = attention_parts(layer, h, None, normalize=True)
            else:
                scores = scores_raw
            heads = layer.self_attn.num_heads
            actual = scores if mask is None else scores + mask.reshape(len(x), heads, x.shape[1], x.shape[1])
            valid = token_valid[index]
            require(tuple(valid.shape) == tuple(x.shape[:2]), "block padding does not match the layer input")
            row = _attention_summary(scores, actual, valid, valid, q_raw, k_raw)
            row["normalized"] = normalize
            results["encoder.%d.%s" % (index, "temporal" if index % 2 == 0 else "spacial")] = row
        return hook

    def road_hook(layer, args, kwargs):
        x = args[0]
        padding = kwargs.get("src_key_padding_mask")
        require(not layer.norm_first and padding is not None and tuple(map_valid.shape) == tuple(x.shape[:2]),
                "unexpected roadgraph layer call")
        q_raw, k_raw, _, scores = attention_parts(layer, x, None, normalize=False)
        additive = padding.float() if padding.dtype.is_floating_point else \
            torch.zeros(padding.shape, device=x.device).masked_fill(padding, -math.inf)
        actual = scores + additive[:, None, None, :]
        results["roadgraph.0"] = _attention_summary(scores, actual, map_valid, map_valid, q_raw, k_raw)

    training = model.training
    fastpath = torch.backends.mha.get_fastpath_enabled()
    devices = [packed[0].device.index or 0] if packed[0].device.type == "cuda" else []
    with torch.random.fork_rng(devices=devices):
        try:
            torch.backends.mha.set_fastpath_enabled(False)
            for index, block in enumerate(blocks):
                handles.append(block.register_forward_pre_hook(block_hook(index)))
                handles.append(block.tfm_layer.register_forward_pre_hook(main_hook(index), with_kwargs=True))
            if model.q in ("full", "ego_map"):
                handles.append(road_layer.register_forward_pre_hook(road_hook, with_kwargs=True))
            model.eval()
            with torch.no_grad():
                model.predict(packed)
        finally:
            for handle in handles:
                handle.remove()
            torch.backends.mha.set_fastpath_enabled(fastpath)
            model.train(training)
    return results


def backend_settings():
    def flag(name):
        function = getattr(torch.backends.cuda, name, None)
        return function() if callable(function) else None
    return {"torch": torch.__version__, "tf32_matmul": torch.backends.cuda.matmul.allow_tf32,
            "tf32_cudnn": torch.backends.cudnn.allow_tf32, "cudnn_deterministic": torch.backends.cudnn.deterministic,
            "cudnn_benchmark": torch.backends.cudnn.benchmark,
            "deterministic_algorithms": torch.are_deterministic_algorithms_enabled(),
            "mha_fastpath": torch.backends.mha.get_fastpath_enabled(),
            "sdp_flash": flag("flash_sdp_enabled"), "sdp_mem_efficient": flag("mem_efficient_sdp_enabled"),
            "sdp_math": flag("math_sdp_enabled"), "sdp_cudnn": flag("cudnn_sdp_enabled")}


def rng_state(cuda_devices):
    return {"cpu": torch.random.get_rng_state(), "cuda": [torch.cuda.get_rng_state(i) for i in cuda_devices],
            "numpy": np.random.get_state(), "python": random.getstate()}


def model_variant(model, optimizer):
    return {"attention": model.attention, "head": model.head, "q": model.q,
            "max_lr": optimizer.param_groups[0].get("max_lr")}


def snapshot(model, optimizer, scheduler, sampler_state, rng, completed, kind, position):
    """Full training state for replay; RNG and sampler fields always refer to the same instant."""
    return {"kind": kind, "completed_updates": completed, "state_position": position,
            "model": model.state_dict(), "optimizer": optimizer.state_dict(), "scheduler": scheduler.state_dict(),
            "sampler": sampler_state, "rng": rng, "variant": model_variant(model, optimizer),
            "backend": backend_settings()}


def restore_snapshot(payload, model, optimizer, scheduler, *, check_backend=True):
    """Restore a rolling snapshot, or a failure snapshot taken before the optimizer step; returns the sampler.
    Replay only (never used by a production run). Refuses non-replayable phases and variant mismatches, and
    backend mismatches unless `check_backend=False`."""
    require(payload["kind"] == "rolling" or payload.get("state_position") == REPLAYABLE_FAILURE,
            "this snapshot phase cannot be replayed directly")
    require(payload["variant"] == model_variant(model, optimizer), "snapshot model variant differs")
    if check_backend:
        require(payload["backend"] == backend_settings(), "snapshot backend settings differ")
    model.load_state_dict(payload["model"])
    optimizer.load_state_dict(payload["optimizer"])
    scheduler.load_state_dict(payload["scheduler"])
    rng = payload["rng"]
    torch.random.set_rng_state(rng["cpu"])
    for index, state in enumerate(rng["cuda"]):
        torch.cuda.set_rng_state(state, index)
    np.random.set_state(rng["numpy"])
    random.setstate(rng["python"])
    sampler = payload["sampler"]
    return ResumableBatches(sampler["count"], sampler["size"], sampler["pending"])


def build(ns, config, spec, codec, device):
    """Model, optimizer and scheduler exactly as v5 builds them (seeded first)."""
    learning_rate, attention, _ = resolve_variant(spec)
    paired_seed(spec["seed"], device)
    model = SceneModel(ns, config, spec["q"], spec["head"], codec, attention=attention).to(device)
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                  lr=learning_rate, weight_decay=1e-4, eps=ADAM_EPS)
    scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=learning_rate, total_steps=spec["updates"])
    return model, optimizer, scheduler


BEFORE_OPTIMIZER = ("drawing", "forward", "backward", "clipping")


def _position(phase):
    """Where model/optimizer/scheduler stand relative to the failing update; only the first is replayable."""
    if phase in BEFORE_OPTIMIZER:
        return REPLAYABLE_FAILURE
    if phase == "optimizer_step":
        return "during_optimizer_step"
    if phase == "optimizer_stepped":
        return "after_optimizer_before_scheduler"
    return "after_failing_update"


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check, *,
             record_rescaled=None, on_validation=None, on_failure=None, recorder=None,
             diag_every=100, anomaly_norm=100.0, anomaly_gap=10, snapshot_every=960):
    seed, head, learning_rate, updates = (spec[key] for key in ("seed", "head", "learning_rate", "updates"))
    require(type(updates) is int and updates >= 20 and updates % 20 == 0,
            "U/20 must be an exact positive integer update interval")
    require(learning_rate in ([3e-4] if head == "joint_original" else [1e-4, 3e-4, 1e-3]),
            "learning rate outside registered head grid")
    _, attention, variant = resolve_variant(spec)
    require(recorder is not None or spec.get("diagnostic_observation") is not True,
            "a diagnostic run needs a recorder")
    record_ids = None
    if recorder is not None:
        record_ids = getattr(d0, "record_ids", None)
        require(record_ids is not None and len(record_ids) == len(d0), "diagnostics need D0 record IDs")
        require(type(diag_every) is int and diag_every > 0 and type(snapshot_every) is int and snapshot_every > 0,
                "diagnostic cadences must be positive integers")
    job_started = time.monotonic()
    validations, losses, rescaled_steps = [], [], []
    counts = {"ordinary_clipped": 0, "diagnostics": 0}
    progress = {"phase": "setup", "completed_updates": 0, "detail": {}, "pre_step": None}
    state = {"accounting": None, "training_started": None, "step0_V0_ADE": None, "objects": None}
    cuda_devices = [device.index or 0] if device.type == "cuda" else []
    try:
        check()
        model, optimizer, scheduler = build(ns, config, spec, codec, device)
        progress["phase"] = "flops_measurement"
        indices = [i % len(d0) for i in range(32)]
        state["accounting"] = measure_flops(model, pack_inputs([d0[i] for i in indices], device),
                                            d0_targets[indices].to(device), check)
        if recorder is not None:
            progress["phase"] = "step0_evaluation"
            with torch.random.fork_rng(devices=cuda_devices):
                state["step0_V0_ADE"] = evaluate(model, v0, v0_targets, device, check)
            model.train()
            ids_raw = json.dumps(list(record_ids), separators=(",", ":")).encode("utf-8")
            recorder.diagnostic({"kind": "step0_V0", "update": 0, "V0_ADE": state["step0_V0_ADE"],
                                 "variant": variant, "attention": attention,
                                 "d0_record_ids": {"count": len(record_ids),
                                                   "sha256": hashlib.sha256(ids_raw).hexdigest()}})
        sampler = ResumableBatches(len(d0), 32)
        state["objects"] = (model, optimizer, scheduler, sampler)
        best_box = {"best": float("inf"), "best_step": None, "best_state": None}
        progress["phase"] = "training"
        state["training_started"] = time.monotonic()
        _loop(model, optimizer, scheduler, sampler, d0, d0_targets, v0, v0_targets, updates, device, check,
              losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, best_box,
              recorder, record_ids, cuda_devices, diag_every, anomaly_norm, anomaly_gap, snapshot_every)
        progress["phase"] = "finalization"
        return _finish(model, device, check, state, updates, spec, seed, head, learning_rate, attention, variant,
                       rescaled_steps, counts, best_box, validations, losses)
    except BaseException as exc:
        now = time.monotonic()
        detail = dict(progress["detail"])
        report = {"error": str(exc)[:2000], "phase": progress["phase"],
                  "last_completed_update": progress["completed_updates"], "scheduler_horizon": updates,
                  "losses": losses, "validations": validations,
                  "rescaled_steps": rescaled_steps, "rescaled_count": len(rescaled_steps),
                  "ordinary_clip_count": counts["ordinary_clipped"], "accounting": state["accounting"],
                  "step0_V0_ADE": state["step0_V0_ADE"], "diagnostic_variant": variant, "attention": attention,
                  "failure_detail": detail,
                  "training_seconds": None if state["training_started"] is None else now - state["training_started"],
                  "job_seconds": now - job_started}
        errors = []
        if recorder is not None:
            def failure_row():
                recorder.diagnostic({"kind": "failure", **{k: v for k, v in report.items()
                                                           if k not in ("losses", "validations", "rescaled_steps")}})

            def failure_snapshot():
                pre = progress["pre_step"]
                if state["objects"] is None or pre is None or "update" not in detail:
                    return
                model, optimizer, scheduler, _ = state["objects"]
                payload = snapshot(model, optimizer, scheduler, pre["sampler"], pre["rng"],
                                   progress["completed_updates"], "failure", _position(detail.get("phase")))
                payload.update(failing_update=detail["update"], failing_batch=detail.get("batch"),
                               failing_phase=detail.get("phase"))
                recorder.snapshot("failure", payload)

            for label, action in (("failure_row", failure_row), ("failure_snapshot", failure_snapshot),
                                  ("flush", recorder.flush)):
                try:
                    action()
                except Exception as record_error:  # never mask the original training failure
                    errors.append({"step": label, "error": str(record_error)[:500]})
                    print("diagnostic %s could not be written: %s" % (label, str(record_error)[:500]),
                          file=sys.stderr)
        report["recording_errors"] = errors
        if on_failure is not None:
            try:
                on_failure(report)
            except Exception as record_error:
                print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
        raise


def _loop(model, optimizer, scheduler, sampler, d0, d0_targets, v0, v0_targets, updates, device, check,
          losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, box,
          recorder, record_ids, cuda_devices, diag_every, anomaly_norm, anomaly_gap, snapshot_every):
    last_anomaly = -anomaly_gap
    for step in range(1, updates + 1):
        progress["pre_step"] = None
        detail = progress["detail"]
        detail.clear()
        detail.update(update=step, phase="pre_step_check")
        check()
        model.train()
        if recorder is not None:
            # Same instant for RNG and sampler: before this update draws its batch or any dropout mask.
            progress["pre_step"] = {"rng": rng_state(cuda_devices), "sampler": sampler.state()}
        detail.update(update=step, phase="drawing")
        batch = next(sampler)
        rate_used = optimizer.param_groups[0]["lr"]
        beta1_used = optimizer.param_groups[0]["betas"][0]
        detail.update(phase="forward", batch=list(batch), learning_rate_used=rate_used, beta1_used=beta1_used)
        if record_ids is not None:
            detail["record_ids"] = [record_ids[i] for i in batch]
        packed = pack_inputs([d0[i] for i in batch], device)
        truth = d0_targets[batch].to(device)
        optimizer.zero_grad(set_to_none=True)
        loss = model.loss(packed, truth)
        loss_value = loss.item()
        detail["loss"] = loss_value if math.isfinite(loss_value) else repr(loss_value)
        require(math.isfinite(loss_value), "nonfinite S6 loss")
        detail["phase"] = "backward"
        loss.backward()
        detail["phase"] = "clipping"
        parameters, grads, before = preclip(model, optimizer, step, detail)
        scheduled = recorder is not None and step % diag_every == 0
        anomaly = (recorder is not None and not scheduled and step - last_anomaly >= anomaly_gap
                   and (not math.isfinite(before) or before > anomaly_norm))
        diagnose = scheduled or anomaly
        grad_stats = gradient_stats(model, optimizer) if diagnose else None  # before any clipping or rescaling
        row, event = apply_clip(parameters, grads, before, step, counts)
        if event is not None:
            rescaled_steps.append(event)
            if record_rescaled is not None:
                record_rescaled(event)
        weights_before = {name: p.detach().clone() for name, p in tracked(model)} if diagnose else None
        detail["phase"] = "optimizer_step"
        optimizer.step()
        detail["phase"] = "optimizer_stepped"
        scheduler.step()
        detail["phase"] = "scheduler_stepped"
        check_after_update(model, optimizer, step, detail)
        detail["phase"] = "checked"
        losses.append({"update": step, "loss": loss_value, "learning_rate_used": rate_used,
                       "beta1_used": beta1_used})
        progress["completed_updates"] = step
        if recorder is not None:
            recorder.step({"update": step, "loss": loss_value, "learning_rate_used": rate_used,
                           "beta1_used": beta1_used, **row, "batch": list(batch)})
        if diagnose:
            if anomaly:
                last_anomaly = step
            counts["diagnostics"] += 1
            recorder.diagnostic({"kind": "scheduled" if scheduled else "anomaly", "update": step,
                                 "grad_norm_fp32": row["grad_norm_fp32"], "rescaled": row["rescaled"],
                                 "gradients": grad_stats,
                                 "parameters": parameter_update_stats(weights_before, model, optimizer),
                                 "attention": attention_stats(model, packed)})
        if step % (updates // 20) == 0:
            detail["phase"] = "validation"
            value = evaluate(model, v0, v0_targets, device, check)
            validations.append({"update": step, "V0_ADE": value})
            improved = value < box["best"]
            if improved:
                box["best"], box["best_step"] = value, step
                box["best_state"] = {key: value.detach().cpu().clone() for key, value in model.state_dict().items()}
            if on_validation is not None:
                on_validation({"validations": [dict(item) for item in validations], "best_update": box["best_step"],
                               "best_V0_ADE": box["best"], "rescaled_count": len(rescaled_steps),
                               "ordinary_clip_count": counts["ordinary_clipped"]},
                              box["best_state"] if improved else None)
            if recorder is not None:
                recorder.diagnostic({"kind": "validation", "update": step, "V0_ADE": value})
        if recorder is not None and step % snapshot_every == 0:
            recorder.snapshot("rolling", snapshot(model, optimizer, scheduler, sampler.state(),
                                                  rng_state(cuda_devices), step, "rolling", "boundary"))
    progress["detail"].clear()
    progress["pre_step"] = None


def _finish(model, device, check, state, updates, spec, seed, head, learning_rate, attention, variant,
            rescaled_steps, counts, box, validations, losses):
    check()
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    accounting = state["accounting"]
    accounting.update(actual_updates=updates, training_flops_proxy=accounting["fixed_batch_forward_backward_flops"] * updates)
    return box["best_state"], {
        "seed": seed, "q": spec["q"], "head": head, "learning_rate": learning_rate,
        "actual_updates": updates, "batch_size": 32, "precision": "fp32",
        "optimizer": "AdamW(weight_decay=1e-4,eps=1e-4)", "gradient_clip": MAX_NORM,
        "initialization": "captured original init_weights (native v3 rule, native v4 model), frozen codec untouched",
        "attention": attention, "diagnostic_variant": variant,
        "diagnostic_observation": spec.get("diagnostic_observation", False),
        "step0_V0_ADE": state["step0_V0_ADE"], "diagnostic_records": counts["diagnostics"],
        "scheduler_horizon": updates, "ordinary_clip_count": counts["ordinary_clipped"],
        "gradient_norm_rescaled_count": len(rescaled_steps), "gradient_norm_rescaled_steps": rescaled_steps,
        "scheduler": "OneCycleLR(max_lr=learning_rate,total_steps=U)",
        "best_update": box["best_step"], "best_V0_ADE": box["best"], "validations": validations,
        "losses": losses, "accounting": accounting,
        "training_seconds": time.monotonic() - state["training_started"],
        "shared_resource_timing": spec["shared_resource_timing"]}
