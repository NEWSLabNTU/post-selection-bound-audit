"""Local B4 role allocation (proposal only; never freezes roles or unlocks B)."""

from .role_allocation import (  # noqa: F401
    AllocationError,
    allocate,
    allocation_key,
    anchor_timestamps,
    build_manifests,
    canonical_vehicle_day,
    day_targets,
    summarize,
)
