"""S6 controlled q-by-head training utilities."""

from .interface_training import (
    HEADS,
    Q_LEVELS,
    InterfaceDiagnosticModel,
    NativeRawWaypointHead,
    NativeVAECodec,
    TrainingSpec,
    compute_losses,
    record_weighted_metrics,
    set_reproducible_seed,
)
from .run_control import RunController, expand_paired_grid

__all__ = [
    "HEADS",
    "Q_LEVELS",
    "InterfaceDiagnosticModel",
    "NativeRawWaypointHead",
    "NativeVAECodec",
    "RunController",
    "TrainingSpec",
    "compute_losses",
    "expand_paired_grid",
    "record_weighted_metrics",
    "set_reproducible_seed",
]
