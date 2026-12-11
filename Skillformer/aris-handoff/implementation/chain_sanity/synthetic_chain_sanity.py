"""Bounded CPU sanity of S3 -> S4 -> S5 and frozen predictions -> S7 -> S8.

All trajectories are synthetic: they are decoded from random latents through
the repository's existing, unprovenanced frozen VAE and perturbed with noise.
Head "predictions" are synthetic perturbations, not trained models.  No nuPlan
data, cache, server or role B is touched.  Output is engineering evidence only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

CODEC_ID = "existing-unprovenanced-vae-engineering-only"
LATENT_DIM = 8
HORIZON = 30


def _wsl_path(path: str) -> Path:
    """Map the policy's Windows drive-letter write_root to its WSL /mnt mount."""
    if len(path) > 2 and path[1] == ":":
        return Path("/mnt", path[0].lower(), *path[3:].replace("\\", "/").split("/"))
    return Path(path)


def _atomic_json(path: Path, payload: dict) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(path)


class FrozenCodec(torch.nn.Module):
    def __init__(self, vae_cls, weight_path: Path):
        super().__init__()
        self.vae = vae_cls(latent_dim=LATENT_DIM, traj_len=HORIZON, feature_dim=2)
        self.vae.load_state_dict(torch.load(weight_path, map_location="cpu"))
        self.vae.eval()
        for parameter in self.vae.parameters():
            parameter.requires_grad_(False)

    def forward(self, z):
        return self.vae.decode(z.unsqueeze(0)).squeeze(0)

    @torch.no_grad()
    def decode_np(self, z) -> np.ndarray:
        return self.forward(torch.as_tensor(np.asarray(z), dtype=torch.float32)).numpy().astype(np.float64)

    @torch.no_grad()
    def encode_np(self, trajectory) -> np.ndarray:
        mean, _ = self.vae.encode(torch.as_tensor(np.asarray(trajectory), dtype=torch.float32).unsqueeze(0))
        return mean.squeeze(0).numpy().astype(np.float64)


