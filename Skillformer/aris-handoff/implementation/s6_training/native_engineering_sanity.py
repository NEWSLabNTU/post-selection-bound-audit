"""Run one CPU update for every S6 q-by-head combination on synthetic records.

The script imports the real Wayformer encoder, latent head and frozen VAE, but
never opens nuPlan data or a cache.  Its output is engineering evidence only.
"""

from __future__ import annotations

import argparse
import contextlib
import dataclasses
import json
import signal
import sys
import time
from pathlib import Path

import numpy as np
import torch

from .interface_training import (
    HEADS,
    Q_LEVELS,
    InterfaceDiagnosticModel,
    NativeRawWaypointHead,
    NativeVAECodec,
    TrainingSpec,
    record_weighted_metrics,
    set_reproducible_seed,
)
from .run_control import RunController


MAX_AUTHORIZED_TIMEOUT_SECONDS = 300.0


def _atomic_json(path: Path, payload: dict) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def _synthetic_records(seed: int, count: int = 2) -> list[dict]:
    rng = np.random.default_rng(seed)
    records = []
    for _ in range(count):
        agents = rng.normal(0.0, 0.1, size=(2, 20, 9)).astype(np.float32)
        matrix = rng.normal(0.0, 0.1, size=(2, 20, 32)).astype(np.float32)
        labels = rng.normal(0.0, 0.1, size=(30, 3)).astype(np.float32)
        records.append(
            {
                "agents": agents,
                "matrix": matrix,
                "labels": labels,
                "agent_valid_mask": np.ones(agents.shape[:2], dtype=bool),
                "map_valid_mask": np.ones(matrix.shape[:2], dtype=bool),
            }
        )
    return records


def _parameter_inventory(model: torch.nn.Module) -> dict[str, int | str]:
    return {
        "total_parameters": sum(parameter.numel() for parameter in model.parameters()),
        "trainable_parameters": sum(parameter.numel() for parameter in model.parameters() if parameter.requires_grad),
        "flops": "NOT_MEASURED_IN_ENGINEERING_SANITY",
    }


def load_authorized_timeout(policy_path: Path, requested: float) -> float:
    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    authorized = float(policy["local_pilot"]["per_process_timeout_seconds"])
    if authorized > MAX_AUTHORIZED_TIMEOUT_SECONDS:
        raise RuntimeError("execution policy exceeds the hard engineering ceiling")
    if not np.isfinite(requested) or requested <= 0 or requested > authorized:
        raise RuntimeError(f"timeout must be in (0, {authorized}] seconds")
    return requested


@contextlib.contextmanager
def process_deadline(seconds: float):
    if not hasattr(signal, "SIGALRM") or not hasattr(signal, "setitimer"):
        raise RuntimeError("an enforceable POSIX process deadline is required")

    def _timeout(_signum, _frame):
        raise TimeoutError(f"S6 engineering sanity exceeded {seconds} seconds")

    previous_handler = signal.signal(signal.SIGALRM, _timeout)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)


