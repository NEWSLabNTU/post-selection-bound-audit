#!/usr/bin/env python3
"""Fail-closed stage-2 slot-semantics rehearsal skeleton.

This module has two deliberately separate parts:

* The CLI performs only NumPy/identity transformations and exact audits.  It
  imports no model framework and cannot run a model forward.
* ``record_repeatability_probe`` is an injectable interface for a later,
  separately authorized frozen-eval forward.  The CLI never calls it.

The checked-in runtime binding is intentionally incomplete, so running the CLI
with that template must fail before reading an action input.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

import numpy as np


class RehearsalError(RuntimeError):
    pass


def _json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise RehearsalError(f"expected JSON object: {path}")
    return value


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _load_npz(path: Path) -> dict[str, np.ndarray]:
    with np.load(path, allow_pickle=False) as source:
        return {name: np.asarray(source[name]) for name in source.files}


def _ensure_plain_array(name: str, value: np.ndarray) -> None:
    if value.dtype.hasobject:
        raise RehearsalError(f"object dtype is forbidden for exact audit: {name}")


def _array_digest(value: np.ndarray) -> str:
    value = np.asarray(value)
    _ensure_plain_array("digest", value)
    h = hashlib.sha256()
    h.update(value.dtype.str.encode("ascii"))
    h.update(json.dumps(list(value.shape), separators=(",", ":")).encode("ascii"))
    h.update(np.ascontiguousarray(value).tobytes(order="C"))
    return h.hexdigest()


def _exact(left: np.ndarray, right: np.ndarray) -> bool:
    left = np.asarray(left)
    right = np.asarray(right)
    return (
        left.dtype == right.dtype
        and left.shape == right.shape
        and np.ascontiguousarray(left).tobytes(order="C")
        == np.ascontiguousarray(right).tobytes(order="C")
    )


def _decode_ids(value: np.ndarray) -> list[str]:
    value = np.asarray(value)
    if value.ndim != 1 or value.dtype.kind not in ("S", "U"):
        raise RehearsalError("slot_ids must be a one-dimensional fixed string array")
    return [item.decode("utf-8") if isinstance(item, bytes) else str(item) for item in value.tolist()]


def _encode_ids(ids: Sequence[str], dtype: np.dtype[Any]) -> np.ndarray:
    return np.asarray(list(ids), dtype=dtype)


def _real_slots(ids: Sequence[str], pad_id: str) -> list[int]:
    seen_pad = False
    real: list[int] = []
    observed: set[str] = set()
    for index, identity in enumerate(ids):
        if identity == pad_id:
            seen_pad = True
            continue
        if seen_pad:
            raise RehearsalError("padding must be a contiguous suffix")
        if identity in observed:
            raise RehearsalError(f"duplicate real slot identity: {identity}")
        observed.add(identity)
        real.append(index)
    return real


def _take_row(value: np.ndarray, index: int, axis: int) -> np.ndarray:
    return np.take(value, index, axis=axis)


def _zero_row(value: np.ndarray, axis: int) -> np.ndarray:
    shape = list(value.shape)
    del shape[axis]
    return np.zeros(shape, dtype=value.dtype)


def _stack_rows(rows: Sequence[np.ndarray], axis: int) -> np.ndarray:
    return np.stack([np.asarray(row) for row in rows], axis=axis)


def _expected_keys(model_binding: Mapping[str, Any]) -> set[str]:
    return (
        {str(model_binding["slot_ids_field"])}
        | set(model_binding["slot_fields"])
        | set(model_binding["index_fields"])
        | set(model_binding["static_fields"])
    )


def _validate_bundle(bundle: Mapping[str, np.ndarray], model_binding: Mapping[str, Any]) -> tuple[list[str], list[int]]:
    expected = _expected_keys(model_binding)
    actual = set(bundle)
    if actual != expected:
        raise RehearsalError(
            f"input field registry mismatch: missing={sorted(expected-actual)} unknown={sorted(actual-expected)}"
        )
    for name, value in bundle.items():
        _ensure_plain_array(name, value)

    id_field = str(model_binding["slot_ids_field"])
    ids = _decode_ids(bundle[id_field])
    slot_count = int(model_binding["slot_count"])
    if len(ids) != slot_count:
        raise RehearsalError(f"slot count mismatch: ids={len(ids)} binding={slot_count}")
    real = _real_slots(ids, str(model_binding["pad_id"]))

    for name, raw_axis in model_binding["slot_fields"].items():
        value = bundle[name]
        axis = int(raw_axis)
        if axis < 0:
            axis += value.ndim
        if axis < 0 or axis >= value.ndim:
            raise RehearsalError(f"invalid slot axis for {name}: {raw_axis}")
        if value.shape[axis] != slot_count:
            raise RehearsalError(f"slot length mismatch for {name}: {value.shape[axis]} != {slot_count}")
        for pad_index in range(len(real), slot_count):
            if not _exact(_take_row(value, pad_index, axis), _zero_row(value, axis)):
                raise RehearsalError(f"nonzero/nonempty padding row: field={name} slot={pad_index}")

    for name, role in model_binding["index_fields"].items():
        if role not in ("ego", "center"):
            raise RehearsalError(f"unsupported role for index field {name}: {role}")
        if bundle[name].size != 1:
            raise RehearsalError(f"index field must contain exactly one value: {name}")
    return ids, real


def _assert_role(ids: Sequence[str], identity: str, role: str) -> int:
    positions = [index for index, value in enumerate(ids) if value == identity]
    if len(positions) != 1:
        raise RehearsalError(f"{role} identity must occur exactly once: {identity}; positions={positions}")
    return positions[0]


def _validate_role_markers(
    bundle: Mapping[str, np.ndarray],
    ids: Sequence[str],
    ego_id: str,
    center_id: str,
    model_binding: Mapping[str, Any],
) -> None:
    role_ids = {"ego": ego_id, "center": center_id}
    checks = model_binding.get("role_marker_checks", [])
    if {str(check.get("role")) for check in checks} != {"ego", "center"}:
        raise RehearsalError("complete binding must provide exactly ego and center role-marker checks")
    for check in checks:
        role = str(check["role"])
        field = str(check["field"])
        mask_field = str(check["valid_mask_field"])
        if field not in bundle or mask_field not in bundle:
            raise RehearsalError(f"role marker references missing field: {field}/{mask_field}")
        value = bundle[field]
        feature_axis = int(check["feature_axis"])
        slot_axis = int(check["slot_axis"])
        if feature_axis < 0:
            feature_axis += value.ndim
        if slot_axis < 0:
            slot_axis += value.ndim
        if feature_axis == slot_axis:
            raise RehearsalError(f"feature and slot axes collide in role marker: {role}")
        marker = np.take(value, int(check["feature_index"]), axis=feature_axis)
        marker_slot_axis = slot_axis - 1 if feature_axis < slot_axis else slot_axis
        marker = np.moveaxis(marker, marker_slot_axis, 0)

        mask = bundle[mask_field]
        mask_slot_axis = int(check["valid_mask_slot_axis"])
        if mask_slot_axis < 0:
            mask_slot_axis += mask.ndim
        mask = np.moveaxis(mask, mask_slot_axis, 0)
        if marker.shape != mask.shape:
            raise RehearsalError(
                f"role marker/mask shape mismatch for {role}: {marker.shape} != {mask.shape}"
            )
        role_index = _assert_role(ids, role_ids[role], role)
        expected = np.zeros_like(marker)
        expected[role_index] = mask[role_index].astype(marker.dtype, copy=False)
        if not _exact(marker, expected):
            raise RehearsalError(f"{role} marker does not exactly follow identity and validity mask")


def _candidate_rows(
    path: Path,
    expected_sha256: str,
    model_binding: Mapping[str, Any],
    baseline: Mapping[str, np.ndarray],
) -> dict[str, np.ndarray]:
    if _file_sha256(path) != expected_sha256.lower():
        raise RehearsalError(f"candidate NPZ SHA-256 mismatch: {path}")
    rows = _load_npz(path)
    expected = set(model_binding["slot_fields"])
    if set(rows) != expected:
        raise RehearsalError(
            f"candidate field registry mismatch: missing={sorted(expected-set(rows))} unknown={sorted(set(rows)-expected)}"
        )
    for name, raw_axis in model_binding["slot_fields"].items():
        base = baseline[name]
        axis = int(raw_axis)
        if axis < 0:
            axis += base.ndim
        expected_shape = list(base.shape)
        del expected_shape[axis]
        row = rows[name]
        _ensure_plain_array(name, row)
        if row.dtype != base.dtype or list(row.shape) != expected_shape:
            raise RehearsalError(
                f"candidate row mismatch for {name}: dtype/shape {row.dtype}/{list(row.shape)} "
                f"!= {base.dtype}/{expected_shape}"
            )
    return rows


def _transform(
    baseline: Mapping[str, np.ndarray],
    model_binding: Mapping[str, Any],
    action: Mapping[str, Any],
    ego_id: str,
    center_id: str,
) -> tuple[dict[str, np.ndarray], list[str], list[tuple[str, int | None]]]:
    ids, real = _validate_bundle(baseline, model_binding)
    _assert_role(ids, ego_id, "ego")
    _assert_role(ids, center_id, "center")
    _validate_role_markers(baseline, ids, ego_id, center_id, model_binding)
    pad_id = str(model_binding["pad_id"])
    kind = str(action["kind"])
    incoming: dict[str, np.ndarray] | None = None

    if kind == "roundtrip":
        expected_ids = list(ids)
        tokens: list[tuple[str, int | None]] = [("baseline", index) for index in range(len(ids))]
    elif kind in ("delete", "swap"):
        outgoing_id = str(action["outgoing_id"])
        if outgoing_id in (ego_id, center_id):
            raise RehearsalError(f"protected identity cannot be removed: {outgoing_id}")
        if outgoing_id not in ids:
            raise RehearsalError(f"outgoing identity is not in S0: {outgoing_id}")
        kept = [index for index in real if ids[index] != outgoing_id]
        expected_ids = [ids[index] for index in kept]
        tokens = [("baseline", index) for index in kept]
        if kind == "swap":
            incoming_id = str(action["incoming_id"])
            if not bool(action.get("outside_native_topk_confirmed", False)):
                raise RehearsalError("swap requires outside_native_topk_confirmed=true")
            if incoming_id == pad_id or incoming_id in ids:
                raise RehearsalError(f"incoming identity must be outside S0 and non-padding: {incoming_id}")
            incoming = _candidate_rows(
                Path(action["incoming_npz"]),
                str(action["incoming_npz_sha256"]),
                model_binding,
                baseline,
            )
            expected_ids.append(incoming_id)
            tokens.append(("incoming", None))
        while len(expected_ids) < len(ids):
            expected_ids.append(pad_id)
            tokens.append(("pad", None))
        if len(expected_ids) != len(ids):
            raise RehearsalError("action produced more slots than the fixed budget")
    else:
        raise RehearsalError(f"unsupported action kind: {kind}")

    result: dict[str, np.ndarray] = {}
    id_field = str(model_binding["slot_ids_field"])
    result[id_field] = _encode_ids(expected_ids, baseline[id_field].dtype)

    for name, raw_axis in model_binding["slot_fields"].items():
        source = baseline[name]
        axis = int(raw_axis)
        if axis < 0:
            axis += source.ndim
        rows: list[np.ndarray] = []
        for token, index in tokens:
            if token == "baseline":
                assert index is not None
                rows.append(_take_row(source, index, axis))
            elif token == "incoming":
                assert incoming is not None
                rows.append(incoming[name])
            elif token == "pad":
                rows.append(_zero_row(source, axis))
            else:
                raise AssertionError(token)
        result[name] = _stack_rows(rows, axis)

    role_to_id = {"ego": ego_id, "center": center_id}
    for name, role in model_binding["index_fields"].items():
        target = _assert_role(expected_ids, role_to_id[role], role)
        original = baseline[name]
        result[name] = np.asarray(target, dtype=original.dtype).reshape(original.shape)

    for name in model_binding["static_fields"]:
        result[name] = np.array(baseline[name], copy=True)

    if _decode_ids(result[id_field]) != expected_ids:
        raise RehearsalError("identity vector differs from the exact action expectation")
    _assert_role(expected_ids, ego_id, "ego")
    center_index = _assert_role(expected_ids, center_id, "center")
    _validate_role_markers(result, expected_ids, ego_id, center_id, model_binding)
    for name, role in model_binding["index_fields"].items():
        expected_index = center_index if role == "center" else _assert_role(expected_ids, ego_id, "ego")
        if int(np.asarray(result[name]).reshape(-1)[0]) != expected_index:
            raise RehearsalError(f"index field was not remapped correctly: {name}")

    for name in model_binding["static_fields"]:
        if not _exact(result[name], baseline[name]):
            raise RehearsalError(f"static field changed: {name}")
    for name, raw_axis in model_binding["slot_fields"].items():
        axis = int(raw_axis)
        if axis < 0:
            axis += baseline[name].ndim
        for output_index, (token, source_index) in enumerate(tokens):
            actual = _take_row(result[name], output_index, axis)
            if token == "baseline":
                assert source_index is not None
                expected = _take_row(baseline[name], source_index, axis)
            elif token == "incoming":
                assert incoming is not None
                expected = incoming[name]
            else:
                expected = _zero_row(baseline[name], axis)
            if not _exact(actual, expected):
                raise RehearsalError(
                    f"slot array desynchronized: field={name} output_slot={output_index} source={token}:{source_index}"
                )

    if kind == "roundtrip":
        for name in baseline:
            if not _exact(result[name], baseline[name]):
                raise RehearsalError(f"S0 roundtrip changed input field: {name}")
    return result, expected_ids, tokens


def _bundle_digests(bundle: Mapping[str, np.ndarray]) -> dict[str, str]:
    return {name: _array_digest(value) for name, value in sorted(bundle.items())}


def _write_new_json(path: Path, payload: Mapping[str, Any]) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def _require_bound_file(path_text: Any, sha256_text: Any, label: str) -> None:
    if not path_text or not sha256_text or len(str(sha256_text)) != 64:
        raise RehearsalError(f"runtime binding lacks full path/hash: {label}")
    path = Path(str(path_text))
    if not path.is_file():
        raise RehearsalError(f"bound file is not present: {label}: {path}")
    if _file_sha256(path) != str(sha256_text).lower():
        raise RehearsalError(f"bound file SHA-256 mismatch: {label}: {path}")


def _validate_runtime_binding(binding: Mapping[str, Any], model_name: str) -> Mapping[str, Any]:
    if binding.get("binding_complete") is not True:
        raise RehearsalError("runtime binding is incomplete; refuse to run a semantic rehearsal")
    deployment = binding["deployment"]
    root = Path(str(deployment["unitraj_root"]))
    for name, entry in deployment["source_files"].items():
        relative = entry.get("relative_path")
        digest = entry.get("sha256")
        if not relative or not digest or len(str(digest)) != 64:
            raise RehearsalError(f"deployment source binding incomplete: {name}")
        _require_bound_file(root / str(relative), digest, f"deployment source {name}")

    model_binding = binding["models"][model_name]
    fields = model_binding.get("forward_input_fields")
    if not isinstance(fields, list) or not fields:
        raise RehearsalError("forward_input_fields must be bound from deployed model code")
    if not set(map(str, fields)).issubset(_expected_keys(model_binding)):
        raise RehearsalError("forward_input_fields contains an unregistered input field")
    roles = [str(check.get("role")) for check in model_binding.get("role_marker_checks", [])]
    if sorted(roles) != ["center", "ego"]:
        raise RehearsalError("role_marker_checks must bind exactly center and ego")
    _require_bound_file(
        model_binding["checkpoint"].get("path"),
        model_binding["checkpoint"].get("sha256"),
        f"{model_name} checkpoint",
    )
    _require_bound_file(
        model_binding["eval_config"].get("path"),
        model_binding["eval_config"].get("sha256"),
        f"{model_name} eval config",
    )
    return model_binding


def _as_array(value: Any) -> np.ndarray:
    if isinstance(value, np.ndarray):
        return value
    if hasattr(value, "detach") and hasattr(value, "cpu") and hasattr(value, "numpy"):
        return np.asarray(value.detach().cpu().numpy())
    return np.asarray(value)


def _flatten_outputs(value: Any, prefix: str = "output") -> dict[str, np.ndarray]:
    if isinstance(value, Mapping):
        flattened: dict[str, np.ndarray] = {}
        for key in sorted(value, key=str):
            flattened.update(_flatten_outputs(value[key], f"{prefix}.{key}"))
        return flattened
    if isinstance(value, (list, tuple)):
        flattened = {}
        for index, item in enumerate(value):
            flattened.update(_flatten_outputs(item, f"{prefix}[{index}]"))
        return flattened
    array = _as_array(value)
    _ensure_plain_array(prefix, array)
    return {prefix: array}


def _numeric_difference(reference: np.ndarray, candidate: np.ndarray) -> dict[str, Any]:
    exact = _exact(reference, candidate)
    report: dict[str, Any] = {"exact_equal": exact}
    if reference.dtype != candidate.dtype or reference.shape != candidate.shape:
        report.update({"comparable": False, "mismatch_count": None, "max_abs_diff": None})
        return report
    if reference.dtype.kind not in "biufc":
        report.update({"comparable": False, "mismatch_count": None, "max_abs_diff": None})
        return report
    left = reference.astype(np.complex128 if reference.dtype.kind == "c" else np.float64, copy=False)
    right = candidate.astype(np.complex128 if candidate.dtype.kind == "c" else np.float64, copy=False)
    both_nan = np.isnan(left) & np.isnan(right)
    unequal = (left != right) & ~both_nan
    diff = np.abs(left - right)
    finite = np.isfinite(diff)
    max_abs = float(diff[finite].max()) if finite.any() else (0.0 if not unequal.any() else math.inf)
    report.update({"comparable": True, "mismatch_count": int(unequal.sum()), "max_abs_diff": max_abs})
    return report


def record_repeatability_probe(
    *,
    forward_once: Callable[[Mapping[str, Any]], Any],
    identical_inputs: Mapping[str, Any],
    frozen_eval_attestation: Mapping[str, Any],
    repeats: int = 2,
    registered_loss_once: Callable[[Any, Mapping[str, Any]], Any] | None = None,
) -> dict[str, Any]:
    """Record exact repeated-forward differences; never applies a tolerance.

    This interface is intentionally not reachable from the CLI.  A later
    authorized runner must supply the deployed forward callback and evidence.
    """
    required_true = ("eval_mode", "gradient_enabled_false", "parameters_frozen")
    for name in required_true:
        if frozen_eval_attestation.get(name) is not True:
            raise RehearsalError(f"frozen eval attestation missing/false: {name}")
    for name in ("checkpoint_sha256", "eval_config_sha256"):
        value = str(frozen_eval_attestation.get(name, ""))
        if len(value) != 64:
            raise RehearsalError(f"missing full SHA-256 attestation: {name}")
    if repeats < 2:
        raise RehearsalError("repeatability probe requires at least two forwards")

    input_arrays = _flatten_outputs(identical_inputs, "input")
    input_digest = {name: _array_digest(value) for name, value in input_arrays.items()}
    runs: list[dict[str, np.ndarray]] = []
    losses: list[Any] = []
    for _ in range(repeats):
        output = forward_once(identical_inputs)
        if {name: _array_digest(value) for name, value in _flatten_outputs(identical_inputs, "input").items()} != input_digest:
            raise RehearsalError("forward callback mutated the supposedly identical input")
        runs.append(_flatten_outputs(output))
        if registered_loss_once is not None:
            loss_value = _as_array(registered_loss_once(output, identical_inputs))
            losses.append(loss_value.tolist())

    reference_keys = set(runs[0])
    if any(set(run) != reference_keys for run in runs[1:]):
        raise RehearsalError("forward output structure changed between repetitions")
    comparisons: list[dict[str, Any]] = []
    for run_index, run in enumerate(runs[1:], start=1):
        comparisons.append(
            {
                "reference_run": 0,
                "candidate_run": run_index,
                "outputs": {
                    name: {
                        "reference_sha256": _array_digest(runs[0][name]),
                        "candidate_sha256": _array_digest(run[name]),
                        **_numeric_difference(runs[0][name], run[name]),
                    }
                    for name in sorted(reference_keys)
                },
            }
        )
    return {
        "schema": "frozen-eval-repeatability-record-v0.1",
        "attestation": dict(frozen_eval_attestation),
        "repeats": repeats,
        "input_sha256": input_digest,
        "comparisons": comparisons,
        "tolerance": None,
        "loss": {
            "status": "RECORDED_WITH_REGISTERED_CALLBACK" if registered_loss_once is not None else "PENDING_REGISTERED_LOSS_BINDING",
            "values": losses if registered_loss_once is not None else None,
        },
        "acceptance_claim": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binding", type=Path, required=True)
    parser.add_argument("--model", choices=("autobot", "wayformer"), required=True)
    parser.add_argument("--baseline-npz", type=Path, required=True)
    parser.add_argument("--actions-json", type=Path, required=True)
    parser.add_argument("--report-json", type=Path, required=True)
    args = parser.parse_args()

    binding = _json(args.binding)
    model_binding = _validate_runtime_binding(binding, args.model)
    plan = _json(args.actions_json)
    baseline_sha256 = _file_sha256(args.baseline_npz)
    if baseline_sha256 != str(plan["baseline_npz_sha256"]).lower():
        raise RehearsalError("baseline NPZ SHA-256 mismatch")
    baseline = _load_npz(args.baseline_npz)
    ego_id = str(plan["ego_id"])
    center_id = str(plan["center_id"])
    actions = plan["actions"]
    if not isinstance(actions, list) or not actions:
        raise RehearsalError("actions must be a non-empty list")

    seen_action_ids: set[str] = set()
    records: list[dict[str, Any]] = []
    baseline_digests = _bundle_digests(baseline)
    for action in actions:
        action_id = str(action["action_id"])
        if action_id in seen_action_ids:
            raise RehearsalError(f"duplicate action_id: {action_id}")
        seen_action_ids.add(action_id)
        transformed, expected_ids, tokens = _transform(baseline, model_binding, action, ego_id, center_id)
        records.append(
            {
                "action_id": action_id,
                "kind": action["kind"],
                "expected_identities": expected_ids,
                "identity_exact": True,
                "ego_preserved_and_indexed": True,
                "center_preserved_and_indexed": True,
                "all_registered_arrays_synchronized": True,
                "source_slots": [{"kind": kind, "index": index} for kind, index in tokens],
                "output_sha256": _bundle_digests(transformed),
            }
        )

    _write_new_json(
        args.report_json,
        {
            "schema": "stage2-semantics-rehearsal-report-v0.1",
            "status": "COMPLETED_LOCAL_ARRAY_AUDIT_ONLY",
            "model": args.model,
            "sample_id": plan.get("sample_id"),
            "baseline_npz_sha256": baseline_sha256,
            "baseline_sha256": baseline_digests,
            "actions": records,
            "model_forward_ran": False,
            "gpu_used": False,
            "training_started": False,
            "acceptance_claim": False,
        },
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
