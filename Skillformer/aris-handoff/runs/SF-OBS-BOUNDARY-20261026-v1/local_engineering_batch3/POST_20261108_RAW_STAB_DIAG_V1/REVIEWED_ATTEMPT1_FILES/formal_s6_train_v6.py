# -*- coding: utf-8 -*-
"""S6 training v6: the v5 loop plus failure-site evidence and diagnostics, for the 2026-11-08 diagnostics.

Unchanged from v5 (the training definition): seed handling, model construction order and v3 initialization (via
native v4), AdamW(weight_decay=1e-4, eps=1e-4), OneCycleLR(max_lr=lr, total_steps=U), batch 32, SmoothL1 loss,
norm-5 clipping on the optimizer parameter set, the FP64 total-norm fallback, non-finite loss / gradient-element
fail-stop, V0 evaluation every U/20 updates, best-checkpoint rule and the prefix callback.

Added. All of it is observation; none of it changes a parameter, a gradient or a random stream:
- `ResumableBatches`: yields exactly the sequence of v2 `batches()` (same randperm calls), but its state can be
  saved.
- Per-update row to `recorder.step`: loss, LR and beta1 used, FP32 pre-clip norm, FP64 norm on fallback steps,
  clip coefficient, fallback flag and the batch's D0 indices.
- On a non-finite gradient element: names and NaN/+inf/-inf counts per parameter. On a non-finite loss: its
  value. Both go with the failing update's batch, before the run stops.
- After every optimizer step: every trainable parameter and every AdamW state tensor must be finite (fail-stop
  with names).
- Every `diag_every` updates (and on an anomaly, at most once per `anomaly_gap` updates):
  - Q/K/V-split and per-tensor pre-clip gradient norms, weight norms and relative updates for the tracked
    tensors;
  - AdamW moment statistics, including the share of entries where sqrt(v_hat) < eps;
  - attention statistics from an eval-mode, no-grad pass over the same batch (fast path disabled for that pass
    only, RNG forked): logit quantiles, top-2 gap, entropy and masked mass over valid rows and keys, plus head
    Q/K RMS, for the six main encoder layers and the roadgraph layer.
- Step-0 V0 evaluation before the first update (diagnostic; never part of the prefix, U or any selection).
- A rolling full-state snapshot every `snapshot_every` updates, and a failure snapshot. Contents: model,
  optimizer, scheduler, CPU/CUDA RNG, sampler, and backend settings.
- Diagnostic variants B / L / Q, only with `diagnostic_observation=True`:
  - B: lr 3e-4, standard attention;
  - L: lr 1e-4, standard attention;
  - Q: lr 3e-4, `qk_rms` attention (native v4).

  Without a variant the model is standard.
"""
from __future__ import annotations

import math
import random
import sys
import time

import numpy as np
import torch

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
        nan = int(torch.isnan(tensor).sum().item())
        posinf = int(torch.isposinf(tensor).sum().item())
        neginf = int(torch.isneginf(tensor).sum().item())
        if nan or posinf or neginf:
            rows.append({"parameter": name, "nan": nan, "posinf": posinf, "neginf": neginf,
                         "numel": tensor.numel()})
    return rows


def clip_s6_gradients(model, optimizer, step, counts, detail):
    """v5 clipping, returning the step record. Before failing on a non-finite element, the per-parameter
    report goes into `detail`."""
    parameters = clipped_parameters(model, optimizer)
    if parameters:
        finite = torch.stack([torch.isfinite(parameter.grad).all() for _, parameter in parameters])
        if not bool(finite.all()):
            detail["nonfinite_gradient_parameters"] = nonfinite_report(
                [(name, parameter.grad) for name, parameter in parameters])
            require(False, f"nonfinite S6 gradient element at update {step}")
    grads = [parameter.grad for _, parameter in parameters]
    before = torch.nn.utils.get_total_norm(grads).item()
    if math.isfinite(before):
        torch.nn.utils.clip_grad_norm_([parameter for _, parameter in parameters], MAX_NORM,
                                       error_if_nonfinite=False)
        if before > MAX_NORM:
            counts["ordinary_clipped"] += 1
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


