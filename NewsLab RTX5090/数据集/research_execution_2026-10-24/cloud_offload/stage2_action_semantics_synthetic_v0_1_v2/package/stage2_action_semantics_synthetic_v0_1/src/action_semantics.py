"""Synthetic reference semantics for fixed-slot delete/append swaps.

This module intentionally uses only the Python standard library and a small,
fixed representative schema.  It is not an adapter for any deployed model.
"""

from __future__ import annotations

from dataclasses import dataclass
from numbers import Real
from typing import Any, Iterable, Mapping, Sequence


PAD_ID = "__PAD_SLOT__"


class SemanticError(ValueError):
    """Raised when a slot operation violates the explicit contract."""


def _freeze(value: Any) -> Any:
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    return value


def _thaw(value: Any) -> Any:
    if isinstance(value, tuple):
        return [_thaw(item) for item in value]
    return value


def _require_numeric(value: Any, path: str) -> None:
    if not isinstance(value, Real):
        raise SemanticError(f"{path} must be numeric")


def _shape_3d(value: Sequence[Any], name: str, agents: int) -> tuple[int, int]:
    if len(value) != agents:
        raise SemanticError(f"{name} agent axis is {len(value)}, expected {agents}")
    if agents == 0:
        raise SemanticError("at least one slot is required")
    times: int | None = None
    features: int | None = None
    for a, temporal in enumerate(value):
        if not isinstance(temporal, (list, tuple)):
            raise SemanticError(f"{name}[{a}] must be a sequence")
        if times is None:
            times = len(temporal)
            if times == 0:
                raise SemanticError(f"{name} time axis cannot be empty")
        elif len(temporal) != times:
            raise SemanticError(f"{name} has inconsistent time axis at agent {a}")
        for t, feature_row in enumerate(temporal):
            if not isinstance(feature_row, (list, tuple)):
                raise SemanticError(f"{name}[{a}][{t}] must be a sequence")
            if features is None:
                features = len(feature_row)
                if features == 0:
                    raise SemanticError(f"{name} feature axis cannot be empty")
            elif len(feature_row) != features:
                raise SemanticError(f"{name} has inconsistent feature axis at [{a}][{t}]")
            for f, scalar in enumerate(feature_row):
                _require_numeric(scalar, f"{name}[{a}][{t}][{f}]")
    assert times is not None and features is not None
    return times, features


def _shape_mask(value: Sequence[Any], name: str, agents: int, times: int) -> None:
    if len(value) != agents:
        raise SemanticError(f"{name} agent axis is {len(value)}, expected {agents}")
    for a, row in enumerate(value):
        if not isinstance(row, (list, tuple)) or len(row) != times:
            raise SemanticError(f"{name}[{a}] time axis must be {times}")
        for t, scalar in enumerate(row):
            if not isinstance(scalar, bool):
                raise SemanticError(f"{name}[{a}][{t}] must be bool")


def _shape_static(value: Sequence[Any], agents: int) -> int:
    if len(value) != agents:
        raise SemanticError(f"static agent axis is {len(value)}, expected {agents}")
    features: int | None = None
    for a, row in enumerate(value):
        if not isinstance(row, (list, tuple)):
            raise SemanticError(f"static[{a}] must be a sequence")
        if features is None:
            features = len(row)
            if features == 0:
                raise SemanticError("static feature axis cannot be empty")
        elif len(row) != features:
            raise SemanticError(f"static has inconsistent feature axis at agent {a}")
        for f, scalar in enumerate(row):
            _require_numeric(scalar, f"static[{a}][{f}]")
    assert features is not None
    return features


@dataclass(frozen=True)
class AgentRecord:
    """One occupied agent's values, with no leading slot axis."""

    agent_id: str
    history: tuple[tuple[Real, ...], ...]
    history_mask: tuple[bool, ...]
    future: tuple[tuple[Real, ...], ...]
    future_mask: tuple[bool, ...]
    static: tuple[Real, ...]

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "AgentRecord":
        required = {
            "agent_id",
            "history",
            "history_mask",
            "future",
            "future_mask",
            "static",
        }
        if set(value) != required:
            raise SemanticError(f"agent record keys must be exactly {sorted(required)}")
        return cls(
            agent_id=value["agent_id"],
            history=_freeze(value["history"]),
            history_mask=_freeze(value["history_mask"]),
            future=_freeze(value["future"]),
            future_mask=_freeze(value["future_mask"]),
            static=_freeze(value["static"]),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "agent_id": self.agent_id,
            "history": _thaw(self.history),
            "history_mask": _thaw(self.history_mask),
            "future": _thaw(self.future),
            "future_mask": _thaw(self.future_mask),
            "static": _thaw(self.static),
        }


