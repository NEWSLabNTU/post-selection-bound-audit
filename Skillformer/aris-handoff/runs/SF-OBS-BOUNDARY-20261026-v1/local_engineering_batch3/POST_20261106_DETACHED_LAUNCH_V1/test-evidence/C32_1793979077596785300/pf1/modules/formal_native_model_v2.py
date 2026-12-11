"""R06 native layers from verified captured source; contract sections 4/9.

Only named definitions are compiled. No legacy config, data constructor, weight
loader or module-level executable statement is imported. Presence masks precede
embedding and survive every attention block; erased q channels have zero tokens.
"""
from __future__ import annotations

import ast
import math
from types import SimpleNamespace
from typing import List, Tuple, Optional

import numpy as np
import torch
from torch import nn, Tensor
from torch.nn import functional as F

from formal_data_boundary_v3 import read_verified, require


def effective_config():
    config = SimpleNamespace(HIDDEN_SIZE=256, DIM_T=20, NUM_PAST_POSES=20,
                             DIM_FEEDFORWARD=512, DROPOUT=0.1, NUM_HEADS=2,
                             GRAPH_HIDDEN_SIZE=32, GRAPH_HEADS=4, GRAPH_DIM_FFN=64,
                             GRAPH_DEPTH=1, dim_D_h=8, dim_D_i=9, USE_HISTORY=False,
                             num_freq_bands=64, num_decoder_blocks=4, pred_horizon=30)
    config.get_block_config = lambda: [
        SimpleNamespace(option=option, dim_T=20, dim_S=81, dim_D=256,
                        n_head=2, dim_feedforward=512, dropout=0.1,
                        latent_query=False, lq_ratio=0.5)
        for option in ("temporal", "spacial") * 3]
    return config


def definitions(data, names, namespace):
    tree = ast.parse(data.decode("utf-8-sig"))
    nodes = [node for node in tree.body
             if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and node.name in names]
    require({node.name for node in nodes} == set(names), "captured native definitions missing")
    code = compile(ast.Module(body=nodes, type_ignores=[]), "<verified-native-definitions>", "exec")
    exec(code, namespace)


def native_types(entries, codec_only=False):
    require(set(entries) == {"utils", "fourier", "state", "codec"}, "four explicit native sources required")
    # All bytes are verified before any definition executes.
    data = {key: read_verified(item["path"], item["sha256"]) for key, item in entries.items()}
    config = effective_config()
    ns = dict(torch=torch, nn=nn, Tensor=Tensor, F=F, np=np, math=math,
              List=List, Tuple=Tuple, Optional=Optional, config=config, BlockConfig=SimpleNamespace,
              __name__="verified_skillformer_native")
    definitions(data["codec"], {"TrajectoryVAE", "extract_physical_features",
                                "compute_jacobian_loss"}, ns)
    if codec_only:
        return ns, config
    from einops import parse_shape, rearrange, repeat
    ns.update(parse_shape=parse_shape, rearrange=rearrange, repeat=repeat)
    definitions(data["fourier"], {"FourierEmbedding"}, ns)
    definitions(data["state"], {"StateAttnEncoder"}, ns)
    definitions(data["utils"], {"Projection", "RoadGraph", "EncoderBlock", "Encoder",
                                "EarlyFusion", "get_src_mask"}, ns)
    return ns, config


def pack_inputs(records, device):
    """Fixed 20-agent/60-lane shapes make the preregistered FLOPs proxy explicit."""
    batch = len(records)
    require(batch > 0, "empty input batch")
    agents = torch.zeros(batch, 20, 20, 9, device=device)
    matrix = torch.zeros(batch, 60, 20, 32, device=device)
    agent_valid = torch.zeros(batch, 20, 20, dtype=torch.bool, device=device)
    map_valid = torch.zeros(batch, 60, 20, dtype=torch.bool, device=device)
    for i, row in enumerate(records):
        a, m = row["agents"], row["matrix"]
        require(1 <= len(a) <= 20 and len(m) <= 60, "input budget differs")
        agents[i, :len(a)] = torch.as_tensor(a, device=device)
        matrix[i, :len(m)] = torch.as_tensor(m, device=device)
        agent_valid[i, :len(a)] = torch.as_tensor(row["agent_valid_mask"], device=device)
        map_valid[i, :len(m)] = torch.as_tensor(row["map_valid_mask"], device=device)
    require(bool(agent_valid[:, 0].all()), "ego history must be fully valid")
    agents = agents.masked_fill(~agent_valid.unsqueeze(-1), 0)
    matrix = matrix.masked_fill(~map_valid.unsqueeze(-1), 0)
    agents[:, 1:, :, 4] = 0
    return agents, matrix, agent_valid, map_valid