def run(repo_root: Path, output_root: Path, seed: int, timeout_seconds: float) -> dict:
    if output_root.exists():
        raise RuntimeError("output root already exists")
    output_root.mkdir(parents=True)
    sys.path.insert(0, str(repo_root))
    from Wayformer.utils import Decoder, EarlyFusion  # pylint: disable=import-outside-toplevel
    from Wayformer.wayformer_config import config as WayformerConfig  # pylint: disable=import-outside-toplevel
    from analysis.interface_observations import encode_with_observation_level  # pylint: disable=import-outside-toplevel

    raw_config = json.loads((repo_root / "config" / "wayformer.1.json").read_text(encoding="utf-8"))
    config_fields = {field.name for field in dataclasses.fields(WayformerConfig)}
    raw_config = {key: value for key, value in raw_config.items() if key in config_fields}
    raw_config["output_dir"] = str(output_root / "native_config_output")
    raw_config["temp_file_dir"] = str(output_root / "native_config_temp")
    raw_config["exp_name"] = "s6-native-engineering-sanity"
    config = WayformerConfig(**raw_config)
    config.vae_weight_path = str(repo_root / "pth" / "trajectory_vae_8d_best.pth")
    config.use_z_norm = False
    device = torch.device("cpu")
    train_records = _synthetic_records(seed)
    validation_records = _synthetic_records(seed + 10000)
    targets = torch.as_tensor(np.stack([record["labels"][:, :2] for record in validation_records]), dtype=torch.float32)
    results = []
    started = time.monotonic()

    for q_index, q in enumerate(Q_LEVELS):
        for head_index, head in enumerate(HEADS):
            arm_seed = seed
            set_reproducible_seed(arm_seed)
            scene_encoder = EarlyFusion(config)
            if head == "raw_waypoint":
                native_decoder = None
                codec = None
                raw_head = NativeRawWaypointHead(
                    hidden_size=config.HIDDEN_SIZE,
                    num_heads=config.NUM_HEADS,
                    dim_feedforward=config.DIM_FEEDFORWARD,
                    dropout=config.DROPOUT,
                    num_layers=config.num_decoder_blocks,
                    horizon=config.pred_horizon,
                )
            else:
                native_decoder = Decoder(config)
                codec = NativeVAECodec(native_decoder.vae)
                raw_head = None
            arm_dir = output_root / f"{q}__{head}"
            arm_spec = TrainingSpec(
                contract_id="SF-OBS-BOUNDARY-20261026-v1",
                mode="engineering",
                q=q,
                head=head,
                seed=arm_seed,
                codec_id="NO_PHYSICAL_CODEC" if head == "raw_waypoint" else "existing-unprovenanced-vae-engineering-only",
                trial="native-synthetic-one-update",
                output_dir=str(arm_dir),
                smoothl1_beta=1.0,
                smoothl1_reduction="mean",
                joint_lambda=2.0,
                use_z_norm=False,
                learning_rate=3e-4,
                max_updates=1,
                wall_limit_seconds=timeout_seconds,
            )
            model = InterfaceDiagnosticModel(
                spec=arm_spec,
                scene_encoder=scene_encoder,
                observation_encoder=encode_with_observation_level,
                latent_head=native_decoder,
                raw_head=raw_head,
                codec=codec,
            ).to(device)
            optimizer = torch.optim.AdamW(
                [parameter for parameter in model.parameters() if parameter.requires_grad],
                lr=arm_spec.learning_rate,
            )
            controller = RunController(arm_spec)
            controller.start()
            try:
                controller.write_runtime_metadata(
                    {
                        "architecture": {
                            "hidden_size": config.HIDDEN_SIZE,
                            "encoder_blocks": len(config.get_block_config()),
                            "decoder_blocks": config.num_decoder_blocks,
                            "attention_heads": config.NUM_HEADS,
                            "horizon": config.pred_horizon,
                        },
                        "optimizer": {"name": "AdamW", "learning_rate": arm_spec.learning_rate},
                        "process_timeout_seconds": timeout_seconds,
                        "paired_engineering_seed": seed,
                    }
                )
                controller.check_budget()
                model.train()
                optimizer.zero_grad(set_to_none=True)
                losses = model(train_records, device)
                losses["loss"].backward()
                optimizer.step()
                controller.note_update()
                controller.check_wall_budget()
                model.eval()
                with torch.no_grad():
                    prediction, _ = model.predict(validation_records, device)
                controller.check_wall_budget()
                metrics = record_weighted_metrics(prediction, targets)
                metrics["role"] = "V0"
                controller.consider_checkpoint(step=1, v0_metrics=metrics, model=model, optimizer=optimizer)
                controller.check_wall_budget()
                result = controller.finish(
                    extra={
                        "q": q,
                        "head": head,
                        "loss": float(losses["loss"].detach()),
                        "metrics": metrics,
                        "inventory": _parameter_inventory(model),
                        "data": "separate_synthetic_D0_V0_only",
                        "gpu_used": False,
                        "formal_evidence": False,
                    }
                )
            except Exception as exc:
                controller.fail(exc)
                raise
            results.append(result)

    summary = {
        "status": "ENGINEERING_COMPLETE",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "arms_completed": len(results),
        "expected_arms": len(Q_LEVELS) * len(HEADS),
        "all_finite": all(np.isfinite(item["loss"]) and np.isfinite(item["best_v0_ade"]) for item in results),
        "device": "cpu",
        "data": "synthetic_only",
        "formal_evidence": False,
        "elapsed_seconds": time.monotonic() - started,
        "arms": results,
    }
    _atomic_json(output_root / "summary.json", summary)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--execution-policy", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=float, default=300.0)
    args = parser.parse_args()
    try:
        timeout_seconds = load_authorized_timeout(args.execution_policy.resolve(), args.timeout_seconds)
        with process_deadline(timeout_seconds):
            summary = run(args.repo_root.resolve(), args.output_root.resolve(), args.seed, timeout_seconds)
    except Exception as exc:  # ensure shell-visible failure
        print(json.dumps({"status": "FAILED", "error_type": type(exc).__name__, "error": str(exc)}))
        return 1
    print(json.dumps({key: summary[key] for key in ("status", "arms_completed", "all_finite", "device", "elapsed_seconds")}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
