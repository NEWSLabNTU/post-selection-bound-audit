"""Input-only S2 observation adapters and engineering grouping model."""

from .interface_observations import (
    ObservationError,
    assign_nested_cells,
    erase_channels,
    fit_nested_cells,
    observation_features,
)
from .wayformer_adapter import encode_with_observation_level

__all__ = [
    "ObservationError", "assign_nested_cells", "erase_channels", "fit_nested_cells", "observation_features",
    "encode_with_observation_level",
]