@dataclass(frozen=True)
class SlotBatch:
    """Fixed K slots with compact occupied prefix and explicit trailing padding."""

    ids: tuple[str, ...]
    occupied: tuple[bool, ...]
    ego_id: str
    history: tuple[tuple[tuple[Real, ...], ...], ...]
    history_mask: tuple[tuple[bool, ...], ...]
    future: tuple[tuple[tuple[Real, ...], ...], ...]
    future_mask: tuple[tuple[bool, ...], ...]
    static: tuple[tuple[Real, ...], ...]

    def __post_init__(self) -> None:
        self.validate()

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "SlotBatch":
        required = {
            "ids",
            "occupied",
            "ego_id",
            "history",
            "history_mask",
            "future",
            "future_mask",
            "static",
        }
        if set(value) != required:
            raise SemanticError(f"batch keys must be exactly {sorted(required)}")
        return cls(
            ids=_freeze(value["ids"]),
            occupied=_freeze(value["occupied"]),
            ego_id=value["ego_id"],
            history=_freeze(value["history"]),
            history_mask=_freeze(value["history_mask"]),
            future=_freeze(value["future"]),
            future_mask=_freeze(value["future_mask"]),
            static=_freeze(value["static"]),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "ids": _thaw(self.ids),
            "occupied": _thaw(self.occupied),
            "ego_id": self.ego_id,
            "history": _thaw(self.history),
            "history_mask": _thaw(self.history_mask),
            "future": _thaw(self.future),
            "future_mask": _thaw(self.future_mask),
            "static": _thaw(self.static),
        }

    @property
    def slot_count(self) -> int:
        return len(self.ids)

    @property
    def active_count(self) -> int:
        return sum(self.occupied)

    @property
    def ego_index(self) -> int:
        return self.ids.index(self.ego_id)

    @property
    def shape(self) -> tuple[int, int, int, int, int]:
        """Return H, history features, T, future features, static features."""
        return (
            len(self.history[0]),
            len(self.history[0][0]),
            len(self.future[0]),
            len(self.future[0][0]),
            len(self.static[0]),
        )

    def validate(self) -> None:
        k = len(self.ids)
        if k == 0:
            raise SemanticError("at least one slot is required")
        if len(self.occupied) != k:
            raise SemanticError("occupied length must equal slot count")
        if any(not isinstance(flag, bool) for flag in self.occupied):
            raise SemanticError("occupied entries must be bool")
        if not isinstance(self.ego_id, str) or self.ego_id == PAD_ID:
            raise SemanticError("ego_id must be a non-padding string")

        seen_padding = False
        active_ids: list[str] = []
        for index, (agent_id, is_occupied) in enumerate(zip(self.ids, self.occupied)):
            if not isinstance(agent_id, str):
                raise SemanticError(f"ids[{index}] must be a string")
            if is_occupied:
                if seen_padding:
                    raise SemanticError("occupied slots must be a compact prefix")
                if agent_id == PAD_ID:
                    raise SemanticError("occupied slot cannot use PAD_ID")
                active_ids.append(agent_id)
            else:
                seen_padding = True
                if agent_id != PAD_ID:
                    raise SemanticError("unoccupied slot must use PAD_ID")
        if len(active_ids) != len(set(active_ids)):
            raise SemanticError("occupied agent IDs must be unique")
        if active_ids.count(self.ego_id) != 1:
            raise SemanticError("ego_id must occur exactly once in occupied slots")

        h, _ = _shape_3d(self.history, "history", k)
        t, _ = _shape_3d(self.future, "future", k)
        _shape_mask(self.history_mask, "history_mask", k, h)
        _shape_mask(self.future_mask, "future_mask", k, t)
        _shape_static(self.static, k)

        for index, is_occupied in enumerate(self.occupied):
            if not is_occupied:
                numeric_values: Iterable[Real] = (
                    scalar
                    for group in (self.history[index], self.future[index])
                    for row in group
                    for scalar in row
                )
                if any(value != 0 for value in numeric_values) or any(
                    value != 0 for value in self.static[index]
                ):
                    raise SemanticError("padding numeric values must be zero")
                if any(self.history_mask[index]) or any(self.future_mask[index]):
                    raise SemanticError("padding masks must be all false")

    def records(self) -> tuple[AgentRecord, ...]:
        return tuple(
            AgentRecord(
                agent_id=self.ids[index],
                history=self.history[index],
                history_mask=self.history_mask[index],
                future=self.future[index],
                future_mask=self.future_mask[index],
                static=self.static[index],
            )
            for index in range(self.active_count)
        )

    def record(self, agent_id: str) -> AgentRecord:
        if agent_id not in self.ids[: self.active_count]:
            raise SemanticError(f"agent {agent_id!r} is not occupied")
        return self.records()[self.ids.index(agent_id)]


def _validate_record_shape(record: AgentRecord, shape: tuple[int, int, int, int, int]) -> None:
    if not isinstance(record.agent_id, str) or record.agent_id == PAD_ID:
        raise SemanticError("incoming agent_id must be a non-padding string")
    h, hf, t, tf, sf = shape
    if len(record.history) != h or any(len(row) != hf for row in record.history):
        raise SemanticError(f"incoming history shape must be [{h},{hf}]")
    if len(record.history_mask) != h or any(not isinstance(v, bool) for v in record.history_mask):
        raise SemanticError(f"incoming history_mask shape/type must be [{h}] bool")
    if len(record.future) != t or any(len(row) != tf for row in record.future):
        raise SemanticError(f"incoming future shape must be [{t},{tf}]")
    if len(record.future_mask) != t or any(not isinstance(v, bool) for v in record.future_mask):
        raise SemanticError(f"incoming future_mask shape/type must be [{t}] bool")
    if len(record.static) != sf:
        raise SemanticError(f"incoming static shape must be [{sf}]")
    for name, rows in (("history", record.history), ("future", record.future)):
        for row_index, row in enumerate(rows):
            for feature_index, value in enumerate(row):
                _require_numeric(value, f"incoming {name}[{row_index}][{feature_index}]")
    for feature_index, value in enumerate(record.static):
        _require_numeric(value, f"incoming static[{feature_index}]")


