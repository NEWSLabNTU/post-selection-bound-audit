"""One diagnostic-only replay from an authenticated raw snapshot."""
import copy
import json
import math
import time

import torch
from torch import nn
from torch.nn import functional as F

from formal_s6_train_v2 import paired_seed
from raw_replay_scope_v1 import CAP, FILES, SEEDS, TOTAL, require

LOSS_REL, LOSS_ABS, NORM_FACTOR, LR_ABS = 0.10, 1e-6, 2.0, 1e-12


class Truncated(Exception):
    pass


def number(value):
    value = float(value)
    return value if math.isfinite(value) else str(value)


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")


class Evidence:
    def __init__(self, root, cap=CAP):
        self.cap = cap
        self.used = 0
        self.root = root
        root.mkdir(exist_ok=False)
        self.stream = (root / "steps.jsonl").open("xb")

    def append(self, row):
        raw = json_bytes(row)
        if self.used + len(raw) + FILES["replay/diag.json"] > self.cap:
            raise Truncated("output_budget")
        self.stream.write(raw)
        self.stream.flush()
        self.used += len(raw)

    def finish(self, summary):
        raw = json_bytes(summary)
        require(len(raw) <= FILES["replay/diag.json"] and self.used + len(raw) <= self.cap,
                "diagnostic output budget differs")
        with (self.root / "diag.json").open("xb") as stream:
            stream.write(raw)


def schedule(optimizer, lr, total=TOTAL):
    return torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=lr, total_steps=total)


def make_optimizer(model, lr):
    return torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                             lr=lr, weight_decay=1e-4, eps=1e-4)


def schedule_rates(lr, total=TOTAL):
    dummy = nn.Linear(1, 1, device="cpu")
    optimizer = make_optimizer(dummy, lr)
    scheduler = schedule(optimizer, lr, total)
    rates = []
    for _ in range(total):
        rates.append(optimizer.param_groups[0]["lr"])
        optimizer.step()
        scheduler.step()
    return rates


def restore(model, snapshot, lr, total=TOTAL):
    model.load_state_dict(snapshot["model"], strict=True)
    optimizer = make_optimizer(model, lr)
    scheduler = schedule(optimizer, lr, total)
    # No gradients exist in these steps, so AdamW does not touch weights.
    for _ in range(snapshot["step"]):
        optimizer.step()
        scheduler.step()
    saved = snapshot["optimizer"]["param_groups"]
    for current, prior in zip(optimizer.param_groups, saved):
        require(abs(current["lr"] - prior["lr"]) < LR_ABS and current["betas"] == prior["betas"],
                "snapshot optimizer and reconstructed OneCycleLR disagree")
    optimizer.load_state_dict(copy.deepcopy(snapshot["optimizer"]))
    require(scheduler.last_epoch == snapshot["step"], "snapshot scheduler position differs")
    return optimizer, scheduler


def stable_norm(tensors):
    norms = [torch.linalg.vector_norm(t.detach(), dtype=torch.float64) for t in tensors if t is not None]
    return number(torch.linalg.vector_norm(torch.stack(norms))) if norms else 0.0


def sample_gradients(prediction, target, parameters, check):
    for index in range(len(target)):
        check()
        loss = F.smooth_l1_loss(prediction[index], target[index], beta=1.0, reduction="mean")
        yield torch.autograd.grad(loss, parameters, retain_graph=index + 1 < len(target), allow_unused=True)


def install_hooks(model, layer_stats, prediction):
    def layer_hook(name):
        def capture(module, inputs):
            with torch.no_grad():
                values = inputs[0].detach()
                dimensions = tuple(range(-len(module.normalized_shape), 0))
                variances = values.float().var(dim=dimensions, unbiased=False)
                low = number(variances.amin())
                count = int((variances < 1e-6).sum().item())
                old = layer_stats.get(name)
                if old:
                    low = number(min(float(old["variance_min"]), float(low)))
                    count += old["tokens_below_1e-6"]
                layer_stats[name] = {"variance_min": low, "tokens_below_1e-6": count}
        return capture

    handles = [module.register_forward_pre_hook(layer_hook(name))
               for name, module in model.named_modules() if isinstance(module, nn.LayerNorm)]
    handles.append(model.regressor.register_forward_hook(lambda _, inputs, output: prediction.append(output)))
    return handles


