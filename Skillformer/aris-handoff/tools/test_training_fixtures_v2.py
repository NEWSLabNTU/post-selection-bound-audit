"""Synthetic R06 controls/artifacts; temporary data only, captured code sources."""
import copy
import json
from pathlib import Path

import numpy as np

import formal_data_boundary_v3 as boundary
from formal_training_boundary_v2 import TRAINING_FILES
from test_formal_data_v3 import Fixture

TOOLS = Path(__file__).resolve().parent
HANDOFF = TOOLS.parent


def source_entries():
    paths = {"utils": HANDOFF / "audit/source-text/current-wayformer-utils.py",
             "fourier": HANDOFF / "audit/source-text/batch1_approved_source/Wayformer/fourier_embedding.py",
             "state": HANDOFF / "audit/source-text/batch1_approved_source/Wayformer/state_attention_encoder.py",
             "codec": HANDOFF / "runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/scan/exports/train_VAE.py"}
    return {key: {"path": str(path), "sha256": boundary.digest(path.read_bytes())} for key, path in paths.items()}


def input_rows(parent, count=2):
    rows = []
    for i in range(count):
        anchor = 3000000 + i * 5000000
        agents = np.zeros((2, 20, 9), dtype=np.float32)
        agents[0, :, 0] = np.arange(20) * 0.1
        agents[1, :, 0] = 1
        rows.append({"record_id": boundary.digest(boundary.canonical({"parent_log": parent, "anchor_timestamp_us": anchor})),
                     "parent_log": parent, "anchor_timestamp_us": anchor, "anchor_pose_timestamp_us": anchor,
                     "agents": agents.tolist(), "matrix": np.zeros((1, 20, 32)).tolist(),
                     "agent_valid_mask": np.ones((2, 20), dtype=bool).tolist(),
                     "map_valid_mask": np.ones((1, 20), dtype=bool).tolist(), "ego_global_pose": [0, 0, 0],
                     "history_lidar_timestamps_us": [anchor + k * 100000 for k in range(-20, 0)],
                     "history_pose_timestamps_us": [anchor + k * 100000 for k in range(-20, 0)]})
    return sorted(rows, key=lambda row: row["record_id"])