def _padding_record(shape: tuple[int, int, int, int, int]) -> AgentRecord:
    h, hf, t, tf, sf = shape
    return AgentRecord(
        agent_id=PAD_ID,
        history=tuple(tuple(0 for _ in range(hf)) for _ in range(h)),
        history_mask=tuple(False for _ in range(h)),
        future=tuple(tuple(0 for _ in range(tf)) for _ in range(t)),
        future_mask=tuple(False for _ in range(t)),
        static=tuple(0 for _ in range(sf)),
    )


def _pack(
    records: Sequence[AgentRecord],
    slot_count: int,
    ego_id: str,
    shape: tuple[int, int, int, int, int],
) -> SlotBatch:
    if len(records) > slot_count:
        raise SemanticError("record count exceeds slot count")
    for record in records:
        _validate_record_shape(record, shape)
    padded = list(records) + [_padding_record(shape) for _ in range(slot_count - len(records))]
    return SlotBatch(
        ids=tuple(record.agent_id for record in padded),
        occupied=tuple(index < len(records) for index in range(slot_count)),
        ego_id=ego_id,
        history=tuple(record.history for record in padded),
        history_mask=tuple(record.history_mask for record in padded),
        future=tuple(record.future for record in padded),
        future_mask=tuple(record.future_mask for record in padded),
        static=tuple(record.static for record in padded),
    )


def no_op_roundtrip(batch: SlotBatch) -> SlotBatch:
    """Serialize and reconstruct without semantic change."""
    return SlotBatch.from_dict(batch.to_dict())


def delete_outgoing(batch: SlotBatch, outgoing_id: str) -> SlotBatch:
    """Delete a non-ego occupied member, compact, and pad the trailing slot."""
    if outgoing_id == PAD_ID:
        raise SemanticError("padding cannot be selected as outgoing")
    if outgoing_id == batch.ego_id:
        raise SemanticError("ego cannot be deleted")
    if outgoing_id not in batch.ids[: batch.active_count]:
        raise SemanticError(f"outgoing agent {outgoing_id!r} is not occupied")
    kept = [record for record in batch.records() if record.agent_id != outgoing_id]
    return _pack(kept, batch.slot_count, batch.ego_id, batch.shape)


def append_external(batch: SlotBatch, incoming: AgentRecord) -> SlotBatch:
    """Append a new external member at the last occupied position."""
    _validate_record_shape(incoming, batch.shape)
    if batch.active_count >= batch.slot_count:
        raise SemanticError("no free slot is available for append")
    if incoming.agent_id in batch.ids[: batch.active_count]:
        raise SemanticError("incoming agent must be external to current membership")
    records = list(batch.records())
    records.append(incoming)
    return _pack(records, batch.slot_count, batch.ego_id, batch.shape)


def single_swap(batch: SlotBatch, outgoing_id: str, incoming: AgentRecord) -> SlotBatch:
    """Remove outgoing, compact, then append external incoming without sorting."""
    # Externality is evaluated against S0, before outgoing is removed.
    if incoming.agent_id in batch.ids[: batch.active_count]:
        raise SemanticError("incoming agent must be external to S0")
    after_delete = delete_outgoing(batch, outgoing_id)
    return append_external(after_delete, incoming)


def registered_truncation_swap(
    population: SlotBatch,
    slot_count: int,
    outgoing_id: str,
    incoming_id: str,
) -> SlotBatch:
    """Apply the registered one-swap to an active population with N > K.

    S0 is the first K population records.  The incoming record must be in the
    active population after that prefix.  N <= K is deliberately illegal for
    this registered operation; padded primitive transformations remain usable.
    """
    n = population.active_count
    if slot_count <= 0:
        raise SemanticError("slot_count must be positive")
    if n <= slot_count:
        raise SemanticError("registered one-swap requires truncation with active N > K")
    if population.active_count != population.slot_count:
        raise SemanticError("registered population must contain no padding")
    initial_records = population.records()[:slot_count]
    initial_ids = tuple(record.agent_id for record in initial_records)
    if population.ego_id not in initial_ids:
        raise SemanticError("protected ego must be present in initial S0")
    if incoming_id in initial_ids:
        raise SemanticError("registered incoming must be external to S0")
    external_ids = tuple(record.agent_id for record in population.records()[slot_count:])
    if incoming_id not in external_ids:
        raise SemanticError("registered incoming must identify an active external population member")
    initial = _pack(initial_records, slot_count, population.ego_id, population.shape)
    return single_swap(initial, outgoing_id, population.record(incoming_id))