def step(model, packed, target, record_ids, check, *, observe=True, samples=True):
    layers, prediction = {}, []
    handles = install_hooks(model, layers, prediction) if observe else []
    try:
        loss = model.loss(packed, target)
    finally:
        for handle in handles:
            handle.remove()
    row = {"loss": number(loss.detach()), "gradient_norm_before_clip": None}
    if not math.isfinite(float(row["loss"])):
        return row, False
    loss.backward(retain_graph=observe and samples)
    named = [(name, p) for name, p in model.named_parameters() if p.requires_grad]
    norm = number(torch.nn.utils.get_total_norm([p.grad for _, p in named if p.grad is not None],
                                               norm_type=2.0, error_if_nonfinite=False))
    row["gradient_norm_before_clip"] = norm
    if observe:
        top = [{"parameter": name, "norm_fp64_reduction": stable_norm([p.grad])}
               for name, p in named if p.grad is not None]
        top.sort(key=lambda item: rank_norm(item["norm_fp64_reduction"]), reverse=True)
        row.update(top_parameters=top[:10], layernorm=layers)
    if observe and samples and float(norm) > 100:
        require(len(prediction) == 1 and prediction[0].numel() == target.numel(),
                "raw waypoint capture differs")
        gradients = sample_gradients(prediction[0].reshape_as(target), target, [p for _, p in named], check)
        row["sample_norms"] = [{"record_id": key, "norm_fp64_reduction": stable_norm(values)}
                               for key, values in zip(record_ids, gradients)]
    return row, math.isfinite(float(norm))


def rank_norm(norm):
    if norm is None or math.isnan(float(norm)):
        return -math.inf
    return float(norm)


def compare_reproduction(mode_a, reference):
    checks = []
    for number_ in (14500, 14600):
        original = reference[number_]
        replayed = mode_a.get(number_)
        loss_ok = norm_ok = False
        if replayed is not None:
            loss, orig_loss = float(replayed["loss"]), float(original["loss"])
            loss_ok = math.isfinite(loss) and abs(loss - orig_loss) <= max(LOSS_ABS, LOSS_REL * abs(orig_loss))
            observed = replayed["gradient_norm_before_clip"]
            if observed is not None:
                norm, orig_norm = float(observed), float(original["gradient_norm_before_clip"])
                norm_ok = (math.isfinite(norm) and orig_norm / NORM_FACTOR <= norm <= orig_norm * NORM_FACTOR)
        checks.append({"step": number_, "original": original, "replayed": replayed,
                       "loss_match": loss_ok, "norm_match": norm_ok})
    matched = sum(row["loss_match"] and row["norm_match"] for row in checks)
    return ("REPRODUCED" if matched == 2 else "PARTIAL" if matched == 1 else "NOT_REPRODUCED"), checks