def check_after_update(model, optimizer, step):
    named = [(name, p) for name, p in model.named_parameters() if p.requires_grad]
    tensors = [p.detach() for _, p in named]
    states = []
    for name, p in named:
        state = optimizer.state.get(p, {})
        for key in ("exp_avg", "exp_avg_sq"):
            if key in state:
                states.append((name + ":" + key, state[key]))
    flags = torch.stack([torch.isfinite(t).all() for t in tensors + [s for _, s in states]])
    if not bool(flags.all()):
        bad = nonfinite_report([(n, t.detach()) for n, t in named] + states)
        raise ValueError("nonfinite parameter or AdamW state after update %d: %s"
                         % (step, [row["parameter"] for row in bad][:20]))


def _subsample(values):
    flat = values.reshape(-1)
    if flat.numel() > SUBSAMPLE_LIMIT:
        flat = flat[::math.ceil(flat.numel() / SUBSAMPLE_LIMIT)]  # deterministic stride, no RNG
    return flat


def _quantiles(values, qs=(0.5, 0.99, 0.999)):
    flat = _subsample(values.detach().float())
    if flat.numel() == 0:
        return None
    probs = torch.tensor(qs, dtype=flat.dtype, device=flat.device)
    out = torch.quantile(flat, probs).tolist()
    return dict(zip(["p%g" % (100 * q) for q in qs], out), max=float(flat.max()))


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
    """Pre-clip gradient norms of the tracked tensors (q/k/v split) and the global top 10."""
    named = clipped_parameters(model, optimizer)
    rows = {}
    for name, p in tracked(model):
        if p.grad is not None:
            for part, tensor in _split(name, p.grad.detach()):
                rows[part] = torch.linalg.vector_norm(tensor, dtype=torch.float64).item()
    top = sorted(((name, torch.linalg.vector_norm(p.grad.detach(), dtype=torch.float64).item())
                  for name, p in named), key=lambda pair: (-pair[1], pair[0]))[:10]
    return {"tracked_grad_norms": rows, "top_grad_norms": [{"parameter": n, "norm": v} for n, v in top]}


def parameter_update_stats(before, model, optimizer):
    """Weight norms, relative updates, AdamW moments and eps-dominance for the tracked tensors, plus global."""
    out = {}
    for name, p in tracked(model):
        state = optimizer.state.get(p, {})
        step = state.get("step")
        step = float(step) if step is not None else 0.0
        beta2 = optimizer.param_groups[0]["betas"][1]
        correction = 1 - beta2 ** step if step > 0 else 1.0
        parts_now = _split(name, p.detach())
        parts_old = _split(name, before[name])
        parts_m = _split(name, state["exp_avg"]) if "exp_avg" in state else [None] * len(parts_now)
        parts_v = _split(name, state["exp_avg_sq"]) if "exp_avg_sq" in state else [None] * len(parts_now)
        for (part, now), (_, old), m, v in zip(parts_now, parts_old, parts_m, parts_v):
            weight = torch.linalg.vector_norm(now, dtype=torch.float64).item()
            delta = torch.linalg.vector_norm(now.double() - old.double()).item()
            row = {"weight_norm": weight, "relative_update": delta / weight if weight > 0 else None}
            if m is not None and v is not None:
                vhat_sqrt = (v[1].double() / correction).sqrt()
                row.update(exp_avg_norm=torch.linalg.vector_norm(m[1], dtype=torch.float64).item(),
                           sqrt_vhat=_quantiles(vhat_sqrt), eps_dominated_share=float((vhat_sqrt < ADAM_EPS)
                                                                                      .double().mean()))
            out[part] = row
    shares, ratios = [], []
    for p in (q for group in optimizer.param_groups for q in group["params"]):
        state = optimizer.state.get(p, {})
        if "exp_avg_sq" in state and state.get("step") is not None and float(state["step"]) > 0:
            correction = 1 - optimizer.param_groups[0]["betas"][1] ** float(state["step"])
            vhat_sqrt = (state["exp_avg_sq"].double() / correction).sqrt().reshape(-1)
            shares.append(((vhat_sqrt < ADAM_EPS).double().sum().item(), vhat_sqrt.numel()))
            ratios.append(_subsample(vhat_sqrt / ADAM_EPS).float())
    total = sum(n for _, n in shares)
    out["_global"] = {"eps_dominated_share": (sum(s for s, _ in shares) / total) if total else None,
                      "sqrt_vhat_over_eps": _quantiles(torch.cat(ratios)) if ratios else None}
    return out


