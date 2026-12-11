"""Multi-start latent projection with complete start and optimization traces."""

from __future__ import annotations

import json
import time
from typing import Any, Callable, Mapping

import numpy as np
import torch


class ProjectionError(ValueError):
    """Fail-closed S4 projection error."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ProjectionError(message)


def _finite_array(value: Any, name: str, ndim: int) -> np.ndarray:
    array = np.asarray(value)
    _require(array.ndim == ndim and array.dtype.kind in "fiu", f"{name} has invalid shape or dtype")
    array = np.asarray(array, dtype=np.float32)
    _require(np.isfinite(array).all(), f"{name} contains NaN or Inf")
    return array


def _deduplicate_starts(starts: list[dict[str, Any]], tolerance: float) -> dict[str, Any]:
    unique: list[dict[str, Any]] = []
    requested_to_unique = []
    for requested_index, item in enumerate(starts):
        latent = item["latent"]
        match = next(
            (index for index, existing in enumerate(unique) if np.linalg.norm(latent - existing["latent"]) <= tolerance),
            None,
        )
        if match is None:
            match = len(unique)
            unique.append({"latent": latent.copy(), "source_labels": [item["label"]]})
        else:
            unique[match]["source_labels"].append(item["label"])
        requested_to_unique.append({"requested_index": requested_index, "label": item["label"], "unique_index": match})
    return {
        "requested_count": len(starts),
        "unique_count": len(unique),
        "requested_to_unique": requested_to_unique,
        "unique_starts": unique,
    }


def build_cell_start_pool(
    posterior_means: Any,
    *,
    encode_target_a: Callable[[np.ndarray], Any],
    target_a: Any,
    gaussian_count: int,
    gaussian_seed: int,
    gaussian_mean: float = 0.0,
    gaussian_std: float = 1.0,
    dedup_tolerance: float = 1e-8,
) -> dict[str, Any]:
    """Build the contract pool: n_c posterior + mean + mu(a) + R Gaussian."""
    posterior = _finite_array(posterior_means, "posterior_means", 2)
    target = _finite_array(target_a, "target_a", 2)
    _require(len(posterior) > 0 and posterior.shape[1] > 0, "posterior_means must be nonempty")
    _require(target.shape[1] == 2, "target_a must be [H,2]")
    _require(isinstance(gaussian_count, int) and gaussian_count >= 0, "gaussian_count must be nonnegative integer")
    _require(isinstance(gaussian_seed, int) and gaussian_seed >= 0, "gaussian_seed must be nonnegative integer")
    _require(np.isfinite(gaussian_mean) and np.isfinite(gaussian_std) and gaussian_std > 0, "invalid Gaussian controls")
    _require(np.isfinite(dedup_tolerance) and dedup_tolerance >= 0, "invalid dedup tolerance")
    encoded_a = _finite_array(encode_target_a(target.copy()), "mu(a)", 1)
    _require(encoded_a.shape[0] == posterior.shape[1], "mu(a) latent dimension mismatch")
    starts = [
        {"label": f"posterior:{index}", "latent": row.copy()}
        for index, row in enumerate(posterior)
    ]
    starts.append({"label": "posterior_mean", "latent": posterior.mean(axis=0)})
    starts.append({"label": "mu_of_a", "latent": encoded_a})
    rng = np.random.default_rng(gaussian_seed)
    for index, latent in enumerate(
        rng.normal(gaussian_mean, gaussian_std, size=(gaussian_count, posterior.shape[1])).astype(np.float32)
    ):
        starts.append({"label": f"gaussian:{index}", "latent": latent})
    result = _deduplicate_starts(starts, dedup_tolerance)
    result.update(
        {
            "schema": "skillformer_s4_cell_start_pool_v1",
            "expected_requested_count": len(posterior) + gaussian_count + 2,
            "n_c": len(posterior),
            "gaussian_count_R": gaussian_count,
            "gaussian_seed": gaussian_seed,
            "gaussian_mean": gaussian_mean,
            "gaussian_std": gaussian_std,
            "dedup_tolerance": dedup_tolerance,
        }
    )
    _require(result["requested_count"] == result["expected_requested_count"], "start-pool count mismatch")
    return result


def build_native_start_pool(
    *,
    raw_prediction: Any,
    encode_raw_prediction: Callable[[np.ndarray], Any],
    global_posterior_mean: Any,
    gaussian_count: int,
    gaussian_seed: int,
    gaussian_mean: float = 0.0,
    gaussian_std: float = 1.0,
    dedup_tolerance: float = 1e-8,
) -> dict[str, Any]:
    """Build native pool from exactly mu(raw), global posterior mean, and R Gaussian."""
    raw = _finite_array(raw_prediction, "raw_prediction", 2)
    _require(raw.shape[1] == 2 and len(raw) > 0, "raw_prediction must be nonempty [H,2]")
    encoded_raw = _finite_array(encode_raw_prediction(raw.copy()), "mu(raw_prediction)", 1)
    posterior_mean = _finite_array(global_posterior_mean, "global_posterior_mean", 1)
    _require(encoded_raw.shape == posterior_mean.shape and len(encoded_raw) > 0, "native anchor latent dimensions differ")
    anchors = np.stack([encoded_raw, posterior_mean])
    _require(isinstance(gaussian_count, int) and gaussian_count >= 0, "gaussian_count must be nonnegative integer")
    _require(isinstance(gaussian_seed, int) and gaussian_seed >= 0, "gaussian_seed must be nonnegative integer")
    _require(np.isfinite(gaussian_std) and gaussian_std > 0 and np.isfinite(gaussian_mean), "invalid Gaussian controls")
    _require(np.isfinite(dedup_tolerance) and dedup_tolerance >= 0, "invalid dedup tolerance")
    starts = [
        {"label": "mu_of_raw_prediction", "latent": anchors[0]},
        {"label": "global_A_posterior_mean", "latent": anchors[1]},
    ]
    rng = np.random.default_rng(gaussian_seed)
    for index, latent in enumerate(
        rng.normal(gaussian_mean, gaussian_std, size=(gaussian_count, anchors.shape[1])).astype(np.float32)
    ):
        starts.append({"label": f"gaussian:{index}", "latent": latent})
    result = _deduplicate_starts(starts, dedup_tolerance)
    result.update(
        {
            "schema": "skillformer_s4_native_start_pool_v1",
            "expected_requested_count": gaussian_count + 2,
            "gaussian_count_R": gaussian_count,
            "gaussian_seed": gaussian_seed,
            "gaussian_mean": gaussian_mean,
            "gaussian_std": gaussian_std,
            "dedup_tolerance": dedup_tolerance,
        }
    )
    _require(result["requested_count"] == result["expected_requested_count"], "native start-pool count mismatch")
    return result


def _objective(trajectory: torch.Tensor, target: torch.Tensor, kind: str) -> torch.Tensor:
    _require(trajectory.ndim == 2 and trajectory.shape[1] == 2, "decoder trajectory must be [H,2]")
    if kind == "squared_frobenius_over_h":
        _require(target.shape == trajectory.shape, "squared target must match decoder [H,2]")
        return torch.sum((trajectory - target) ** 2) / trajectory.shape[0]
    if kind == "mean_A_ade":
        _require(target.ndim == 3 and target.shape[1:] == trajectory.shape, "A samples must be [n_c,H,2]")
        return torch.linalg.vector_norm(trajectory.unsqueeze(0) - target, dim=2).mean()
    raise ProjectionError(f"unsupported objective: {kind}")


def project_trajectory(
    decoder: Any,
    *,
    target: Any,
    start_pool: Mapping[str, Any],
    objective: str,
    method: str,
    learning_rate: float,
    max_iter: int,
    objective_tolerance: float,
    gradient_tolerance: float,
    role: str,
    target_kind: str,
) -> dict[str, Any]:
    """Optimize z only; retain every start, failure, and best visited iterate."""
    _require(role in {"A", "V0", "engineering"}, "projection may not consume role B")
    _require(target_kind in {"a", "A_samples_for_v", "raw_prediction"}, "unapproved projection target kind")
    if target_kind in {"a", "A_samples_for_v"}:
        _require(role == "A", "p/v projection targets must come from calibration role A")
    if target_kind == "a":
        _require(objective == "squared_frobenius_over_h", "p must use squared Frobenius/H")
    if target_kind == "A_samples_for_v":
        _require(objective == "mean_A_ade", "v must use mean A ADE")
    if target_kind == "raw_prediction":
        _require(objective == "squared_frobenius_over_h", "native raw projection must use squared Frobenius/H")
    _require(method in {"adam", "lbfgs"}, "unsupported optimization method")
    _require(np.isfinite(learning_rate) and learning_rate > 0, "invalid learning rate")
    _require(isinstance(max_iter, int) and not isinstance(max_iter, bool) and max_iter > 0, "invalid max_iter")
    _require(np.isfinite(objective_tolerance) and objective_tolerance >= 0, "invalid objective tolerance")
    _require(np.isfinite(gradient_tolerance) and gradient_tolerance >= 0, "invalid gradient tolerance")
    target_ndim = 3 if objective == "mean_A_ade" else 2
    target_array = _finite_array(target, "target", target_ndim)
    _require(target_array.shape[-1] == 2 and len(target_array) > 0, "target must be nonempty and end in xy")
    unique_starts = start_pool.get("unique_starts")
    _require(isinstance(unique_starts, list) and unique_starts, "start pool has no unique starts")
    latent_dim = len(np.asarray(unique_starts[0]["latent"]))
    _require(all(np.asarray(item["latent"]).shape == (latent_dim,) for item in unique_starts), "inconsistent latent dimensions")

    parameters = list(decoder.parameters()) if hasattr(decoder, "parameters") else []
    buffers = list(decoder.buffers()) if hasattr(decoder, "buffers") else []
    reference = parameters[0] if parameters else (buffers[0] if buffers else None)
    device = reference.device if reference is not None else torch.device("cpu")
    dtype = reference.dtype if reference is not None and reference.dtype.is_floating_point else torch.float32
    snapshots = [parameter.detach().cpu().clone() for parameter in parameters]
    original_requires_grad = [parameter.requires_grad for parameter in parameters]
    original_grads = [None if parameter.grad is None else parameter.grad.detach().clone() for parameter in parameters]
    modules = list(decoder.modules()) if hasattr(decoder, "modules") else []
    module_training = [module.training for module in modules]
    for parameter in parameters:
        parameter.requires_grad_(False)
        parameter.grad = None
    if hasattr(decoder, "eval"):
        decoder.eval()
    target_tensor = torch.as_tensor(target_array, dtype=dtype, device=device)
    start_results = []
    started = time.perf_counter()
    try:
        for unique_index, start in enumerate(unique_starts):
            initial_latent = np.asarray(start["latent"], dtype=np.float32)
            z = torch.tensor(initial_latent, dtype=dtype, device=device, requires_grad=True)
            trace = []
            status = "MAX_ITER"
            previous = None
            best_value = None
            best_latent = None
            best_trajectory = None
            error = None
            try:
                optimizer = (
                    torch.optim.Adam([z], lr=learning_rate)
                    if method == "adam"
                    else torch.optim.LBFGS([z], lr=learning_rate, max_iter=1, tolerance_grad=0.0, tolerance_change=0.0, line_search_fn="strong_wolfe")
                )

                def evaluate(iteration: int, closure_calls: int | None = None):
                    nonlocal best_value, best_latent, best_trajectory
                    optimizer.zero_grad(set_to_none=True)
                    trajectory_value = decoder(z)
                    loss_value = _objective(trajectory_value, target_tensor, objective)
                    if not torch.isfinite(trajectory_value).all() or not torch.isfinite(loss_value):
                        raise FloatingPointError("nonfinite trajectory or objective")
                    loss_value.backward()
                    if z.grad is None or not torch.isfinite(z.grad).all():
                        raise FloatingPointError("nonfinite or missing latent gradient")
                    value = float(loss_value.item())
                    grad_norm = float(torch.linalg.vector_norm(z.grad.double()).item())
                    if not np.isfinite(grad_norm):
                        raise FloatingPointError("nonfinite latent gradient norm")
                    entry = {
                        "iteration": iteration,
                        "objective": value,
                        "gradient_norm": grad_norm,
                        "latent": z.detach().cpu().numpy().copy(),
                    }
                    if closure_calls is not None:
                        entry["closure_calls"] = closure_calls
                    trace.append(entry)
                    if best_value is None or value < best_value:
                        best_value = value
                        best_latent = z.detach().cpu().numpy().copy()
                        best_trajectory = trajectory_value.detach().cpu().numpy().copy()
                    return value, grad_norm

                for iteration in range(max_iter):
                    value, grad_norm = evaluate(iteration)
                    if grad_norm <= gradient_tolerance:
                        status = "GRADIENT_TOLERANCE"
                        break
                    if previous is not None and abs(previous - value) <= objective_tolerance:
                        status = "OBJECTIVE_TOLERANCE"
                        break
                    previous = value
                    if method == "adam":
                        optimizer.step()
                    else:
                        closure_calls = 0
                        def closure():
                            nonlocal closure_calls, best_value, best_latent, best_trajectory
                            closure_calls += 1
                            optimizer.zero_grad(set_to_none=True)
                            trajectory_value = decoder(z)
                            loss_value = _objective(trajectory_value, target_tensor, objective)
                            if not torch.isfinite(trajectory_value).all() or not torch.isfinite(loss_value):
                                raise FloatingPointError("nonfinite LBFGS closure")
                            loss_value.backward()
                            if z.grad is None or not torch.isfinite(z.grad).all():
                                raise FloatingPointError("nonfinite LBFGS gradient")
                            closure_grad_norm = float(torch.linalg.vector_norm(z.grad.double()).item())
                            if not np.isfinite(closure_grad_norm):
                                raise FloatingPointError("nonfinite LBFGS gradient norm")
                            closure_value = float(loss_value.item())
                            trace.append(
                                {
                                    "iteration": iteration,
                                    "phase": "lbfgs_closure",
                                    "closure_call": closure_calls,
                                    "objective": closure_value,
                                    "gradient_norm": closure_grad_norm,
                                    "latent": z.detach().cpu().numpy().copy(),
                                }
                            )
                            if best_value is None or closure_value < best_value:
                                best_value = closure_value
                                best_latent = z.detach().cpu().numpy().copy()
                                best_trajectory = trajectory_value.detach().cpu().numpy().copy()
                            return loss_value
                        optimizer.step(closure)
                        trace.append({"iteration": iteration, "phase": "lbfgs_step_summary", "closure_calls": closure_calls})
                # Evaluate the post-step final iterate without letting it replace
                # a better visited point unless its objective is actually lower.
                if status == "MAX_ITER":
                    evaluate(max_iter)
            except Exception as exc:
                status = "FAILED"
                error = f"{type(exc).__name__}: {exc}"
            start_results.append(
                {
                    "unique_index": unique_index,
                    "source_labels": list(start["source_labels"]),
                    "status": status,
                    "error": error,
                    "initial_latent": initial_latent.copy(),
                    "iterations_recorded": len(trace),
                    "trace": trace,
                    "best_latent": best_latent,
                    "best_trajectory": best_trajectory,
                    "best_objective": best_value,
                    "final_latent": z.detach().cpu().numpy().copy() if torch.isfinite(z).all() else None,
                }
            )
    finally:
        for parameter, requires_grad, grad in zip(parameters, original_requires_grad, original_grads):
            parameter.requires_grad_(requires_grad)
            parameter.grad = None if grad is None else grad
        for module, training in zip(modules, module_training):
            module.training = training

    decoder_unchanged = all(torch.equal(parameter.detach().cpu(), before) for parameter, before in zip(parameters, snapshots))
    _require(decoder_unchanged, "decoder parameters changed during projection")
    finite_candidates = [item for item in start_results if item["best_objective"] is not None]
    best = min(finite_candidates, key=lambda item: item["best_objective"]) if finite_candidates else None
    failure_count = sum(item["status"] == "FAILED" for item in start_results)
    pool_metadata = {
        key: value for key, value in start_pool.items()
        if key != "unique_starts"
    }
    return {
        "schema": "skillformer_s4_projection_engineering_v1",
        "status": "ENGINEERING_COMPLETE" if failure_count == 0 and best is not None else "PRECONDITION_BLOCKED",
        "formal_ready": False,
        "role": role,
        "target_kind": target_kind,
        "objective": objective,
        "method": method,
        "controls": {
            "learning_rate": learning_rate,
            "max_iter": max_iter,
            "objective_tolerance": objective_tolerance,
            "gradient_tolerance": gradient_tolerance,
        },
        "latent_box_used": False,
        "decoder_parameters_unchanged": decoder_unchanged,
        "decoder_device": str(device),
        "decoder_dtype": str(dtype),
        "elapsed_seconds": time.perf_counter() - started,
        "requested_start_count": start_pool.get("requested_count"),
        "unique_start_count": len(unique_starts),
        "requested_to_unique": start_pool.get("requested_to_unique"),
        "start_pool_metadata": pool_metadata,
        "start_results": start_results,
        "failure_count": failure_count,
        "best_unique_index": best["unique_index"] if best is not None else None,
        "best_objective": best["best_objective"] if best is not None else None,
        "best_latent": best["best_latent"] if best is not None else None,
        "best_trajectory": best["best_trajectory"] if best is not None else None,
        "interpretation": "best_achieved_not_global_optimum_certificate",
    }


def to_jsonable_projection(result: Mapping[str, Any]) -> dict[str, Any]:
    def convert(value: Any):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        if isinstance(value, Mapping):
            return {str(key): convert(item) for key, item in value.items()}
        if isinstance(value, (list, tuple)):
            return [convert(item) for item in value]
        return value
    converted = convert(result)
    json.dumps(converted, allow_nan=False, sort_keys=True)
    return converted
