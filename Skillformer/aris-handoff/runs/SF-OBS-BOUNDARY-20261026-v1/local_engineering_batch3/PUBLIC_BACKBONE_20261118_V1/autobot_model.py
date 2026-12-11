# SPDX-License-Identifier: AGPL-3.0-or-later
# Adapted from UniTraj AutoBot-Ego at 0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1.
# https://github.com/vita-epfl/UniTraj
# See UNITRAJ_LICENSE.txt and LICENSE.AGPL.
"""Single-mode AutoBot-Ego with the three SkillFormer trajectory heads."""
import math

import torch
from torch import nn
from torch.nn import functional as F

from unitraj_layers import MapEncoderPts, PositionalEncoding, init, social_attention, temporal_attention

HEADS = ("raw_waypoint", "output_only_frozen_D", "joint_original")


def auto_linear(inputs, outputs):
    return init(nn.Linear(inputs, outputs), nn.init.xavier_normal_, nn.init.zeros_, math.sqrt(2))


class AutoBotBackbone(nn.Module):
    """UniTraj temporal/social encoder, point-map attention and causal time decoder."""

    width = 128

    def __init__(self):
        super().__init__()
        self.agents_dynamic_encoder = nn.Sequential(auto_linear(2, self.width))
        self.social_attn_layers = nn.ModuleList(self.encoder_layer() for _ in range(2))
        self.temporal_attn_layers = nn.ModuleList(self.encoder_layer() for _ in range(2))
        self.map_encoder = MapEncoderPts(d_k=self.width, map_attr=2, dropout=0.1)
        self.map_attn_layers = nn.MultiheadAttention(self.width, num_heads=16, dropout=0.3)
        self.Q = nn.Parameter(torch.empty(30, 1, 1, self.width))
        nn.init.xavier_uniform_(self.Q)
        self.tx_decoder = nn.ModuleList(
            nn.TransformerDecoderLayer(self.width, 16, dim_feedforward=384, dropout=0.1)
            for _ in range(2)
        )
        self.pos_encoder = PositionalEncoding(self.width, dropout=0.0, max_len=20)

    def encoder_layer(self):
        return nn.TransformerEncoder(
            nn.TransformerEncoderLayer(self.width, 16, dim_feedforward=384, dropout=0.1),
            num_layers=1,
        )

    def forward(self, ego, agents, roads):
        # The converter excludes the ego slot from neighbors. Only valid keys are visible.
        ego_padding = ~ego[..., 2].bool()
        padding = torch.cat((ego_padding.unsqueeze(-1), ~agents[..., 2].bool()), dim=-1).contiguous()
        features = torch.cat((ego[..., :2].unsqueeze(2), agents[..., :2]), dim=2)
        features = features.masked_fill(padding.unsqueeze(-1), 0)
        embedded = self.agents_dynamic_encoder(features).permute(1, 0, 2, 3)
        for temporal, social in zip(self.temporal_attn_layers, self.social_attn_layers):
            embedded = temporal_attention(self.pos_encoder, embedded, padding, temporal)
            embedded = social_attention(embedded, padding, social)
        context = embedded[:, :, 0]

        if roads.size(1):
            roads = roads.masked_fill(~roads[..., 2:].bool(), 0)
            map_features, road_padding = self.map_encoder(roads, context)
            no_map = road_padding.all(dim=1)
            # Make the softmax well-defined for empty scenes, then zero their entire residual.
            road_padding = road_padding.clone()
            road_padding[no_map, 0] = False

        query = self.Q[:, :, 0].expand(-1, len(ego), -1)
        causal = torch.ones((30, 30), dtype=torch.bool, device=ego.device).triu(diagonal=1)
        for layer in self.tx_decoder:
            if roads.size(1):
                mapped = self.map_attn_layers(
                    query, map_features, map_features, key_padding_mask=road_padding, need_weights=False,
                )[0]
                query = query + mapped.masked_fill(no_map[None, :, None], 0)
            query = layer(query, context, tgt_mask=causal, memory_key_padding_mask=ego_padding)
        return query.transpose(0, 1)


class AutoBotTrajectory(nn.Module):
    """All arms use the same backbone definition and train separate weights."""

    def __init__(self, head, codec=None):
        super().__init__()
        if head not in HEADS or (codec is None) != (head == "raw_waypoint"):
            raise ValueError("head/codec pairing differs from the protocol")
        self.head = head
        self.backbone = AutoBotBackbone()
        width = self.backbone.width
        self.regressor = nn.Sequential(
            auto_linear(width, width), nn.ReLU(),
            auto_linear(width, width), nn.ReLU(),
            auto_linear(width, 2 if head == "raw_waypoint" else 8),
        )
        self.codec = codec
        if codec is not None:
            codec.requires_grad_(False).eval()

    def train(self, mode=True):
        super().train(mode)
        if self.codec is not None:
            self.codec.eval()
        return self

    def predict(self, packed):
        features = self.backbone(*packed)
        if self.head == "raw_waypoint":
            return self.regressor(features), None
        latent = self.regressor(features.mean(dim=1))
        return self.codec.decode(latent), latent

    def forward(self, packed, target=None):
        prediction, latent = self.predict(packed)
        if target is None:
            return prediction, latent
        if target.shape != prediction.shape:
            raise ValueError("target shape differs from prediction")
        trajectory = F.smooth_l1_loss(prediction, target, beta=1.0, reduction="mean")
        if self.head == "joint_original":
            with torch.no_grad():
                posterior, _ = self.codec.encode(target)
            trajectory = F.mse_loss(latent, posterior) + 2.0 * trajectory
        return prediction, latent, trajectory

    def loss(self, packed, target):
        return self(packed, target)[2]
