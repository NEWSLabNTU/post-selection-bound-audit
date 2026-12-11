"""Contract-bound model and losses for S6.

This module is intentionally independent of Lightning and the nuPlan builder.  It
adapts the existing Wayformer encoder/latent decoder through dependency
injection, so the dirty source tree does not need to be edited for engineering
validation.  Dataset construction and role manifests remain an execution-layer
responsibility.
"""

from __future__ import annotations

import dataclasses
import json
import os
import random
from pathlib import Path
from typing import Any, Callable, Mapping, Optional, Sequence

import numpy as np
import torch
from torch import Tensor, nn
from torch.nn import functional as F


Q_LEVELS = ("full", "ego_map", "ego_only")
HEADS = ("joint_original", "output_only_frozen_D", "raw_waypoint")
TRAIN_ROLE = "D0"
SELECTION_ROLE = "V0"
# Preregistration items that S6 hyperparameters and assets depend on.  While any
# is unresolved, dataclass defaults would act as unregistered protocol choices.
S6_PREREGISTRATION_ITEMS = (
    "D0_V0_A_B_parent_log_manifests",
    "codec_training_and_selection_provenance",
    "normalization_provenance",
    "codec_ids_and_replication_design",
    "seed_list",
    "search_grid_each_head_and_equal_budget",
    "training_updates_optimizer_scheduler_precision",
    "effective_agent_budget_and_masks",
    "smoothl1_beta_and_reduction",
    "joint_lambda_and_use_z_norm_grid",
    "formal_compute_job_time_storage_retry_limits",
)


class TrainingContractError(ValueError):
    """Raised when a run would violate the frozen S6 contract."""


