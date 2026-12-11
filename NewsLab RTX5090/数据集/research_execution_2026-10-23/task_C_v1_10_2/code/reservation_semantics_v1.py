#!/usr/bin/env python3
"""Versioned, shared logical-limit to ledger-reservation sizing.

All values are integer bytes.  Callers give a *logical upper bound* once.  The
returned reservation is the 4 KiB-rounded logical bound plus one 64 KiB
artifact safety margin.  A returned reservation must never be passed back to
this function or to a writer API as though it were a logical byte count.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


RESERVATION_SIZING_VERSION = "task-c-logical-reservation-v1"
DEFAULT_ALLOCATION_QUANTUM_BYTES = 4_096
DEFAULT_ARTIFACT_MARGIN_BYTES = 65_536


class ReservationSemanticsError(ValueError):
    """The caller mixed byte domains or supplied invalid sizing parameters."""


def _plain_integer_bytes(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ReservationSemanticsError(f"{label} must be an integer byte count")
    return value


@dataclass(frozen=True)
class ReservationSizing:
    """Distinct logical and reserved byte domains for one artifact."""

    version: str
    logical_limit_bytes: int
    allocation_quantum_bytes: int
    rounded_logical_limit_bytes: int
    artifact_margin_bytes: int
    reservation_bytes: int

    def as_dict(self) -> dict[str, int | str]:
        return asdict(self)


def reservation_for_logical_limit(
    *,
    logical_limit_bytes: int,
    allocation_quantum_bytes: int = DEFAULT_ALLOCATION_QUANTUM_BYTES,
    artifact_margin_bytes: int = DEFAULT_ARTIFACT_MARGIN_BYTES,
) -> ReservationSizing:
    """Return ``ceil(logical/quantum)*quantum + margin`` exactly once.

    The keyword-only argument and structured return make the two byte domains
    explicit.  ``logical_limit_bytes`` may be zero but must not be negative.
    ``ReservationSizing`` is deliberately rejected as input, preventing direct
    recursive application of the margin in shared Python call chains.
    """
    if isinstance(logical_limit_bytes, ReservationSizing):
        raise ReservationSemanticsError(
            "reservation sizing cannot be reused as a logical byte limit"
        )
    logical = _plain_integer_bytes(logical_limit_bytes, "logical_limit_bytes")
    quantum = _plain_integer_bytes(allocation_quantum_bytes, "allocation_quantum_bytes")
    margin = _plain_integer_bytes(artifact_margin_bytes, "artifact_margin_bytes")
    if logical < 0:
        raise ReservationSemanticsError("logical_limit_bytes must be nonnegative")
    if quantum <= 0:
        raise ReservationSemanticsError("allocation_quantum_bytes must be positive")
    if margin < 0:
        raise ReservationSemanticsError("artifact_margin_bytes must be nonnegative")
    rounded = ((logical + quantum - 1) // quantum) * quantum
    reserved = rounded + margin
    return ReservationSizing(
        version=RESERVATION_SIZING_VERSION,
        logical_limit_bytes=logical,
        allocation_quantum_bytes=quantum,
        rounded_logical_limit_bytes=rounded,
        artifact_margin_bytes=margin,
        reservation_bytes=reserved,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logical-limit-bytes", type=int, required=True)
    parser.add_argument(
        "--allocation-quantum-bytes", type=int, default=DEFAULT_ALLOCATION_QUANTUM_BYTES
    )
    parser.add_argument(
        "--artifact-margin-bytes", type=int, default=DEFAULT_ARTIFACT_MARGIN_BYTES
    )
    args = parser.parse_args()
    sizing = reservation_for_logical_limit(
        logical_limit_bytes=args.logical_limit_bytes,
        allocation_quantum_bytes=args.allocation_quantum_bytes,
        artifact_margin_bytes=args.artifact_margin_bytes,
    )
    print(json.dumps(sizing.as_dict(), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
