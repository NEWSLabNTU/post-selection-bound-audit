"""Temporary synthetic D0/A hierarchy and explicit K control bindings."""
import copy
import json

import numpy as np

from formal_data_boundary_v3 import canonical, digest
from formal_k_boundary_v2 import K_FILES, K_ITEM
from test_training_fixtures_v2 import HANDOFF, TOOLS, TrainingFixture, input_rows


def nested_rows(parent, repeats):
    rows = input_rows(parent, 4 * 2 * 2 * repeats)
    for i, row in enumerate(rows):
        e, m, n, rep = i // (4 * repeats), (i // (2 * repeats)) % 2, (i // repeats) % 2, i % repeats
        agents = np.asarray(row["agents"])
        agents[0, :, 0] = 100 * e + (i % (4 * repeats)) * .001
        agents[1, :, 0] = 100 * n + rep * .001
        matrix = np.asarray(row["matrix"])
        matrix[:, :, 0] = 100 * m + (n * repeats + rep) * .001
        row["agents"], row["matrix"] = agents.tolist(), matrix.tolist()
    return rows


class KFixture(TrainingFixture):
    def __init__(self, root):
        super().__init__(root)
        self.request.pop("training")
        self.request.pop("training_code_sha256")
        self.request.pop("model_sources")
        self.request["K_code_sha256"] = {name: digest((TOOLS / name).read_bytes()) for name in K_FILES}
        source = HANDOFF / "implementation/s2_observations/interface_observations.py"
        self.request["feature_source"] = {"path": str(source), "sha256": digest(source.read_bytes())}
        self.request["data_artifacts"] = {}
        for role, repeats in (("D0", 5), ("A", 1)):
            rows = nested_rows(self.names[role], repeats)
            value = {"schema": "skillformer_formal_inputs_v3", "role": role,
                     "freeze_sha256": self.hashes["freeze"], "control_sha256": {},
                     "sampling_rule": "nearest_grid_v3", "records": rows,
                     "future_validity": "UNCHECKED_A_INPUT_ONLY" if role == "A" else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED"}
            path = root / (role + "_K_inputs.json")
            path.write_bytes(canonical(value))
            self.request["data_artifacts"][role] = {"inputs": {"path": str(path),
                "sha256": digest(path.read_bytes()), "parent_logs": [self.names[role]]}}
        self.prereg["unresolved"][K_ITEM] = {"status": "RULE_REGISTERED_VALUES_PENDING_EVIDENCE",
            "decision": {"candidates": {"K_E": [4, 6, 8, 12, 16], "K_M": [2, 3, 4], "K_N": [2, 3]}, "n_min": 30}}
        self.decision = (HANDOFF / "runs/SF-OBS-BOUNDARY-20261026-v1/g1/K_INTERPRETATION_USER_DECISION_20261029.json").read_bytes()
        self.auth.update(purpose="D0_A_INPUT_ONLY_K", roles=["D0", "A"], K_tool_sha256=self.request["K_code_sha256"])

    def controls(self):
        data = copy.deepcopy(self.data)
        data.update(request=canonical(self.request), preregistration=canonical(self.prereg), decision=self.decision)
        hashes = {key: digest(value) for key, value in data.items()}
        auth = dict(self.auth, request_sha256=hashes["request"], preregistration_sha256=hashes["preregistration"],
                    decision_sha256=hashes["decision"],
                    control_sha256={key: hashes[key] for key in ("freeze", "parents", "contract")})
        data["policy"] = canonical({"role_freeze": {"sha256": hashes["freeze"]}, "input_only_K": auth})
        hashes["policy"] = digest(data["policy"])
        return data, hashes

    def entries(self):
        data, hashes = self.controls()
        entries, extras = {}, {}
        for key, value in data.items():
            path = self.root / (key + ".control.json"); path.write_bytes(value)
            target = extras if key in {"preregistration", "decision"} else entries
            target[key] = (path, hashes[key])
        return entries, extras
