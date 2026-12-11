"""Synthetic reference implementation of Stage-2 delete/swap semantics.

This module deliberately knows nothing about a deployed preprocessing pipeline.
It accepts only the explicit array schema in INPUT_SPEC.md and implements
delete+compact+pad and delete+compact+append.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import numbers
from typing import Any, Dict, Hashable, Mapping, Optional, Sequence, Tuple

import numpy as np


OBJECT_ARRAY_KEYS: Tuple[str, ...] = (
    "obj_trajs",
    "obj_trajs_mask",
    "obj_trajs_pos",
    "obj_trajs_last_pos",
    "obj_trajs_future_state",
    "obj_trajs_future_mask",
)

WINDOW_ARRAY_KEYS: Tuple[str, ...] = (
    "map_polylines",
    "map_polylines_mask",
    "center_gt_trajs",
    "center_gt_trajs_mask",
)

WINDOW_META_KEYS: Tuple[str, ...] = (
    "slot_ids",
    "ego_id",
    "track_index_to_predict",
)

WINDOW_KEYS = frozenset(OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS + WINDOW_META_KEYS)
CANDIDATE_KEYS = frozenset(("candidate_id", "rank") + OBJECT_ARRAY_KEYS)


class SchemaError(ValueError):
    """Raised when a window or candidate pool violates the declared schema."""


class InvalidAction(ValueError):
    """Raised when a requested action is not legal under the synthetic contract."""


@dataclass(frozen=True)
class Action:
    kind: str
    remove_id: Hashable
    incoming_id: Optional[Hashable] = None


@dataclass
class ActionOutput:
    state: Dict[str, Any]
    record: Dict[str, Any]


def _require_exact_keys(value: Mapping[str, Any], expected: frozenset[str], label: str) -> None:
    actual = set(value.keys())
    missing = expected - actual
    extra = actual - expected
    if missing or extra:
        details = []
        if missing:
            details.append("missing=" + repr(sorted(missing)))
        if extra:
            details.append("undeclared=" + repr(sorted(extra)))
        raise SchemaError(f"{label} keys do not match schema: " + ", ".join(details))


def _require_array(
    value: Any, *, key: str, dtype: np.dtype, ndim: int, shape: Optional[Tuple[int, ...]] = None
) -> np.ndarray:
    if not isinstance(value, np.ndarray):
        raise SchemaError(f"{key} must be a numpy.ndarray")
    if value.dtype != np.dtype(dtype):
        raise SchemaError(f"{key} must have dtype {np.dtype(dtype)}, got {value.dtype}")
    if value.ndim != ndim:
        raise SchemaError(f"{key} must have ndim {ndim}, got {value.ndim}")
    if shape is not None and value.shape != shape:
        raise SchemaError(f"{key} must have shape {shape}, got {value.shape}")
    return value


def _require_hashable_identity(value: Any, label: str) -> Hashable:
    if value is None:
        raise SchemaError(f"{label} may not be None")
    try:
        hash(value)
    except TypeError as exc:
        raise SchemaError(f"{label} must be hashable") from exc
    return value


def _exactly_zero(row: np.ndarray) -> bool:
    """Bit-exact canonical zero/False check (therefore rejects float -0.0)."""
    return row.tobytes(order="C") == np.zeros(row.shape, dtype=row.dtype).tobytes(order="C")


def validate_window(window: Mapping[str, Any]) -> Dict[str, int]:
    """Validate one S0 window and return its dimensions.

    The function is read-only. Unknown keys are rejected rather than silently
    passing through arrays whose object/window behavior is undefined.
    """
    if not isinstance(window, Mapping):
        raise SchemaError("window must be a mapping")
    _require_exact_keys(window, WINDOW_KEYS, "window")

    obj_trajs = _require_array(window["obj_trajs"], key="obj_trajs", dtype=np.float32, ndim=3)
    K, Th, A = obj_trajs.shape
    if K < 1 or Th < 1 or A < 1:
        raise SchemaError("obj_trajs dimensions K, Th, and A must be positive")
    _require_array(
        window["obj_trajs_mask"], key="obj_trajs_mask", dtype=np.bool_, ndim=2, shape=(K, Th)
    )
    _require_array(
        window["obj_trajs_pos"], key="obj_trajs_pos", dtype=np.float32, ndim=3, shape=(K, Th, 3)
    )
    _require_array(
        window["obj_trajs_last_pos"], key="obj_trajs_last_pos", dtype=np.float32, ndim=2, shape=(K, 3)
    )

    future_state = _require_array(
        window["obj_trajs_future_state"], key="obj_trajs_future_state", dtype=np.float32, ndim=3
    )
    if future_state.shape[0] != K or future_state.shape[2] != 4 or future_state.shape[1] < 1:
        raise SchemaError("obj_trajs_future_state must have shape (K, Tf, 4), with Tf positive")
    Tf = future_state.shape[1]
    _require_array(
        window["obj_trajs_future_mask"],
        key="obj_trajs_future_mask",
        dtype=np.bool_,
        ndim=2,
        shape=(K, Tf),
    )

    map_polylines = _require_array(
        window["map_polylines"], key="map_polylines", dtype=np.float32, ndim=3
    )
    P, Q, width = map_polylines.shape
    if width != 7:
        raise SchemaError("map_polylines must have shape (P, Q, 7)")
    _require_array(
        window["map_polylines_mask"],
        key="map_polylines_mask",
        dtype=np.bool_,
        ndim=2,
        shape=(P, Q),
    )
    _require_array(
        window["center_gt_trajs"],
        key="center_gt_trajs",
        dtype=np.float32,
        ndim=2,
        shape=(Tf, 4),
    )
    _require_array(
        window["center_gt_trajs_mask"],
        key="center_gt_trajs_mask",
        dtype=np.bool_,
        ndim=1,
        shape=(Tf,),
    )

    slot_ids = window["slot_ids"]
    if not isinstance(slot_ids, (list, tuple)) or len(slot_ids) != K:
        raise SchemaError(f"slot_ids must be a list/tuple of length {K}")
    occupied_ids = []
    saw_empty = False
    occupied_count = 0
    for slot, identity in enumerate(slot_ids):
        if identity is None:
            saw_empty = True
        else:
            if saw_empty:
                raise SchemaError("occupied slot found after None; occupied slots must be a prefix")
            _require_hashable_identity(identity, f"slot_ids[{slot}]")
            occupied_ids.append(identity)
            occupied_count += 1
    if len(set(occupied_ids)) != len(occupied_ids):
        raise SchemaError("occupied slot identities must be unique")
    if occupied_count < 1:
        raise SchemaError("at least one occupied slot (ego) is required")

    for key in OBJECT_ARRAY_KEYS:
        array = window[key]
        if array.shape[0] != K:
            raise SchemaError(f"{key} object axis length must be K={K}, got {array.shape[0]}")
        for slot in range(occupied_count, K):
            if not _exactly_zero(array[slot]):
                raise SchemaError(f"{key}[{slot}] must be bit-exact zero/False for an empty slot")

    ego_id = _require_hashable_identity(window["ego_id"], "ego_id")
    if occupied_ids.count(ego_id) != 1:
        raise SchemaError("ego_id must identify exactly one occupied slot")
    track_index = window["track_index_to_predict"]
    if isinstance(track_index, (bool, np.bool_)) or not isinstance(track_index, numbers.Integral):
        raise SchemaError("track_index_to_predict must be an integer")
    track_index = int(track_index)
    actual_index = occupied_ids.index(ego_id)
    if track_index != actual_index:
        raise SchemaError(
            f"track_index_to_predict={track_index} does not equal ego slot {actual_index}"
        )

    return {"K": K, "Th": Th, "A": A, "Tf": Tf, "P": P, "Q": Q, "occupied": occupied_count}


def validate_candidates(
    window: Mapping[str, Any], candidates: Sequence[Mapping[str, Any]]
) -> None:
    """Validate an external candidate pool against a validated S0 window."""
    dims = validate_window(window)
    if isinstance(candidates, (str, bytes)) or not isinstance(candidates, Sequence):
        raise SchemaError("candidates must be a sequence")
    if candidates and dims["occupied"] != dims["K"]:
        raise SchemaError("candidate pool may be nonempty only when S0 is full")

    seen = set(window["slot_ids"][: dims["occupied"]])
    candidate_seen = set()
    row_shapes = {key: window[key].shape[1:] for key in OBJECT_ARRAY_KEYS}
    row_dtypes = {key: window[key].dtype for key in OBJECT_ARRAY_KEYS}
    for index, candidate in enumerate(candidates):
        if not isinstance(candidate, Mapping):
            raise SchemaError(f"candidate[{index}] must be a mapping")
        _require_exact_keys(candidate, CANDIDATE_KEYS, f"candidate[{index}]")
        identity = _require_hashable_identity(candidate["candidate_id"], f"candidate[{index}].candidate_id")
        if identity in seen:
            raise SchemaError(f"candidate identity {identity!r} is already present in S0")
        if identity in candidate_seen:
            raise SchemaError(f"duplicate candidate identity {identity!r}")
        candidate_seen.add(identity)
        rank = candidate["rank"]
        if isinstance(rank, (bool, np.bool_)) or not isinstance(rank, numbers.Integral):
            raise SchemaError(f"candidate[{index}].rank must be an integer")
        if int(rank) < dims["K"]:
            raise SchemaError(f"candidate[{index}].rank must be >= K={dims['K']}")
        for key in OBJECT_ARRAY_KEYS:
            _require_array(
                candidate[key],
                key=f"candidate[{index}].{key}",
                dtype=row_dtypes[key],
                ndim=len(row_shapes[key]),
                shape=row_shapes[key],
            )


def _copy_window_metadata_and_arrays(window: Mapping[str, Any]) -> Dict[str, Any]:
    result: Dict[str, Any] = {key: window[key].copy() for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS}
    result["slot_ids"] = list(window["slot_ids"])
    result["ego_id"] = window["ego_id"]
    result["track_index_to_predict"] = int(window["track_index_to_predict"])
    return result


def _rebuild(
    window: Mapping[str, Any],
    retained_slots: Sequence[int],
    incoming: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """The one compact+pad path used by no-op, delete, and swap."""
    result: Dict[str, Any] = {}
    for key in OBJECT_ARRAY_KEYS:
        rebuilt = np.zeros_like(window[key])
        for new_slot, old_slot in enumerate(retained_slots):
            rebuilt[new_slot] = window[key][old_slot]
        if incoming is not None:
            rebuilt[len(retained_slots)] = incoming[key]
        result[key] = rebuilt
    for key in WINDOW_ARRAY_KEYS:
        result[key] = window[key].copy()

    retained_ids = [window["slot_ids"][old_slot] for old_slot in retained_slots]
    if incoming is not None:
        retained_ids.append(incoming["candidate_id"])
    result["slot_ids"] = retained_ids + [None] * (len(window["slot_ids"]) - len(retained_ids))
    result["ego_id"] = window["ego_id"]
    result["track_index_to_predict"] = result["slot_ids"].index(window["ego_id"])
    return result


def compact_roundtrip(window: Mapping[str, Any]) -> Dict[str, Any]:
    """Rebuild the unchanged occupied set through the action compaction path."""
    dims = validate_window(window)
    return _rebuild(window, list(range(dims["occupied"])))


def arrays_sha256(state: Mapping[str, Any]) -> str:
    """Canonical SHA256 over every declared output array.

    Field name, dtype string, rank/shape, and C-order bytes are length-framed.
    Non-array metadata (including identities) is intentionally not in this
    array-only digest and remains explicit in the action record.
    """
    validate_window(state)
    digest = hashlib.sha256()
    for key in OBJECT_ARRAY_KEYS + WINDOW_ARRAY_KEYS:
        array = state[key]
        for payload in (
            key.encode("utf-8"),
            array.dtype.str.encode("ascii"),
            repr(tuple(array.shape)).encode("ascii"),
            array.tobytes(order="C"),
        ):
            digest.update(len(payload).to_bytes(8, "big"))
            digest.update(payload)
    return digest.hexdigest()


def _mask_summary(state: Mapping[str, Any]) -> list[Dict[str, Any]]:
    summaries = []
    history_mask = state["obj_trajs_mask"]
    for slot, identity in enumerate(state["slot_ids"]):
        any_valid = bool(history_mask[slot].any())
        summaries.append(
            {
                "slot": slot,
                "slot_id": identity,
                "occupied": identity is not None,
                "history_any_valid": any_valid,
                "history_last_valid": bool(history_mask[slot, -1]),
                "history_all_masked": identity is not None and not any_valid,
            }
        )
    return summaries


def _action_record(
    window: Mapping[str, Any],
    state: Mapping[str, Any],
    action: Action,
    retained_slots: Sequence[int],
) -> Dict[str, Any]:
    mapping = [
        {
            "slot_id": window["slot_ids"][old_slot],
            "old_slot": old_slot,
            "new_slot": new_slot,
        }
        for new_slot, old_slot in enumerate(retained_slots)
    ]
    return {
        "action": {
            "kind": action.kind,
            "remove_id": action.remove_id,
            "incoming_id": action.incoming_id,
        },
        "slot_ids_before": list(window["slot_ids"]),
        "slot_ids_after": list(state["slot_ids"]),
        "retained_slot_mapping": mapping,
        "ego_index_before": int(window["track_index_to_predict"]),
        "ego_index_after": int(state["track_index_to_predict"]),
        "mask_summary_after": _mask_summary(state),
        "output_arrays_sha256": arrays_sha256(state),
    }


def delete_object(window: Mapping[str, Any], remove_id: Hashable) -> ActionOutput:
    dims = validate_window(window)
    occupied_ids = list(window["slot_ids"][: dims["occupied"]])
    if remove_id is None or remove_id not in occupied_ids:
        raise InvalidAction("delete target must be an occupied identity")
    if remove_id == window["ego_id"]:
        raise InvalidAction("ego may not be deleted")
    remove_slot = occupied_ids.index(remove_id)
    retained_slots = [slot for slot in range(dims["occupied"]) if slot != remove_slot]
    state = _rebuild(window, retained_slots)
    action = Action("delete", remove_id, None)
    return ActionOutput(state=state, record=_action_record(window, state, action, retained_slots))


def swap_object(
    window: Mapping[str, Any],
    candidates: Sequence[Mapping[str, Any]],
    remove_id: Hashable,
    incoming_id: Hashable,
) -> ActionOutput:
    validate_candidates(window, candidates)
    dims = validate_window(window)
    occupied_ids = list(window["slot_ids"][: dims["occupied"]])
    if remove_id is None or remove_id not in occupied_ids:
        raise InvalidAction("swap removal target must be an occupied identity")
    if remove_id == window["ego_id"]:
        raise InvalidAction("ego may not be deleted")
    if incoming_id in occupied_ids:
        raise InvalidAction("incoming identity is already present in S0")
    candidate_by_id = {candidate["candidate_id"]: candidate for candidate in candidates}
    if incoming_id not in candidate_by_id:
        raise InvalidAction("incoming identity must be present in the validated candidate pool")
    incoming = candidate_by_id[incoming_id]
    # validate_candidates already enforces rank >= K; keep the action-level
    # condition explicit in case this code is maintained independently.
    if int(incoming["rank"]) < dims["K"]:
        raise InvalidAction("incoming candidate rank must be >= K")

    remove_slot = occupied_ids.index(remove_id)
    retained_slots = [slot for slot in range(dims["occupied"]) if slot != remove_slot]
    state = _rebuild(window, retained_slots, incoming)
    action = Action("swap", remove_id, incoming_id)
    return ActionOutput(state=state, record=_action_record(window, state, action, retained_slots))


def enumerate_actions(
    window: Mapping[str, Any], candidates: Sequence[Mapping[str, Any]] = ()
) -> list[Action]:
    """Enumerate deletes then deletion-major swaps; never reorder identities."""
    validate_candidates(window, candidates)
    dims = validate_window(window)
    removable = [
        identity
        for identity in window["slot_ids"][: dims["occupied"]]
        if identity != window["ego_id"]
    ]
    actions = [Action("delete", identity) for identity in removable]
    actions.extend(
        Action("swap", identity, candidate["candidate_id"])
        for identity in removable
        for candidate in candidates
    )
    return actions


def apply_action(
    window: Mapping[str, Any],
    candidates: Sequence[Mapping[str, Any]],
    action: Action,
) -> ActionOutput:
    if action.kind == "delete":
        if action.incoming_id is not None:
            raise InvalidAction("delete action must not have incoming_id")
        return delete_object(window, action.remove_id)
    if action.kind == "swap":
        if action.incoming_id is None:
            raise InvalidAction("swap action requires incoming_id")
        return swap_object(window, candidates, action.remove_id, action.incoming_id)
    raise InvalidAction(f"unknown action kind {action.kind!r}")