def _row_stats(logits, valid_key):
    """Stats over valid rows (at least one valid key) of masked logits [N, Lq, Lk] with key validity."""
    stats = {}
    row_valid = valid_key.any(-1)
    pair = valid_key & row_valid.unsqueeze(-1)
    values = logits[pair]
    stats["valid_rows"] = int(row_valid.sum().item())
    if values.numel() == 0:
        return stats
    stats["abs_logit"] = _quantiles(values.abs())
    masked = logits.masked_fill(~valid_key, -math.inf)
    rows = masked[row_valid]
    count = valid_key[row_valid].sum(-1)
    top2 = rows.topk(2, dim=-1).values if rows.shape[-1] >= 2 else None
    if top2 is not None:
        gaps = (top2[:, 0] - top2[:, 1])[count >= 2]
        if gaps.numel():
            stats["top2_gap"] = _quantiles(gaps, (0.5,))
    probs = torch.softmax(rows, dim=-1)
    entropy = -(probs * torch.log(probs.clamp_min(1e-30))).sum(-1)
    stats["entropy_min"] = float(entropy.min())
    stats["entropy_p1"] = float(torch.quantile(_subsample(entropy.float()), 0.01))
    stats["entropy_median"] = float(entropy.median())
    return stats


def attention_stats(model, packed):
    """Eval-mode, no-grad pass over `packed`; pre-hooks read each attention layer's own input and mask."""
    blocks = list(model.backbone.encoder.blocks)
    road_layer = model.backbone.roadgraph.model.layers[0]
    results, handles = {}, []

    def main_hook(index):
        def hook(layer, args, kwargs):
            x = args[0]
            mask = kwargs.get("src_mask")
            normalize = type(layer).__name__ == "QKRMSEncoderLayer"
            h = layer.norm1(x)
            q, k, _, logits = attention_parts(layer, h, mask, normalize=normalize)
            raw_q, raw_k, _, _ = attention_parts(layer, h, None, normalize=False)
            heads = layer.self_attn.num_heads
            valid_key = (mask.reshape(len(x), heads, x.shape[1], x.shape[1]) == 0) if mask is not None \
                else torch.ones_like(logits, dtype=torch.bool)
            row = _row_stats(logits.reshape(-1, logits.shape[-2], logits.shape[-1]),
                             valid_key.reshape(-1, logits.shape[-2], logits.shape[-1]))
            probs = torch.softmax(logits, dim=-1)
            row["masked_mass_max"] = float((probs * (~valid_key)).sum(-1).max()) if mask is not None else 0.0
            row["q_rms_median"] = float(raw_q.pow(2).mean(-1).sqrt().median())
            row["k_rms_median"] = float(raw_k.pow(2).mean(-1).sqrt().median())
            row["normalized"] = normalize
            results["encoder.%d.%s" % (index, "temporal" if index % 2 == 0 else "spacial")] = row
        return hook

    def road_hook(layer, args, kwargs):
        x = args[0]
        padding = kwargs.get("src_key_padding_mask")
        require(not layer.norm_first and padding is not None, "unexpected roadgraph layer call")
        _, _, _, logits = attention_parts(layer, x, None, normalize=False)
        valid = (padding == 0) if padding.dtype.is_floating_point else ~padding
        valid_key = valid[:, None, None, :].expand_as(logits)
        row = _row_stats(logits.reshape(-1, logits.shape[-2], logits.shape[-1]),
                         valid_key.reshape(-1, logits.shape[-2], logits.shape[-1]))
        additive = torch.zeros_like(logits).masked_fill(~valid_key, -math.inf)
        probs = torch.softmax(logits + additive, dim=-1).nan_to_num(0.0)
        row["masked_mass_max"] = float((probs * (~valid_key)).sum(-1).max())
        results["roadgraph.0"] = row

    training = model.training
    fastpath = torch.backends.mha.get_fastpath_enabled()
    devices = [packed[0].device.index or 0] if packed[0].device.type == "cuda" else []
    with torch.random.fork_rng(devices=devices):
        try:
            torch.backends.mha.set_fastpath_enabled(False)
            for index, block in enumerate(blocks):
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


