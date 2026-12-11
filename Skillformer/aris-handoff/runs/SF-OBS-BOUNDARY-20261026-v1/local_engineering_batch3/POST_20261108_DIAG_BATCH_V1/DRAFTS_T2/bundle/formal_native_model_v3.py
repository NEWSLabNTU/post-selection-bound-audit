"""Native scene model v3: v2 plus the captured original weight initialization.

The captured original training entry (`audit/source-text/current-wayformer-wayformer.py`,
SHA-256 e08487c16d5aa370b0bdf01b64c1a98f6bdfaa4b2d914d2f6128641bd75100f8,
`WayformerPL.__init__`, lines 102-123) builds the model, applies `init_weights` to every
module, then restores the frozen VAE. v2 omitted that step. v3 applies the same function,
copied verbatim below (a test compares its AST with the captured source), to every child
module except the frozen codec, which is never visited. Directly registered parameters
(the decoder query, the state encoder query/pos_emb) are not modules, so the original
function leaves them at their own initialisers; v3 does the same.
"""
from __future__ import annotations

import hashlib

import numpy as np
import torch
from torch import nn

from formal_data_boundary_v3 import require
from formal_native_model_v2 import SceneModel as SceneModelV2
from formal_native_model_v2 import effective_config, native_types, pack_inputs  # noqa: F401  (re-export)

ORIGINAL_INIT_SOURCE = "aris-handoff/audit/source-text/current-wayformer-wayformer.py"
ORIGINAL_INIT_SOURCE_SHA256 = "e08487c16d5aa370b0bdf01b64c1a98f6bdfaa4b2d914d2f6128641bd75100f8"


def init_weights(m):
    if isinstance(m, nn.Linear):
        torch.nn.init.xavier_normal_(m.weight, gain=np.sqrt(2))
        if m.bias is not None:
            torch.nn.init.constant_(m.bias, 0)
    elif isinstance(m, nn.MultiheadAttention):
        for name, param in m.named_parameters():
            if param.dim() > 1:
                if 'weight' in name:
                    torch.nn.init.xavier_normal_(param, gain=np.sqrt(2))
                elif 'bias' in name:
                    torch.nn.init.constant_(param, 0)
    elif isinstance(m, nn.LayerNorm):
        torch.nn.init.constant_(m.bias, 0)
        torch.nn.init.constant_(m.weight, 1.0)
    elif hasattr(m, 'weight') and m.weight is not None:
        if m.weight.dim() > 1:
            torch.nn.init.xavier_normal_(m.weight, gain=np.sqrt(2))
            if hasattr(m, 'bias') and m.bias is not None:
                torch.nn.init.constant_(m.bias, 0)


def codec_digest(codec):
    """SHA-256 over the frozen codec state, used to prove it is never re-initialized."""
    digest = hashlib.sha256()
    for name, value in sorted(codec.state_dict().items()):
        digest.update(name.encode("utf-8"))
        digest.update(value.detach().cpu().contiguous().numpy().tobytes())
    return digest.hexdigest()


def apply_original_init(model, init_seed):
    """Apply the original rule to the scene modules, never the codec, in a head-independent stream.

    The re-initialisation draws from its own stream seeded by `init_seed`, in a fixed order that
    does not depend on the head: backbone, decoder, the decoder query (re-drawn with its original
    N(0, 0.01) initialiser), then the head-specific regressor last. Under one paired seed the
    backbone, decoder and query are therefore identical across heads, as they were in v2's
    default initialisation for backbone and decoder. The outer RNG stream is restored afterwards.
    """
    codec = model.codec
    before = None if codec is None else codec_digest(codec)
    with torch.random.fork_rng(devices=[]):
        # Seed only the CPU generator: torch.manual_seed would also reseed CUDA, which
        # fork_rng(devices=[]) does not restore. Modules are built and initialized on CPU.
        torch.default_generator.manual_seed(init_seed)
        model.backbone.apply(init_weights)
        model.decoder.apply(init_weights)
        nn.init.normal_(model.query, mean=0.0, std=0.01)
        model.regressor.apply(init_weights)
    require(codec is None or codec_digest(codec) == before, "frozen codec changed during initialization")


class SceneModel(SceneModelV2):
    """v2 architecture and forward path, initialized as the captured original entry did."""
    def __init__(self, ns, config, q, head, codec=None):
        # One draw from the paired seed's stream, taken before any head-specific construction.
        init_seed = int(torch.randint(0, 2 ** 62, (1,)).item())
        super().__init__(ns, config, q, head, codec)
        require({name for name, _ in self.named_children()} <= {"backbone", "decoder", "regressor", "codec"},
                "unexpected scene module outside the initialization order")
        apply_original_init(self, init_seed)
