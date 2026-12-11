# -*- coding: utf-8 -*-
"""Native scene model v4: v3 plus two scoped changes for the 2026-11-08 raw stabilization diagnostics.

1. `EncoderBlock.forward(mask=None)` interface fix. The captured block assigns `src_mask` only when a mask is
   given, then uses it unconditionally. v4 swaps each main encoder block's class for a subclass whose forward
   supplies an all-false padding mask when none is given (4-D input only), then calls the captured forward
   unchanged. Every existing call passes a mask, so those paths are byte-for-byte the captured code.
2. Optional `attention="qk_rms"` (diagnostic candidate Q only). Each of the six main scene-encoder layers gets
   its class swapped for `QKRMSEncoderLayer`. That layer keeps the same parameters and dropout modules. It
   applies a fixed, non-affine RMS normalization to each head's queries and keys (eps `QK_RMS_EPS`), then the
   standard 1/sqrt(d_head) scaling, then the block's additive mask, softmax, attention dropout, out_proj,
   dropout1, and the unchanged pre-norm feed-forward. There is no learnable temperature. The roadgraph,
   decoder, Fourier embeddings, state encoder and dropout rates are untouched. The layer always runs this
   explicit path, so PyTorch's fused eval fast path can never bypass it.

Both changes swap classes on existing modules. They construct nothing and draw no random numbers. With the
same seed, a v4 model therefore has exactly the v3 parameters, and the v3 initialization rule, the codec
handling and the batch order are unchanged. "standard" is the registered definition; "qk_rms" is a
diagnostic-only departure from the original architecture.

Persistence. Only the `state_dict` save/load path is supported: rebuild the same variant, then load. Pickling
the whole module is not supported, because the swapped classes are created dynamically.

Random streams. Q's attention dropout is applied explicitly and keeps the standard position and probability, but
on GPU it can consume the random stream differently from PyTorch's fused path. Comparisons between Q and B/L
therefore carry this implementation difference.
"""
from __future__ import annotations

import math

import torch
from torch import nn
from torch.nn import functional as F

from formal_data_boundary_v3 import require
from formal_native_model_v3 import SceneModel as SceneModelV3, pack_inputs  # noqa: F401  (re-exported)

ATTENTION_VARIANTS = ("standard", "qk_rms")
QK_RMS_EPS = 1e-6
_FIXED_BLOCK_TYPES = {}


def _fixed_block_type(base):
    """One subclass per captured EncoderBlock type (the type lives in the verified namespace)."""
    if base not in _FIXED_BLOCK_TYPES:
        def forward(self, x, mask=None):
            if mask is None:
                require(x.dim() == 4, "EncoderBlock without a mask needs 4-D [A, T, S, D] input")
                mask = torch.zeros(x.shape[:3], dtype=torch.bool, device=x.device)
            return base.forward(self, x, mask)
        _FIXED_BLOCK_TYPES[base] = type(base.__name__ + "V4", (base,), {"forward": forward, "__module__": __name__})
    return _FIXED_BLOCK_TYPES[base]


def qk_rms(x):
    """Non-affine RMS normalization over the head dimension."""
    return x * torch.rsqrt(x.pow(2).mean(dim=-1, keepdim=True) + QK_RMS_EPS)


def attention_parts(layer, x, src_mask, *, normalize):
    """Per-head queries, keys, values and masked logits of `layer.self_attn` for input `x` [B, L, D].

    `src_mask` is the block's additive float mask [B*H, L, L] (or None). With `normalize`, Q and K are
    RMS-normalized per head before the 1/sqrt(d_head) scaling, which bounds every logit by sqrt(d_head)
    before the mask is added.
    """
    attn = layer.self_attn
    batch, length, width = x.shape
    heads = attn.num_heads
    head_dim = width // heads
    require(attn._qkv_same_embed_dim and attn.batch_first and head_dim * heads == width,
            "attention layout differs from the native encoder")
    qkv = F.linear(x, attn.in_proj_weight, attn.in_proj_bias)
    q, k, v = (part.reshape(batch, length, heads, head_dim).transpose(1, 2) for part in qkv.chunk(3, dim=-1))
    if normalize:
        q, k = qk_rms(q), qk_rms(k)
    logits = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(head_dim)
    if src_mask is not None:
        require(src_mask.dtype.is_floating_point and tuple(src_mask.shape) == (batch * heads, length, length),
                "unexpected encoder attention mask")
        logits = logits + src_mask.reshape(batch, heads, length, length)
    return q, k, v, logits


class QKRMSEncoderLayer(nn.TransformerEncoderLayer):
    """Pre-norm encoder layer whose self-attention uses RMS-normalized queries and keys (no new parameters)."""

    def forward(self, src, src_mask=None, src_key_padding_mask=None, is_causal=False):
        require(self.norm_first and src_key_padding_mask is None and not is_causal,
                "QK-RMS layer supports only the native pre-norm call with an additive src_mask")
        x = src
        x = x + self._qk_sa_block(self.norm1(x), src_mask)
        x = x + self._ff_block(self.norm2(x))
        return x

    def _qk_sa_block(self, x, src_mask):
        _, _, v, logits = attention_parts(self, x, src_mask, normalize=True)
        weights = F.dropout(torch.softmax(logits, dim=-1), p=self.self_attn.dropout, training=self.training)
        batch, length, width = x.shape
        out = torch.matmul(weights, v).transpose(1, 2).reshape(batch, length, width)
        return self.dropout1(self.self_attn.out_proj(out))


class SceneModel(SceneModelV3):
    """v3 parameters and initialization; fixed block interface; optional diagnostic QK-RMS attention."""

    def __init__(self, ns, config, q, head, codec=None, attention="standard"):
        require(attention in ATTENTION_VARIANTS, "unregistered attention variant")
        super().__init__(ns, config, q, head, codec)
        self.attention = attention
        blocks = list(self.backbone.encoder.blocks)
        require(len(blocks) == 6, "native encoder must have six blocks")
        for block in blocks:
            require(type(block.tfm_layer) is nn.TransformerEncoderLayer and block.tfm_layer.norm_first,
                    "unexpected encoder layer type")
            block.__class__ = _fixed_block_type(type(block))
            if attention == "qk_rms":
                block.tfm_layer.__class__ = QKRMSEncoderLayer