class SceneModel(nn.Module):
    """Shared native backbone and single-query decoder, three registered heads."""
    def __init__(self, ns, config, q, head, codec=None):
        super().__init__()
        require(q in {"full", "ego_map", "ego_only"}, "unregistered q")
        require(head in {"raw_waypoint", "output_only_frozen_D", "joint_original"}, "unregistered head")
        require((codec is None) == (head == "raw_waypoint"), "codec/head pairing differs")
        self.q, self.head = q, head
        self.backbone = ns["EarlyFusion"](config)
        self.query = nn.Parameter(torch.empty(1, 256))
        layer = nn.TransformerDecoderLayer(256, 2, 512, 0.1, batch_first=True, norm_first=True)
        self.decoder = nn.TransformerDecoder(layer, num_layers=4)
        self.regressor = nn.Linear(256, 60 if head == "raw_waypoint" else 8)
        nn.init.normal_(self.query, mean=0.0, std=0.01)
        self.codec = codec
        if codec is not None:
            codec.eval()
            for parameter in codec.parameters():
                parameter.requires_grad_(False)

    def train(self, mode=True):
        super().train(mode)
        if self.codec is not None:
            self.codec.eval()
        return self

    def memory(self, packed):
        agents, matrix, agent_valid, map_valid = packed
        batch = len(agents)
        backbone = self.backbone
        history = backbone.state_encoder(agents[:, 0, :, :8])
        history = history[:, None].expand(-1, 20, -1, -1)
        parts = [history]
        masks = [torch.zeros(batch, 20, 1, dtype=torch.bool, device=agents.device)]
        if self.q == "full":
            # Preserve inherited interaction representation (including ego);
            # absent frames cannot enter positional embedding or attention.
            coordinates = agents[..., :3].reshape(batch * 20, 20, 3)
            position = backbone.pos_emb_interact(coordinates).reshape(batch, 20, 20, 256)
            interaction = backbone.projection2(agents) + position
            interaction = interaction.masked_fill(~agent_valid.unsqueeze(-1), 0)
            parts.insert(0, interaction.transpose(1, 2))
            masks.insert(0, ~agent_valid.transpose(1, 2))
        if self.q in {"full", "ego_map"}:
            points = matrix.reshape(batch * 60, 20, 32)
            valid = map_valid.reshape(batch * 60, 20)
            safe_mask = ~valid.clone()
            safe_mask[~valid.any(1), 0] = False  # avoid all-masked softmax, still hidden downstream
            features = backbone.roadgraph.model(points, src_key_padding_mask=safe_mask)
            features = features.masked_fill(~valid.unsqueeze(-1), -torch.inf).amax(1)
            features = torch.where(valid.any(1, keepdim=True), features, torch.zeros_like(features))
            road = backbone.roadgraph.projection(features)
            center = (points[..., -2:] * valid.unsqueeze(-1)).sum(1) / valid.sum(1, keepdim=True).clamp_min(1)
            road = road + backbone.pos_emb_road(center)
            road = road.reshape(batch, 60, 256)
            lane_valid = map_valid.any(-1)
            road = road.masked_fill(~lane_valid.unsqueeze(-1), 0)
            parts.insert(0, road[:, None].expand(-1, 20, -1, -1))
            masks.insert(0, (~lane_valid)[:, None].expand(-1, 20, -1))
        x, padding = torch.cat(parts, dim=2), torch.cat(masks, dim=2)
        for block in backbone.encoder.blocks:
            # Native block temporarily unmasks all-empty temporal rows. A clone
            # prevents that local numerical safeguard from opening later keys.
            x = block(x, padding.clone())
            x = x.masked_fill(padding.unsqueeze(-1), 0)
        memory = backbone.encoder.norm(x.reshape(batch, -1, 256))
        return memory, padding.reshape(batch, -1)

    def predict(self, packed):
        memory, padding = self.memory(packed)
        query = self.query.unsqueeze(0).expand(len(memory), -1, -1)
        latent = self.regressor(self.decoder(query, memory, memory_key_padding_mask=padding).squeeze(1))
        if self.head == "raw_waypoint":
            return latent.reshape(-1, 30, 2), None
        return self.codec.decode(latent), latent

    def loss(self, packed, target):
        prediction, latent = self.predict(packed)
        trajectory = F.smooth_l1_loss(prediction, target, beta=1.0, reduction="mean")
        if self.head != "joint_original":
            return trajectory
        with torch.no_grad():
            posterior, _ = self.codec.encode(target)
        return F.mse_loss(latent, posterior) + 2.0 * trajectory
