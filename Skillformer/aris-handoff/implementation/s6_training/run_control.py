"""Fail-closed run directories, paired grid expansion, and V0 selection."""

from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

import torch

from .interface_training import HEADS, Q_LEVELS, TrainingContractError, TrainingSpec


def _atomic_json(path: Path, payload: Mapping[str, Any]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary, path)


def expand_paired_grid(
    *, seeds: Sequence[int], codec_ids: Sequence[str], trials: Sequence[str]
) -> dict[str, list[dict[str, Any]]]:
    """Expand physical jobs plus declared raw aliases without double counting."""
    if not seeds or not codec_ids or not trials:
        raise TrainingContractError("seed, codec, and trial grids must be nonempty")
    physical: list[dict[str, Any]] = []
    aliases: list[dict[str, Any]] = []
    for q in Q_LEVELS:
        for seed in seeds:
            for trial in trials:
                raw_id = f"{q}__raw_waypoint__seed{seed}__trial{trial}"
                physical.append(
                    {"run_id": raw_id, "q": q, "head": "raw_waypoint", "seed": seed, "codec_id": "NO_PHYSICAL_CODEC", "trial": trial}
                )
                for codec_id in codec_ids:
                    aliases.append(
                        {"q": q, "head": "raw_waypoint", "seed": seed, "codec_id": codec_id, "trial": trial, "reuses_run_id": raw_id}
                    )
                    for head in ("joint_original", "output_only_frozen_D"):
                        physical.append(
                            {"run_id": f"{q}__{head}__{codec_id}__seed{seed}__trial{trial}", "q": q, "head": head, "seed": seed, "codec_id": codec_id, "trial": trial}
                        )
    return {"physical_jobs": physical, "raw_codec_aliases": aliases}


class RunController:
    """Own a unique output directory and select checkpoints by V0 ADE only."""

    def __init__(self, spec: TrainingSpec) -> None:
        spec.validate()
        self.spec = spec
        self.root = Path(spec.output_dir)
        self.started = time.monotonic()
        self.updates = 0
        self.best_ade: float | None = None
        self.best_step: int | None = None

    def start(self) -> None:
        try:
            self.root.mkdir(parents=True, exist_ok=False)
        except FileExistsError as exc:
            raise TrainingContractError("output directory already exists; overwrite/resume is forbidden") from exc
        _atomic_json(self.root / "effective_config.json", self.spec.as_dict())
        _atomic_json(
            self.root / "status.json",
            {"status": "RUNNING", "updates": 0, "selection_role": "V0"},
        )

    def check_budget(self) -> None:
        if self.updates >= self.spec.max_updates:
            raise TrainingContractError("configured update budget exhausted")
        self.check_wall_budget()

    def check_wall_budget(self) -> None:
        if time.monotonic() - self.started >= self.spec.wall_limit_seconds:
            raise TrainingContractError("configured wall-time budget exhausted")

    def note_update(self) -> None:
        self.updates += 1

    def write_runtime_metadata(self, payload: Mapping[str, Any]) -> None:
        if not self.root.exists():
            raise TrainingContractError("run has not started")
        _atomic_json(self.root / "runtime_metadata.json", dict(payload))

    def consider_checkpoint(
        self,
        *,
        step: int,
        v0_metrics: Mapping[str, Any],
        model: torch.nn.Module,
        optimizer: torch.optim.Optimizer,
    ) -> bool:
        if v0_metrics.get("role") != "V0":
            raise TrainingContractError("checkpoint selection must use V0")
        count = v0_metrics.get("record_count")
        ade_sum = v0_metrics.get("ade_sum")
        if not isinstance(count, int) or count <= 0 or not isinstance(ade_sum, (int, float)):
            raise TrainingContractError("V0 metrics require record_count and ade_sum")
        ade = float(ade_sum) / count
        if not torch.isfinite(torch.tensor(ade)):
            raise TrainingContractError("V0 ADE is not finite")
        selected = self.best_ade is None or ade < self.best_ade
        event = {"step": step, "role": "V0", "record_count": count, "ade_sum": float(ade_sum), "ade": ade, "selected": selected}
        with (self.root / "selection_ledger.jsonl").open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, sort_keys=True, allow_nan=False) + "\n")
        if selected:
            checkpoint = self.root / "best_checkpoint.pt.tmp"
            torch.save(
                {"step": step, "v0_ade": ade, "model": model.state_dict(), "optimizer": optimizer.state_dict()},
                checkpoint,
            )
            os.replace(checkpoint, self.root / "best_checkpoint.pt")
            self.best_ade = ade
            self.best_step = step
        return selected

    def finish(self, *, extra: Mapping[str, Any] | None = None) -> dict[str, Any]:
        if self.best_step is None or self.best_ade is None:
            raise TrainingContractError("no V0-selected checkpoint exists")
        payload: dict[str, Any] = {
            "status": "ENGINEERING_COMPLETE" if self.spec.mode == "engineering" else "COMPLETE",
            "updates": self.updates,
            "best_step": self.best_step,
            "best_v0_ade": self.best_ade,
            "elapsed_seconds": time.monotonic() - self.started,
        }
        if extra:
            payload.update(extra)
        _atomic_json(self.root / "final_result.json", payload)
        _atomic_json(self.root / "status.json", payload)
        return payload

    def fail(self, error: BaseException) -> None:
        if self.root.exists():
            _atomic_json(
                self.root / "status.json",
                {"status": "FAILED", "updates": self.updates, "error_type": type(error).__name__, "error": str(error)},
            )