def run(model_factory, packed_batch, snapshot, batches, reference, root, device, lr, deadline):
    with torch.random.fork_rng(devices=[]):
        rates = schedule_rates(lr)
    for key, original in reference.items():
        require(abs(rates[key - 1] - original["learning_rate"]) < LR_ABS,
                "reconstructed LR differs from original at step " + str(key))
    evidence = Evidence(root)
    mode_a, modes, attention = {}, {}, {}
    truncation = None
    current = {"mode": "a", "step": snapshot["step"] + 1}

    def check():
        if time.monotonic() >= deadline - 8:
            raise Truncated("time_budget")

    def trajectory(mode, seed, train, observe):
        check()
        model = model_factory(torch.float32)
        optimizer, scheduler = restore(model, snapshot, lr)
        paired_seed(seed, device)
        model.train(train)
        if mode == "a":
            attention.update({name: {"logit_abs_max": None, "softmax_entropy_min": None,
                                     "reason": "torch attention does not expose logits or softmax on this path"}
                              for name, module in model.named_modules() if isinstance(module, nn.MultiheadAttention)})
        for item in batches:
            current.update(mode=mode, seed=seed, step=item["step"])
            check()
            index = item["step"]
            require(scheduler.last_epoch == index - 1 and abs(optimizer.param_groups[0]["lr"] - rates[index - 1]) < LR_ABS,
                    "replay LR or scheduler position differs at step " + str(index))
            optimizer.zero_grad(set_to_none=True)
            packed, target = packed_batch(item, torch.float32)
            row, finite = step(model, packed, target, item["record_ids"], check, observe=observe)
            if mode == "a":
                mode_a[index] = {key: row[key] for key in ("loss", "gradient_norm_before_clip")}
            if mode != "d":
                row["learning_rate"] = optimizer.param_groups[0]["lr"]
            evidence.append(dict(row, mode=mode, seed=seed, step=index))
            if not finite:
                return {"status": "NONFINITE", "last_step": index}
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0, error_if_nonfinite=False)
            optimizer.step()
            scheduler.step()
        return {"status": "COMPLETE", "last_step": batches[-1]["step"]}

    try:
        modes["a"] = trajectory("a", SEEDS[0], True, True)
        current.update(mode="c", step=None)
        keys = sorted((i for i in mode_a if rank_norm(mode_a[i]["gradient_norm_before_clip"]) != -math.inf),
                      key=lambda i: (-rank_norm(mode_a[i]["gradient_norm_before_clip"]), i))[:5]
        by_step = {row["step"]: row for row in batches}
        for index in keys:
            current["step"] = index
            comparison = {}
            for label, dtype in (("fp32", torch.float32), ("fp64", torch.float64)):
                check()
                model = model_factory(dtype)
                model.load_state_dict(snapshot["model"], strict=True)
                model.eval()
                packed, target = packed_batch(by_step[index], dtype)
                row, _ = step(model, packed, target, by_step[index]["record_ids"], check, observe=True, samples=False)
                comparison[label] = row
                del model
            evidence.append({"mode": "c", "step": index, "same_snapshot_eval": comparison})
        modes["c"] = {"status": "COMPLETE", "steps": keys}
        current.update(mode="b", step=batches[0]["step"])
        modes["b"] = trajectory("b", SEEDS[0], False, True)
        modes["d"] = {}
        for seed in SEEDS:
            current.update(mode="d", seed=seed, step=batches[0]["step"])
            modes["d"][str(seed)] = trajectory("d", seed, True, False)
    except Truncated as exc:
        truncation = dict(current, reason=str(exc))
    finally:
        evidence.stream.close()
    reproduction, comparisons = compare_reproduction(mode_a, reference)
    evidence.finish({"schema": "skillformer_raw_replay_diag_v1", "reproduction": reproduction,
                     "comparisons": comparisons, "thresholds": {"loss_relative": LOSS_REL, "loss_absolute": LOSS_ABS,
                     "norm_factor": NORM_FACTOR, "lr_absolute_strict": LR_ABS, "two_match": "REPRODUCED",
                     "one_match": "PARTIAL", "zero_match": "NOT_REPRODUCED"},
                     "modes": modes, "truncation": truncation, "priority": ["a", "c", "b", "d"],
                     "cuda_rng_and_scheduler_missing": True, "dropout_seeds": list(SEEDS),
                     "reference_lr_steps": sorted(reference), "attention": attention,
                     "diagnostic_only": True, "retry": False, "eligible_for_u": False, "unlocks_output_only": False})