@dataclasses.dataclass(frozen=True)
class TrainingSpec:
    contract_id: str
    mode: str
    q: str
    head: str
    seed: int
    codec_id: str
    trial: str
    output_dir: str
    train_role: str = TRAIN_ROLE
    selection_role: str = SELECTION_ROLE
    smoothl1_beta: float = 1.0
    smoothl1_reduction: str = "mean"
    joint_lambda: float = 2.0
    use_z_norm: bool = False
    learning_rate: float = 3e-4
    max_updates: int = 1
    wall_limit_seconds: float = 300.0
    resume: bool = False
    execution_policy_path: Optional[str] = None
    preregistration_path: Optional[str] = None
    role_manifest_sha256: Optional[str] = None
    codec_provenance_id: Optional[str] = None

    def formal_blockers(self) -> list[str]:
        """Reasons a formal run may not start; empty only when every gate is recorded.

        Governing preregistration items must carry status ``FROZEN``; a
        registered rule whose values are still pending does not qualify.
        Comparing this spec's values with the frozen values is not implemented
        yet; that check remains an open task.
        """
        blockers = []

        def load(path: Optional[str], name: str) -> Optional[Mapping[str, Any]]:
            if not path:
                blockers.append(f"{name} path is required for formal mode")
                return None
            try:
                payload = json.loads(Path(path).read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                blockers.append(f"{name} unreadable: {type(exc).__name__}")
                return None
            if not isinstance(payload, Mapping):
                blockers.append(f"{name} must be a JSON object")
                return None
            return payload

        policy = load(self.execution_policy_path, "execution policy")
        preregistration = load(self.preregistration_path, "preregistration")
        if preregistration is not None:
            if preregistration.get("contract_id") != self.contract_id:
                blockers.append("preregistration belongs to another contract")
            unresolved = preregistration.get("unresolved")
            unresolved = unresolved if isinstance(unresolved, Mapping) else {}
            missing = [
                item for item in S6_PREREGISTRATION_ITEMS
                if not (isinstance(unresolved.get(item), Mapping) and unresolved[item].get("status") == "FROZEN")
            ]
            if missing:
                blockers.append(f"preregistration items unresolved (not FROZEN): {missing}")
        if policy is not None:
            if policy.get("schema") != "skillformer_local_execution_policy_v1":
                blockers.append("unexpected execution policy schema")
            p0 = policy.get("P0")
            if not isinstance(p0, Mapping) or p0.get("formal_training_authorized") is not True:
                blockers.append("execution policy does not authorize formal training")
            if not isinstance(policy.get("formal_experiment_budget"), Mapping) or not policy["formal_experiment_budget"]:
                blockers.append("formal experiment budget is not registered")
        digest = self.role_manifest_sha256
        if not (isinstance(digest, str) and len(digest) == 64 and all(char in "0123456789abcdef" for char in digest)):
            blockers.append("role_manifest_sha256 must be a lowercase SHA-256 of the frozen D0/V0 manifest")
        if self.head != "raw_waypoint":
            if not self.codec_provenance_id:
                blockers.append("latent heads require a codec_provenance_id")
            if self.codec_id.startswith("existing-unprovenanced"):
                blockers.append("unprovenanced codecs are engineering-only")
        return blockers

    def validate(self) -> None:
        if self.contract_id != "SF-OBS-BOUNDARY-20261026-v1":
            raise TrainingContractError("unexpected contract id")
        if self.mode not in {"engineering", "formal"}:
            raise TrainingContractError("mode must be engineering or formal")
        if self.q not in Q_LEVELS:
            raise TrainingContractError(f"unknown q: {self.q}")
        if self.head not in HEADS:
            raise TrainingContractError(f"unknown head: {self.head}")
        if self.train_role != TRAIN_ROLE or self.selection_role != SELECTION_ROLE:
            raise TrainingContractError("S6 permits training on D0 and selection on V0 only")
        if self.smoothl1_reduction != "mean":
            raise TrainingContractError("the two main arms require mean SmoothL1")
        if not np.isfinite(self.smoothl1_beta) or self.smoothl1_beta <= 0:
            raise TrainingContractError("smoothl1_beta must be finite and positive")
        if not np.isfinite(self.joint_lambda) or self.joint_lambda < 0:
            raise TrainingContractError("joint_lambda must be finite and nonnegative")
        if not isinstance(self.seed, int) or isinstance(self.seed, bool) or self.seed < 0:
            raise TrainingContractError("seed must be an explicit nonnegative integer")
        if not self.codec_id or not self.trial:
            raise TrainingContractError("codec_id and trial are required")
        if not np.isfinite(self.learning_rate) or self.learning_rate <= 0:
            raise TrainingContractError("learning_rate must be finite and positive")
        if self.max_updates <= 0 or self.wall_limit_seconds <= 0:
            raise TrainingContractError("positive update and wall limits are required")
        if self.resume:
            raise TrainingContractError("S6 forbids resume after checkpoint selection")
        if self.mode == "formal":
            blockers = self.formal_blockers()
            if blockers:
                raise TrainingContractError("formal S6 is precondition-blocked: " + "; ".join(blockers))

    @classmethod
    def from_json(cls, path: os.PathLike[str] | str) -> "TrainingSpec":
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        allowed = {field.name for field in dataclasses.fields(cls)}
        unknown = sorted(set(payload) - allowed)
        if unknown:
            raise TrainingContractError(f"unknown effective-config fields: {unknown}")
        spec = cls(**payload)
        spec.validate()
        return spec

    def as_dict(self) -> dict[str, Any]:
        self.validate()
        return dataclasses.asdict(self)


def set_reproducible_seed(seed: int) -> None:
    if not isinstance(seed, int) or isinstance(seed, bool) or seed < 0:
        raise TrainingContractError("seed must be an explicit nonnegative integer")
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    if hasattr(torch, "use_deterministic_algorithms"):
        torch.use_deterministic_algorithms(True, warn_only=True)


class NativeVAECodec(nn.Module):
    """Expose an existing frozen VAE through an explicit codec interface."""

    def __init__(self, vae: nn.Module):
        super().__init__()
        self.vae = vae
        self.vae.eval()
        for parameter in self.vae.parameters():
            parameter.requires_grad_(False)

    def train(self, mode: bool = True):
        super().train(mode)
        self.vae.eval()
        return self

    def decode(self, latent: Tensor) -> Tensor:
        return self.vae.decode(latent)

    @torch.no_grad()
    def encode_mean(self, trajectory: Tensor) -> Tensor:
        mean, _ = self.vae.encode(trajectory)
        return mean


class NativeRawWaypointHead(nn.Module):
    """Direct trajectory head mirroring Wayformer's single-query decoder."""

    def __init__(
        self,
        *,
        hidden_size: int,
        num_heads: int,
        dim_feedforward: int,
        dropout: float,
        num_layers: int,
        horizon: int,
    ) -> None:
        super().__init__()
        if horizon <= 0:
            raise TrainingContractError("horizon must be positive")
        self.horizon = horizon
        self.trajectory_query = nn.Parameter(torch.empty(1, hidden_size))
        layer = nn.TransformerDecoderLayer(
            d_model=hidden_size,
            nhead=num_heads,
            dim_feedforward=dim_feedforward,
            dropout=dropout,
            batch_first=True,
            norm_first=True,
        )
        self.model = nn.TransformerDecoder(layer, num_layers=num_layers)
        self.regressor = nn.Linear(hidden_size, horizon * 2)
        nn.init.normal_(self.trajectory_query, mean=0.0, std=0.01)

    def forward(self, memory: Tensor, memory_mask: Optional[Tensor] = None) -> Tensor:
        batch = memory.shape[0]
        target = self.trajectory_query.unsqueeze(0).expand(batch, -1, -1)
        if memory_mask is not None:
            memory_mask = memory_mask.bool()
        embedding = self.model(
            target,
            memory,
            memory_key_padding_mask=memory_mask,
        ).squeeze(1)
        return self.regressor(embedding).reshape(batch, self.horizon, 2)


def _stack_labels(mappings: Sequence[Mapping[str, Any]], device: torch.device) -> Tensor:
    if not mappings:
        raise TrainingContractError("empty batch")
    labels = []
    for index, mapping in enumerate(mappings):
        if "labels" not in mapping:
            raise TrainingContractError(f"record {index} has no ground-truth labels")
        value = np.asarray(mapping["labels"])
        if value.ndim != 2 or value.shape[1] < 2 or not np.isfinite(value[:, :2]).all():
            raise TrainingContractError(f"record {index} labels are invalid")
        labels.append(value[:, :2])
    try:
        stacked = np.stack(labels).astype(np.float32, copy=False)
    except ValueError as exc:
        raise TrainingContractError("label horizons disagree") from exc
    return torch.as_tensor(stacked, device=device, dtype=torch.float32)


class InterfaceDiagnosticModel(nn.Module):
    """One q/head arm with a shared scene encoder and frozen codec."""

    def __init__(
        self,
        *,
        spec: TrainingSpec,
        scene_encoder: nn.Module,
        observation_encoder: Callable[..., tuple[Tensor, Tensor]],
        latent_head: Optional[nn.Module],
        raw_head: Optional[nn.Module],
        codec: Optional[NativeVAECodec],
        z_mean: Optional[Tensor] = None,
        z_std: Optional[Tensor] = None,
    ) -> None:
        super().__init__()
        spec.validate()
        self.spec = spec
        if spec.head == "raw_waypoint":
            if raw_head is None or latent_head is not None or codec is not None:
                raise TrainingContractError("raw_waypoint must register only the raw head and no codec")
        elif latent_head is None or raw_head is not None:
            raise TrainingContractError(f"{spec.head} must register only the latent head")
        self.scene_encoder = scene_encoder
        self.observation_encoder = observation_encoder
        self.latent_head = latent_head
        self.raw_head = raw_head
        if spec.head != "raw_waypoint" and codec is None:
            raise TrainingContractError(f"{spec.head} requires a frozen codec")
        self.codec = codec
        if self.codec is not None:
            for parameter in self.codec.parameters():
                parameter.requires_grad_(False)
        if spec.use_z_norm:
            if z_mean is None or z_std is None or z_mean.shape != z_std.shape:
                raise TrainingContractError("use_z_norm requires matching mean/std tensors")
            if not torch.isfinite(z_mean).all() or not torch.isfinite(z_std).all() or torch.any(z_std <= 0):
                raise TrainingContractError("z normalization statistics are invalid")
            self.register_buffer("z_mean", z_mean.detach().clone())
            self.register_buffer("z_std", z_std.detach().clone())
        else:
            self.register_buffer("z_mean", torch.empty(0))
            self.register_buffer("z_std", torch.empty(0))

    def train(self, mode: bool = True):
        super().train(mode)
        if self.codec is not None:
            self.codec.eval()
        return self

    def predict(self, mappings: Sequence[Mapping[str, Any]], device: torch.device) -> tuple[Tensor, Optional[Tensor]]:
        agents = [mapping["agents"] for mapping in mappings]
        matrix = [mapping["matrix"] for mapping in mappings]
        agent_masks = [mapping["agent_valid_mask"] for mapping in mappings]
        map_masks = [mapping["map_valid_mask"] for mapping in mappings]
        memory, memory_mask = self.observation_encoder(
            self.scene_encoder,
            agents,
            matrix,
            device,
            q=self.spec.q,
            agent_valid_masks=agent_masks,
            map_valid_masks=map_masks,
        )
        if self.spec.head == "raw_waypoint":
            if self.raw_head is None:
                raise TrainingContractError("raw head is missing")
            return self.raw_head(memory, memory_mask), None
        if self.latent_head is None:
            raise TrainingContractError("latent head is missing")
        latent = self.latent_head(memory, memory_mask)
        if self.codec is None:  # guarded in __init__, retained for type narrowing
            raise TrainingContractError("latent head has no codec")
        return self.codec.decode(latent), latent

    def forward(self, mappings: Sequence[Mapping[str, Any]], device: torch.device) -> dict[str, Tensor]:
        target = _stack_labels(mappings, device)
        prediction, latent = self.predict(mappings, device)
        if prediction.shape != target.shape:
            raise TrainingContractError(
                f"prediction/target shape mismatch: {tuple(prediction.shape)} vs {tuple(target.shape)}"
            )
        latent_target = None
        if self.spec.head == "joint_original":
            if self.codec is None:
                raise TrainingContractError("joint_original has no codec")
            latent_target = self.codec.encode_mean(target)
        return compute_losses(
            head=self.spec.head,
            prediction=prediction,
            target=target,
            latent=latent,
            latent_target=latent_target,
            beta=self.spec.smoothl1_beta,
            reduction=self.spec.smoothl1_reduction,
            joint_lambda=self.spec.joint_lambda,
            use_z_norm=self.spec.use_z_norm,
            z_mean=self.z_mean,
            z_std=self.z_std,
        )


def compute_losses(
    *,
    head: str,
    prediction: Tensor,
    target: Tensor,
    latent: Optional[Tensor],
    latent_target: Optional[Tensor],
    beta: float,
    reduction: str,
    joint_lambda: float,
    use_z_norm: bool,
    z_mean: Optional[Tensor] = None,
    z_std: Optional[Tensor] = None,
) -> dict[str, Tensor]:
    if head not in HEADS:
        raise TrainingContractError(f"unknown head: {head}")
    if reduction != "mean":
        raise TrainingContractError("S6 requires mean SmoothL1")
    trajectory_loss = F.smooth_l1_loss(prediction, target, beta=beta, reduction=reduction)
    if head != "joint_original":
        return {"loss": trajectory_loss, "trajectory_loss": trajectory_loss}
    if latent is None or latent_target is None or latent.shape != latent_target.shape:
        raise TrainingContractError("joint_original requires paired latent predictions and targets")
    if use_z_norm:
        if z_mean is None or z_std is None or z_mean.numel() == 0:
            raise TrainingContractError("z normalization tensors are missing")
        safe_std = z_std.clamp_min(1e-4)
        latent = (latent - z_mean) / safe_std
        latent_target = (latent_target - z_mean) / safe_std
    latent_loss = F.mse_loss(latent, latent_target, reduction="mean")
    total = latent_loss + joint_lambda * trajectory_loss
    return {
        "loss": total,
        "latent_loss": latent_loss,
        "trajectory_loss": trajectory_loss,
    }


@torch.no_grad()
def record_weighted_metrics(prediction: Tensor, target: Tensor) -> dict[str, float | int]:
    if prediction.shape != target.shape or prediction.ndim != 3 or prediction.shape[-1] != 2:
        raise TrainingContractError("metrics require paired [records, horizon, 2] tensors")
    if prediction.shape[0] == 0:
        raise TrainingContractError("metrics require at least one record")
    distances = torch.linalg.vector_norm(prediction - target, dim=-1)
    per_record_ade = distances.mean(dim=1)
    per_record_fde = distances[:, -1]
    per_record_sq = ((prediction - target) ** 2).sum(dim=-1).mean(dim=1)
    return {
        "record_count": int(prediction.shape[0]),
        "ade_sum": float(per_record_ade.sum().cpu()),
        "fde_sum": float(per_record_fde.sum().cpu()),
        "squared_displacement_sum": float(per_record_sq.sum().cpu()),
        "ade": float(per_record_ade.mean().cpu()),
        "fde": float(per_record_fde.mean().cpu()),
        "squared_displacement": float(per_record_sq.mean().cpu()),
    }