def run(repo_root: Path, output_root: Path, seed: int, policy_path: Path, preregistration_path: Path, controls: dict) -> dict:
    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    write_root = _wsl_path(policy["local_pilot"]["write_root"])
    if write_root not in output_root.parents:
        raise RuntimeError(f"output root must be under the policy pilot write_root {write_root}")
    if output_root.exists():
        raise RuntimeError("output root already exists")
    output_root.mkdir(parents=True)
    sys.path.insert(0, str(repo_root))
    from Wayformer.utils import _TrajectoryVAE  # pylint: disable=import-outside-toplevel
    from s3_actions.conditional_interface import fit_cell_actions, to_jsonable_actions  # pylint: disable=import-outside-toplevel
    from s4_projection.decoder_projection import build_cell_start_pool, project_trajectory  # pylint: disable=import-outside-toplevel
    from s5_cell_scoring.cell_scoring import ARMS, assemble_cell_actions, evaluate_cell_arms, to_jsonable_scoring  # pylint: disable=import-outside-toplevel
    from s6_training.run_control import expand_paired_grid  # pylint: disable=import-outside-toplevel
    from s7_native_projection.native_projection import (  # pylint: disable=import-outside-toplevel
        freeze_prediction_set, run_native_projection, score_frozen_prediction_set, score_native_pairs,
    )
    from s8_report.report_interface_boundary import build_report, to_jsonable_report  # pylint: disable=import-outside-toplevel

    from s6_training.interface_training import TrainingContractError, TrainingSpec  # pylint: disable=import-outside-toplevel

    try:
        TrainingSpec(
            contract_id="SF-OBS-BOUNDARY-20261026-v1", mode="formal", q="full", head="output_only_frozen_D", seed=seed,
            codec_id="formal-gate-probe", trial="probe", output_dir=str(output_root / "never-created"),
            execution_policy_path=str(policy_path), preregistration_path=str(preregistration_path),
            role_manifest_sha256="0" * 64, codec_provenance_id="probe",
        ).validate()
        formal_blocked = False
    except TrainingContractError as exc:
        formal_blocked = "does not authorize formal training" in str(exc) and "preregistration items unresolved" in str(exc)

    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    weight_path = repo_root / "pth" / "trajectory_vae_8d_best.pth"
    codec = FrozenCodec(_TrajectoryVAE, weight_path)
    before = [parameter.detach().clone() for parameter in codec.parameters()]
    started = time.monotonic()

    def sample(center, count, latent_noise=0.3, xy_noise=0.05):
        latents = center + latent_noise * rng.normal(size=(count, LATENT_DIM))
        return np.stack([codec.decode_np(z) + xy_noise * rng.normal(size=(HORIZON, 2)) for z in latents])

    centers = {f"cell{index}": rng.normal(size=LATENT_DIM) for index in range(4)}
    centers["sparse"] = rng.normal(size=LATENT_DIM)

    # Calibration role A: 6 records per cell, one record in an under-occupied cell.
    a_y, a_cells, a_ids = [], [], []
    for cell_id, center in centers.items():
        count = 1 if cell_id == "sparse" else 6
        for trajectory in sample(center, count):
            a_y.append(trajectory)
            a_cells.append(cell_id)
            a_ids.append(f"A-{len(a_ids)}")
    a_y = np.stack(a_y)
    a_mu = np.stack([codec.encode_np(y) for y in a_y])
    a_recon = np.stack([codec.decode_np(mu) for mu in a_mu])
    s3 = fit_cell_actions(
        role="A", trajectories_y=a_y, reconstructions=a_recon, posterior_means=a_mu, cell_ids=a_cells,
        source_record_ids=a_ids, decode_latents=codec.decode_np, n_min=3,
        geometric_median_tolerance=controls["median_tolerance"], geometric_median_max_iter=controls["median_max_iter"],
    )
    solver = {
        "method": "lbfgs", "learning_rate": 1.0, "max_iter": controls["solver_max_iter"],
        "objective_tolerance": controls["objective_tolerance"], "gradient_tolerance": controls["gradient_tolerance"],
    }
    p_results, v_results = {}, {}
    for cell_id, cell in s3["cells"].items():
        pool = build_cell_start_pool(
            cell["posterior_means"], encode_target_a=codec.encode_np, target_a=cell["a"], gaussian_count=2, gaussian_seed=seed,
            gaussian_mean=0.0, gaussian_std=1.0, dedup_tolerance=1e-8,
        )
        p_results[cell_id] = project_trajectory(
            codec, target=cell["a"], start_pool=pool, objective="squared_frobenius_over_h", role="A", target_kind="a", **solver,
        )
        samples = a_y[[index for index, value in enumerate(a_cells) if value == cell_id]]
        v_results[cell_id] = project_trajectory(
            codec, target=samples, start_pool=pool, objective="mean_A_ade", role="A", target_kind="A_samples_for_v", **solver,
        )
    joined = assemble_cell_actions(s3, p_results=p_results, v_results=v_results)

    # Synthetic scoring role: 10 records per fitted cell, 2 in the sparse cell, 1 in an unknown cell.
    scoring = []
    for cell_id, center in centers.items():
        count = 2 if cell_id == "sparse" else 10
        for trajectory in sample(center, count):
            index = len(scoring)
            scoring.append({"record_id": f"S-{index}", "parent_log_id": f"log-{index % 8}", "cell_id": cell_id, "target": trajectory})
    scoring.append({"record_id": "S-unknown", "parent_log_id": "log-0", "cell_id": "unseen", "target": sample(rng.normal(size=LATENT_DIM), 1)[0]})
    s5 = evaluate_cell_arms(
        mode="engineering", scoring_role="SYNTHETIC", cells=joined["cells"], excluded_cells=joined["excluded_cells"], records=scoring,
        stratification={"g_split_quantile": 0.5, "g_split_scope": "global", "v_quantiles": [], "r_quantiles": [], "pooled_stratum_weighting": "records"},
    )

    # Synthetic head predictions for every q x head arm; frozen before targets are read.
    targets = {row["record_id"]: row["target"] for row in scoring}
    grid = expand_paired_grid(seeds=[seed], codec_ids=[CODEC_ID], trials=["synthetic"])
    noise = {"full": 0.3, "ego_map": 0.6, "ego_only": 0.9}
    head_scores, native_scores, digests, ledger = [], [], {}, []
    global_posterior_mean = a_mu.mean(axis=0)
    for job in grid["physical_jobs"]:
        identity = {
            "run_id": job["run_id"], "q": job["q"], "head": job["head"], "seed": job["seed"], "codec_id": job["codec_id"],
            "trial": job["trial"], "scene_encoder_sha256": "synthetic-predictor-no-scene-encoder",
        }
        records = []
        for row in scoring:
            perturbed = row["target"] + noise[job["q"]] * rng.normal(size=(HORIZON, 2))
            prediction = perturbed if job["head"] == "raw_waypoint" else codec.decode_np(codec.encode_np(perturbed))
            records.append({"record_id": row["record_id"], "parent_log_id": row["parent_log_id"], "prediction": prediction})
        artifact = freeze_prediction_set(mode="engineering", run_identity=identity, records=records)
        digests[job["run_id"]] = artifact["frozen_digest"]
        _atomic_json(output_root / f"frozen_{job['run_id']}.json", artifact)
        frozen = json.loads((output_root / f"frozen_{job['run_id']}.json").read_text(encoding="utf-8"))
        head_scores.append(score_frozen_prediction_set(
            artifact=frozen, targets=targets, expected_digest=digests[job["run_id"]], scoring_role="SYNTHETIC",
        ))
        ledger.append({"run_id": job["run_id"], "status": "ENGINEERING_COMPLETE", "updates": 0, "elapsed_seconds": None, "flops": "SYNTHETIC_PREDICTOR"})
        if job["head"] == "raw_waypoint":
            native = run_native_projection(
                mode="engineering", run_identity=identity, projection_codec_id=CODEC_ID, records=records, decoder=codec,
                encode_raw_prediction=codec.encode_np, global_posterior_mean=global_posterior_mean,
                gaussian_count=2, gaussian_seed=seed, gaussian_mean=0.0, gaussian_std=1.0, dedup_tolerance=1e-8, **solver,
            )
            native_digest = native["frozen_digest"]
            _atomic_json(output_root / f"native_{job['run_id']}.json", native)
            frozen_native = json.loads((output_root / f"native_{job['run_id']}.json").read_text(encoding="utf-8"))
            native_scores.append(score_native_pairs(
                artifact=frozen_native, targets=targets, expected_digest=native_digest, scoring_role="SYNTHETIC",
            ))
            digests["native:" + job["run_id"]] = native_digest
    expected_units = [
        {"q": job["q"], "head": job["head"], "seed": job["seed"], "codec_id": job["codec_id"]} for job in grid["physical_jobs"]
    ]
    report = build_report(
        mode="engineering",
        config={
            "interval_method": "percentile", "level": 0.95, "replicates": 500, "bootstrap_seed": seed,
            "seed_codec_aggregation": "mean_over_units_joint_parent_resample",
            "reduced_q_contrasts": ["ego_map", "ego_only"], "multiplicity": "bonferroni",
        },
        expected_units=expected_units, head_scores=head_scores, cell_scoring=s5, native_scores=native_scores, job_ledger=ledger,
    )

    decoder_unchanged = all(torch.equal(parameter.detach(), old) for parameter, old in zip(codec.parameters(), before))
    scored_rows = [row for row in s5["per_record"] if row["status"] == "scored"]
    checks = {
        "decoder_parameters_unchanged": decoder_unchanged,
        "s4_reports_decoder_unchanged": all(item["decoder_parameters_unchanged"] for item in [*p_results.values(), *v_results.values()]),
        "s5_every_record_accounted": sum(s5["coverage"]["by_status"].values()) == len(scoring),
        "s5_all_arms_same_records": all(set(row["metrics"]) == set(ARMS) for row in scored_rows),
        "s5_low_occupancy_counted": s5["coverage"]["by_status"].get("cell_excluded_low_occupancy", 0) == 2,
        "s5_unknown_cell_counted": s5["coverage"]["by_status"].get("cell_unknown", 0) == 1,
        "s7_targets_read_only_after_freeze": all(score["scored_after_freeze"] for score in [*head_scores, *native_scores]),
        "s7_native_start_count_R_plus_2": all(
            row.get("requested_start_count") in (None, 4) for path in output_root.glob("native_*.json")
            for row in json.loads(path.read_text(encoding="utf-8"))["records"]
        ),
        "s8_expected_units_scored": report["completeness"]["scored_units"] == report["completeness"]["expected_units"] == 9,
        "s8_no_claim_decision": report["claim_decision"] == "not_made_by_S8_deferred_to_S9",
        "s8_evidence_complete_without_empty_units_or_pairs": report["completeness"]["evidence_complete"]
        and not report["completeness"]["empty_pairs"] and not report["completeness"]["empty_units"],
        "s6_formal_gate_blocks_under_current_policy": formal_blocked,
        "strict_json": True,
    }
    _atomic_json(output_root / "s3_actions.json", to_jsonable_actions(s3))
    _atomic_json(output_root / "s5_scoring.json", to_jsonable_scoring(s5))
    _atomic_json(output_root / "s8_report.json", to_jsonable_report(report))
    summary = {
        "schema": "skillformer_s5_s7_s8_synthetic_chain_sanity_v1",
        "status": "ENGINEERING_COMPLETE" if all(checks.values()) else "ENGINEERING_CHECK_FAILED",
        "checks": checks,
        "data": "synthetic_only_decoded_from_random_latents",
        "codec_id": CODEC_ID,
        "codec_weight_sha256": hashlib.sha256(weight_path.read_bytes()).hexdigest(),
        "device": "cpu",
        "formal_evidence": False,
        "B_accessed": False,
        "dataset_or_cache_read": False,
        "seed": seed,
        "controls": {**controls, "solver_method": "lbfgs", "solver_learning_rate": 1.0, "gaussian_count_R": 2},
        "controls_registered_in_preregistration": False,
        "counts": {
            "A_records": len(a_y), "scoring_records": len(scoring), "s5_scored_records": len(scored_rows),
            "s5_status": s5["coverage"]["by_status"],
            "p_status": {cell: joined["cells"][cell]["arm_status"]["p"] for cell in joined["cells"]},
            "v_status": {cell: joined["cells"][cell]["arm_status"]["v"] for cell in joined["cells"]},
            "native_status": {score["run_identity"]["q"]: score["coverage"]["projection_status_counts"] for score in native_scores},
            "s8_status": report["status"],
            "s8_completeness": report["completeness"],
        },
        "frozen_digests": digests,
        "elapsed_seconds": time.monotonic() - started,
        "interpretation": "engineering connectivity only; synthetic numbers are not research results",
        "imported_modules": {
            name: {"file": str(Path(module.__file__).resolve()), "sha256": hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()}
            for name, module in sorted(sys.modules.items())
            if name.split(".")[0] in {"s3_actions", "s4_projection", "s5_cell_scoring", "s6_training", "s7_native_projection", "s8_report"}
            and getattr(module, "__file__", None)
        },
    }
    _atomic_json(output_root / "summary.json", summary)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--execution-policy", type=Path, required=True)
    parser.add_argument("--preregistration", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=float, default=290.0)
    # Engineering solver controls are required arguments so every run records them explicitly.
    parser.add_argument("--solver-max-iter", type=int, required=True)
    parser.add_argument("--objective-tolerance", type=float, required=True)
    parser.add_argument("--gradient-tolerance", type=float, required=True)
    parser.add_argument("--median-tolerance", type=float, required=True)
    parser.add_argument("--median-max-iter", type=int, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo_root.resolve()))
    from s6_training.native_engineering_sanity import load_authorized_timeout, process_deadline  # pylint: disable=import-outside-toplevel
    try:
        timeout_seconds = load_authorized_timeout(args.execution_policy.resolve(), args.timeout_seconds)
        with process_deadline(timeout_seconds):
            summary = run(
                args.repo_root.resolve(), args.output_root.resolve(), args.seed,
                args.execution_policy.resolve(), args.preregistration.resolve(),
                {
                    "solver_max_iter": args.solver_max_iter, "objective_tolerance": args.objective_tolerance,
                    "gradient_tolerance": args.gradient_tolerance, "median_tolerance": args.median_tolerance,
                    "median_max_iter": args.median_max_iter,
                },
            )
    except Exception as exc:  # ensure shell-visible failure
        print(json.dumps({"status": "FAILED", "error_type": type(exc).__name__, "error": str(exc)}))
        return 1
    print(json.dumps({key: summary[key] for key in ("status", "checks", "elapsed_seconds")}, sort_keys=True))
    return 0 if summary["status"] == "ENGINEERING_COMPLETE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