class TrainingFixture:
    def __init__(self, root):
        self.root = root
        initial = Fixture(root, "D0")
        self.names = initial.names
        self.data, self.hashes = boundary.load_controls(initial.write())
        self.prereg = {"contract_id": boundary.CONTRACT,
                       "locked_core": {"horizon_steps": 30, "horizon_seconds": 3, "output_xy": 2, "latent_dim": 8,
                                       "q": ["full", "ego_map", "ego_only"],
                                       "heads": ["raw_waypoint", "output_only_frozen_D", "joint_original"]},
                       "unresolved": {
                           "effective_agent_budget_and_masks": {"decision": {"NUM_AGENTS": "19 plus ego",
                               "LANE_NUM": 60, "ROUTE_LANES_NUM": 10, "CROSSWALKS_NUM": 5}},
                           "seed_list": {"decision": {"seeds": [1001, 1002, 1003]}},
                           "smoothl1_beta_and_reduction": {"decision": {"beta_m": 1.0, "reduction": "mean"}},
                           "joint_lambda_and_use_z_norm_grid": {"decision": {"lambda_traj": 2.0, "use_z_norm": [False]}}
                       }}
        self.prereg["unresolved"]["training_updates_optimizer_scheduler_precision"] = {
            "decision": {"optimizer": "AdamW weight_decay 1e-4 eps 1e-4",
                         "scheduler": "OneCycleLR with max_lr equal to the grid learning rate",
                         "gradient_clip": 5.0, "precision": "fp32", "batch_size": 32}}
        self.prereg["unresolved"]["codec_training_and_selection_provenance"] = {
            "decision": {"seeds": {"codec-1": 1},
                         "optimizer": "Adam lr 1e-3, batch 128, at most 400 epochs",
                         "loss": "10 x reconstruction MSE + 3 x anchor MSE (mu[:2] to physical features) + 0.2 x Jacobian regularizer + 0.01 x KL"}}
        self.old = {"assets": [{"sha256": "a" * 64, "kind": "historical_checkpoint"}]}
        self.output = root / "trained"
        self.request = {"contract_id": boundary.CONTRACT, "allocation_id": "run03", "output_dir": str(self.output),
                        "attempt_id": "synthetic-codec-attempt-1",
                        "code_sha256": {name: boundary.digest((TOOLS / name).read_bytes()) for name in boundary.CODE_FILES},
                        "training_code_sha256": {name: boundary.digest((TOOLS / name).read_bytes()) for name in TRAINING_FILES},
                        "training": {"kind": "codec-1", "seed": 1, "epochs": 1, "device": "cpu", "resume": False,
                                     "shared_resource_timing": False},
                        "model_sources": source_entries(), "limits": {"seconds": 120, "output_bytes": 10000000},
                        "data_artifacts": {}}
        for role in ("D0", "V0"):
            rows = input_rows(self.names[role])
            inputs = {"schema": "skillformer_formal_inputs_v3", "role": role, "freeze_sha256": self.hashes["freeze"],
                      "control_sha256": {}, "sampling_rule": "nearest_grid_v3",
                      "future_validity": "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED", "records": rows}
            target_rows = []
            for i, row in enumerate(rows):
                times = [row["anchor_timestamp_us"] + k * 100000 for k in range(1, 31)]
                xy = np.zeros((30, 2)); xy[:, 0] = np.arange(30) * (i + 1) / 30
                target_rows.append({"record_id": row["record_id"], "xy": xy.tolist(),
                                    "pose_timestamps_us": times, "lidar_timestamps_us": times})
            targets = {"schema": "skillformer_formal_targets_v3", "role": role,
                       "freeze_sha256": self.hashes["freeze"], "sampling_rule": "nearest_grid_v3",
                       "records": target_rows}
            self.request["data_artifacts"][role] = {}
            for kind, bundle in (("inputs", inputs), ("targets", targets)):
                path = root / (role + "_" + kind + ".json")
                path.write_bytes(boundary.canonical(bundle))
                self.request["data_artifacts"][role][kind] = {
                    "path": str(path), "sha256": boundary.digest(path.read_bytes()),
                    "parent_logs": [self.names[role]]}
        self.auth = {"authorized": True, "purpose": "formal_D0_V0_training", "device": "cpu",
                     "expires_at": "2050-01-01T00:00:00+00:00", "roles": ["D0", "V0"],
                     "limits": self.request["limits"], "tool_sha256": self.request["code_sha256"],
                     "training_tool_sha256": self.request["training_code_sha256"]}

    def controls(self):
        data = copy.deepcopy(self.data)
        data.update(request=boundary.canonical(self.request), preregistration=boundary.canonical(self.prereg),
                    old_assets=boundary.canonical(self.old))
        hashes = {key: boundary.digest(value) for key, value in data.items()}
        auth = copy.deepcopy(self.auth)
        auth.update(request_sha256=hashes["request"], preregistration_sha256=hashes["preregistration"],
                    old_assets_sha256=hashes["old_assets"],
                    control_sha256={key: hashes[key] for key in ("freeze", "parents", "contract")})
        data["policy"] = boundary.canonical({"role_freeze": {"sha256": hashes["freeze"]}, "formal_training": auth})
        hashes["policy"] = boundary.digest(data["policy"])
        return data, hashes

    def entries(self):
        data, hashes = self.controls()
        entries, extra = {}, {}
        for key, value in data.items():
            path = self.root / (key + ".control.json")
            path.write_bytes(value)
            target = extra if key in {"preregistration", "old_assets"} else entries
            target[key] = (path, hashes[key])
        return entries, extra
