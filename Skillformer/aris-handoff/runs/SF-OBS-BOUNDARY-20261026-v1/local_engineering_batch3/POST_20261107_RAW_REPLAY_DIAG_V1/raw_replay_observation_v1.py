"""Read-only hooks for the raw diagnostic. No random operations."""
import math

import torch
from torch import nn
from torch.nn import functional as F


def plain(value):
    if torch.is_tensor(value):
        assert not value.is_nested, "nested tensor observation is unsupported"


def argument(args, kwargs, index, name, default=None):
    return args[index] if len(args) > index else kwargs.get(name, default)


def align_fp64_mask(module, args, kwargs):
    for value in (*args, *kwargs.values()):
        plain(value)
    query = argument(args, kwargs, 0, "query")
    if query.dtype != torch.float64:
        return None
    mask = argument(args, kwargs, 5, "attn_mask")
    if mask is None or not mask.is_floating_point() or mask.dtype == query.dtype:
        return None
    mask = mask.to(dtype=query.dtype)
    if len(args) > 5:
        args = (*args[:5], mask, *args[6:])
    else:
        kwargs = dict(kwargs, attn_mask=mask)
    return args, kwargs


def mask_handles(model):
    return [module.register_forward_pre_hook(align_fp64_mask, with_kwargs=True)
            for module in model.modules() if isinstance(module, nn.MultiheadAttention)]


def attention_weights(module, args, kwargs):
    """Reconstruct pre-dropout probabilities from the actual module inputs."""
    for value in (*args, *kwargs.values()):
        plain(value)
    query, key = (argument(args, kwargs, index, name) for index, name in ((0, "query"), (1, "key")))
    assert module.bias_k is None and module.bias_v is None and not module.add_zero_attn
    unbatched = query.ndim == 2
    if unbatched:
        query, key = query.unsqueeze(0), key.unsqueeze(0)
    elif not module.batch_first:
        query, key = query.transpose(0, 1), key.transpose(0, 1)
    size, heads = module.embed_dim, module.num_heads
    bias = module.in_proj_bias
    q_weight = module.in_proj_weight[:size] if module._qkv_same_embed_dim else module.q_proj_weight
    k_weight = module.in_proj_weight[size:2 * size] if module._qkv_same_embed_dim else module.k_proj_weight
    q = F.linear(query, q_weight, None if bias is None else bias[:size])
    k = F.linear(key, k_weight, None if bias is None else bias[size:2 * size])
    batch, length, _ = q.shape
    source, width = k.shape[1], size // heads
    q = q.reshape(batch, length, heads, width).transpose(1, 2)
    k = k.reshape(batch, source, heads, width).transpose(1, 2)
    logits = (q / math.sqrt(width)) @ k.transpose(-1, -2)
    blocked = torch.zeros_like(logits, dtype=torch.bool)

    def apply(mask):
        nonlocal logits, blocked
        if mask.dtype == torch.bool:
            blocked = blocked | mask
            logits = logits.masked_fill(mask, -torch.inf)
        else:
            # Native additive padding is -1e5. Standard PyTorch uses -inf.
            blocked = blocked | torch.isneginf(mask) | (mask == -1e5)
            logits = logits + mask.to(logits.dtype)

    mask = argument(args, kwargs, 5, "attn_mask")
    if mask is not None:
        mask = mask.reshape(1, 1, length, source) if mask.ndim == 2 else mask.reshape(batch, heads, length, source)
        apply(mask)
    padding = argument(args, kwargs, 3, "key_padding_mask")
    if padding is not None:
        apply(padding.reshape(batch, 1, 1, source))
    if argument(args, kwargs, 7, "is_causal", False):
        apply(torch.ones(length, source, dtype=torch.bool, device=query.device).triu(1))
    return logits, logits.softmax(-1), blocked


def scalar(value):
    value = float(value)
    return value if math.isfinite(value) else str(value)


def install(model, layers, attention, prediction, check):
    def combine(old, value, combine_value):
        if old is None or value is None:
            return old if value is None else value
        if math.isnan(float(old)) or math.isnan(float(value)):
            return "nan"
        return scalar(combine_value(float(old), float(value)))

    def layer(name):
        def hook(module, args):
            plain(args[0])
            check()
            with torch.no_grad():
                value = args[0].detach()
                dimensions = tuple(range(-len(module.normalized_shape), 0))
                variance = value.var(dim=dimensions, unbiased=False)
                old = layers.get(name, {})
                layers[name] = {
                    "variance_min": combine(old.get("variance_min"), scalar(variance.amin()), min),
                    "tokens_below_1e-6": old.get("tokens_below_1e-6", 0) + int((variance < 1e-6).sum())}
        return hook

    def attn(name):
        def hook(module, args, kwargs):
            check()
            with torch.no_grad():
                logits, weights, blocked = attention_weights(module, args, kwargs)
                unmasked = logits.masked_select(~blocked)
                entropy = -torch.special.xlogy(weights, weights).sum(-1)
                valid = torch.isfinite(entropy)
                old = attention.get(name, {})
                attention[name] = {
                    "logit_abs_max": combine(old.get("logit_abs_max"),
                                             scalar(unmasked.abs().amax()) if unmasked.numel() else None, max),
                    "softmax_entropy_min": combine(old.get("softmax_entropy_min"),
                                                   scalar(entropy[valid].amin()) if valid.any() else None, min),
                    "nonfinite_entropy_rows": old.get("nonfinite_entropy_rows", 0) + int((~valid).sum()),
                    "all_masked_rows": old.get("all_masked_rows", 0) + int(blocked.all(-1).sum())}
        return hook

    def capture(_module, args, output):
        for value in (*args, output):
            plain(value)
        prediction.append(output)

    handles = []
    for name, module in model.named_modules():
        if isinstance(module, nn.LayerNorm):
            handles.append(module.register_forward_pre_hook(layer(name)))
        if isinstance(module, nn.MultiheadAttention):
            handles.append(module.register_forward_pre_hook(attn(name), with_kwargs=True))
    handles.append(model.regressor.register_forward_hook(capture))
    return handles
