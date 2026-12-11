"""Synthetic R05 controls, reusing immutable R03/R06 fixtures only."""
import json

from formal_data_boundary_v3 import canonical, digest
from formal_calibration_run_v1 import CALIBRATION_FILE, K_ITEM
from test_training_fixtures_v2 import TOOLS, TrainingFixture


class CalibrationFixture(TrainingFixture):
    def __init__(self, root):
        super().__init__(root)
        self.request.update(calibration_stage="codec-1", not_confirmatory=True,
                            calibration_code_sha256={CALIBRATION_FILE: digest((TOOLS / CALIBRATION_FILE).read_bytes())})
        self.auth.update(purpose="A4_calibration_only",
                         calibration_tool_sha256=self.request["calibration_code_sha256"])
        self.prereg["unresolved"][K_ITEM] = {
            "status": "FROZEN", "value": {"K_E": 4, "K_M": 2, "K_N": 2, "n_min": 30},
            "basis": "Synthetic user-approved freeze", "frozen_by": "synthetic decision",
            "evidence": [{"path": "synthetic-K-decision.json", "sha256": "f" * 64}]}

    def controls(self):
        data, hashes = super().controls()
        policy = json.loads(data["policy"])
        policy["calibration_pilot"] = policy.pop("formal_training")
        data["policy"] = canonical(policy)
        hashes["policy"] = digest(data["policy"])
        return data, hashes

    def s6(self, stage):
        self.request.update(calibration_stage=stage, updates_are_provisional=True)
        self.request["training"] = dict(kind="s6", q="full", seed=1001, learning_rate=3e-4,
                                        head="raw_waypoint" if stage == "raw" else "output_only_frozen_D",
                                        codec_id="codec-1", updates=20, device="cpu", resume=False,
                                        shared_resource_timing=False)
        if stage == "output_only":
            self.request["codec"] = {"sha256": "b" * 64}
