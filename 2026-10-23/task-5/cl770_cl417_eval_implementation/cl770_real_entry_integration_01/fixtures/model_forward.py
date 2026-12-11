"""Generated CPU forward boundary. Native weights and AutoBot are site premises."""
import numpy as np

from amendment01.common import digest, load, require


class ForwardFixture:
    def __init__(self, candidate, checkpoint):
        marker = load(checkpoint)
        require(marker["schema"] == "generated-forward-fixture-v1"
                and marker["native_run_id"] == candidate["native_run_id"]
                and digest(checkpoint) == candidate["checkpoint_sha256"], "generated forward binding differs")

    def forward(self, obj, mask, maps, map_mask, track_index):
        require(bool(np.all(track_index == 0)), "native target index differs")
        base = maps[:, 0, 0, 0].astype(np.float64)
        neighbours = obj[:, 1:, -1, 0].astype(np.float64) * mask[:, 1:, -1]
        centre = base + np.sum(neighbours, axis=1)
        traj = np.zeros((len(centre), 6, 60, 5), dtype=np.float32)
        traj[:, :, :, 0] = (centre[:, None] + .0005 * np.arange(6)[None, :])[:, :, None]
        probs = np.full((len(centre), 6), .05, dtype=np.float32)
        probs[:, 2] = .75
        return traj, probs