def snapshot(model, optimizer, scheduler, sampler, step, kind, rng=None):
    """Full training state for replay. Never a training product."""
    cuda = torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []
    return {"kind": kind, "completed_updates": step, "model": model.state_dict(),
            "optimizer": optimizer.state_dict(), "scheduler": scheduler.state_dict(),
            "sampler": sampler.state(), "rng": rng or {"cpu": torch.random.get_rng_state(), "cuda": cuda,
                                                       "numpy": np.random.get_state(), "python": random.getstate()},
            "backend": {"torch": torch.__version__, "tf32_matmul": torch.backends.cuda.matmul.allow_tf32,
                        "tf32_cudnn": torch.backends.cudnn.allow_tf32,
                        "deterministic": torch.are_deterministic_algorithms_enabled(),
                        "mha_fastpath": torch.backends.mha.get_fastpath_enabled()}}


def restore_snapshot(payload, model, optimizer, scheduler):
    """Restore a rolling snapshot; returns the sampler. Replay only (never used by a production run)."""
    model.load_state_dict(payload["model"])
    optimizer.load_state_dict(payload["optimizer"])
    scheduler.load_state_dict(payload["scheduler"])
    rng = payload["rng"]
    torch.random.set_rng_state(rng["cpu"])
    if rng["cuda"]:
        torch.cuda.set_rng_state_all(rng["cuda"])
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


def train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check, *,
             record_rescaled=None, on_validation=None, on_failure=None, recorder=None,
             diag_every=100, anomaly_norm=100.0, anomaly_gap=10, snapshot_every=960):
    seed, head, learning_rate, updates = (spec[key] for key in ("seed", "head", "learning_rate", "updates"))
    require(type(updates) is int and updates >= 20 and updates % 20 == 0,
            "U/20 must be an exact positive integer update interval")
    require(learning_rate in ([3e-4] if head == "joint_original" else [1e-4, 3e-4, 1e-3]),
            "learning rate outside registered head grid")
    _, attention, variant = resolve_variant(spec)
    require(type(diag_every) is int and diag_every > 0 and type(snapshot_every) is int and snapshot_every > 0,
            "diagnostic cadences must be positive integers")
    job_started = time.monotonic()
    validations, losses, rescaled_steps = [], [], []
    counts = {"ordinary_clipped": 0, "diagnostics": 0}
    progress = {"phase": "setup", "completed_updates": 0, "detail": {}}
    state = {"accounting": None, "training_started": None, "step0_V0_ADE": None, "objects": None}
    try:
        check()
        model, optimizer, scheduler = build(ns, config, spec, codec, device)
        progress["phase"] = "flops_measurement"
        indices = [i % len(d0) for i in range(32)]
        state["accounting"] = measure_flops(model, pack_inputs([d0[i] for i in indices], device),
                                            d0_targets[indices].to(device), check)
        progress["phase"] = "step0_evaluation"
        state["step0_V0_ADE"] = evaluate(model, v0, v0_targets, device, check)  # eval mode: no RNG draw
        if recorder is not None:
            recorder.diagnostic({"kind": "step0_V0", "update": 0, "V0_ADE": state["step0_V0_ADE"],
                                 "variant": variant, "attention": attention})
        sampler = ResumableBatches(len(d0), 32)
        state["objects"] = (model, optimizer, scheduler, sampler)
        best_box = {"best": float("inf"), "best_step": None, "best_state": None}
        progress["phase"] = "training"
        state["training_started"] = time.monotonic()
        _loop(model, optimizer, scheduler, sampler, d0, d0_targets, v0, v0_targets, updates, device, check,
              losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, best_box,
              recorder, diag_every, anomaly_norm, anomaly_gap, snapshot_every)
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
        if recorder is not None:
            try:
                recorder.diagnostic({"kind": "failure", **{k: v for k, v in report.items()
                                                           if k not in ("losses", "validations", "rescaled_steps")}})
                if state["objects"] is not None and "pre_step_rng" in detail:
                    model, optimizer, scheduler, sampler = state["objects"]
                    payload = snapshot(model, optimizer, scheduler, sampler, progress["completed_updates"],
                                       "failure", rng=detail.pop("pre_step_rng"))
                    # Model/optimizer/scheduler are as before the failing update unless it already stepped.
                    payload["state_position"] = ("after_failing_update" if detail.get("optimizer_stepped")
                                                 else "before_failing_update")
                    payload["failing_batch"] = detail.get("batch")
                    recorder.snapshot("failure", payload)
                recorder.flush()
            except Exception as record_error:  # never mask the original training failure
                print("diagnostic failure record could not be written: %s" % str(record_error)[:500],
                      file=sys.stderr)
        report["failure_detail"].pop("pre_step_rng", None)
        if on_failure is not None:
            try:
                on_failure(report)
            except Exception as record_error:
                print("failure record could not be written: %s" % str(record_error)[:500], file=sys.stderr)
        raise


def _loop(model, optimizer, scheduler, sampler, d0, d0_targets, v0, v0_targets, updates, device, check,
          losses, validations, rescaled_steps, counts, progress, record_rescaled, on_validation, box,
          recorder, diag_every, anomaly_norm, anomaly_gap, snapshot_every):
    last_anomaly = -anomaly_gap
    cuda_devices = [device.index or 0] if device.type == "cuda" else []
    for step in range(1, updates + 1):
        check()
        model.train()
        detail = progress["detail"]
        detail.clear()
        if recorder is not None:
            # Taken before this update draws its batch or any dropout mask; only the failure snapshot uses it.
            detail["pre_step_rng"] = {"cpu": torch.random.get_rng_state(),
                                      "cuda": [torch.cuda.get_rng_state(i) for i in cuda_devices],
                                      "numpy": np.random.get_state(), "python": random.getstate(),
                                      "sampler_pending_before_draw": list(sampler.pending)}
        batch = next(sampler)
        detail.update(update=step, batch=list(batch))
        packed = pack_inputs([d0[i] for i in batch], device)
        truth = d0_targets[batch].to(device)
        optimizer.zero_grad(set_to_none=True)
        rate_used = optimizer.param_groups[0]["lr"]
        beta1_used = optimizer.param_groups[0]["betas"][0]
        loss = model.loss(packed, truth)
        loss_value = loss.item()
        detail["loss"] = loss_value if math.isfinite(loss_value) else repr(loss_value)
        require(math.isfinite(loss_value), "nonfinite S6 loss")
        loss.backward()
        scheduled = recorder is not None and step % diag_every == 0
        grad_stats = gradient_stats(model, optimizer) if scheduled else None
        row, event = clip_s6_gradients(model, optimizer, step, counts, detail)
        anomaly = recorder is not None and not scheduled and step - last_anomaly >= anomaly_gap and (
            row["rescaled"] or row["grad_norm_fp32"] > anomaly_norm)
        if event is not None:
            rescaled_steps.append(event)
            if record_rescaled is not None:
                record_rescaled(event)
        diagnose = scheduled or anomaly
        before = {name: p.detach().clone() for name, p in tracked(model)} if diagnose else None
        optimizer.step()
        scheduler.step()
        detail["optimizer_stepped"] = True
        check_after_update(model, optimizer, step)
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
                                 "grad_norm_fp32": row["grad_norm_fp32"],
                                 "gradients": grad_stats, "parameters": parameter_update_stats(before, model, optimizer),
                                 "attention": attention_stats(model, packed)})
        if step % (updates // 20) == 0:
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
            recorder.snapshot("rolling", snapshot(model, optimizer, scheduler, sampler, step, "rolling"))
    progress["detail"].clear()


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
