from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import torch
from torch import nn

from .interface_training import (
    HEADS,
    S6_PREREGISTRATION_ITEMS,
    Q_LEVELS,
    InterfaceDiagnosticModel,
    NativeVAECodec,
    TrainingContractError,
    TrainingSpec,
    compute_losses,
    record_weighted_metrics,
    set_reproducible_seed,
)
from .run_control import RunController, expand_paired_grid
from .native_engineering_sanity import load_authorized_timeout


class TinyVAE(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Linear(6, 2)
        self.decoder = nn.Linear(2, 6)

    def encode(self, trajectory):
        mean = self.encoder(trajectory.reshape(trajectory.shape[0], -1))
        return mean, torch.zeros_like(mean)

    def decode(self, latent):
        return self.decoder(latent).reshape(latent.shape[0], 3, 2)


class TinyEncoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.scale = nn.Parameter(torch.tensor(1.0))


class TinyHead(nn.Module):
    def __init__(self, output: int):
        super().__init__()
        self.linear = nn.Linear(4, output)

    def forward(self, memory, memory_mask=None):
        return self.linear(memory.mean(dim=1))


class TinyRawHead(TinyHead):
    def forward(self, memory, memory_mask=None):
        return super().forward(memory, memory_mask).reshape(memory.shape[0], 3, 2)


def observation_encoder(encoder, agents, matrix, device, *, q, agent_valid_masks, map_valid_masks):
    q_value = {"full": 3.0, "ego_map": 2.0, "ego_only": 1.0}[q]
    memory = torch.full((len(agents), 2, 4), q_value, device=device) * encoder.scale
    return memory, torch.zeros((len(agents), 2), dtype=torch.bool, device=device)


def mapping(offset=0.0):
    return {
        "agents": np.zeros((1, 2, 9), dtype=np.float32),
        "matrix": np.zeros((1, 2, 32), dtype=np.float32),
        "agent_valid_mask": np.ones((1, 2), dtype=bool),
        "map_valid_mask": np.ones((1, 2), dtype=bool),
        "labels": np.full((3, 2), offset, dtype=np.float32),
    }


def spec(tmp: str, q="full", head="raw_waypoint"):
    return TrainingSpec(
        contract_id="SF-OBS-BOUNDARY-20261026-v1",
        mode="engineering",
        q=q,
        head=head,
        seed=7,
        codec_id="engineering-codec",
        trial="smoke",
        output_dir=tmp,
        max_updates=2,
    )


class S6Tests(unittest.TestCase):
    def test_all_nine_q_head_pairs_train_and_keep_codec_frozen(self):
        for q in Q_LEVELS:
            for head in HEADS:
                with self.subTest(q=q, head=head):
                    vae = TinyVAE()
                    model = InterfaceDiagnosticModel(
                        spec=spec("unused", q=q, head=head),
                        scene_encoder=TinyEncoder(),
                        observation_encoder=observation_encoder,
                        latent_head=None if head == "raw_waypoint" else TinyHead(2),
                        raw_head=TinyRawHead(6) if head == "raw_waypoint" else None,
                        codec=None if head == "raw_waypoint" else NativeVAECodec(vae),
                    )
                    before = {name: value.detach().clone() for name, value in vae.state_dict().items()}
                    output = model([mapping(0.5), mapping(1.0)], torch.device("cpu"))
                    output["loss"].backward()
                    self.assertTrue(torch.isfinite(output["loss"]))
                    self.assertTrue(any(p.grad is not None for p in model.scene_encoder.parameters()))
                    if head != "raw_waypoint":
                        self.assertTrue(all(p.grad is None and not p.requires_grad for p in vae.parameters()))
                    state_keys = tuple(model.state_dict())
                    if head == "raw_waypoint":
                        self.assertFalse(any(key.startswith("latent_head.") or key.startswith("codec.") for key in state_keys))
                    else:
                        self.assertFalse(any(key.startswith("raw_head.") for key in state_keys))
                    self.assertTrue(all(torch.equal(before[n], v) for n, v in vae.state_dict().items()))

    def test_main_arm_losses_are_identical_for_identical_predictions(self):
        prediction = torch.tensor([[[0.0, 2.0]]])
        target = torch.zeros_like(prediction)
        values = []
        for head in ("output_only_frozen_D", "raw_waypoint"):
            values.append(
                compute_losses(
                    head=head,
                    prediction=prediction,
                    target=target,
                    latent=None,
                    latent_target=None,
                    beta=0.5,
                    reduction="mean",
                    joint_lambda=2.0,
                    use_z_norm=False,
                )["loss"]
            )
        self.assertTrue(torch.equal(values[0], values[1]))

    def test_joint_loss_is_latent_plus_lambda_trajectory(self):
        result = compute_losses(
            head="joint_original",
            prediction=torch.ones((1, 1, 2)),
            target=torch.zeros((1, 1, 2)),
            latent=torch.ones((1, 2)),
            latent_target=torch.zeros((1, 2)),
            beta=1.0,
            reduction="mean",
            joint_lambda=2.0,
            use_z_norm=False,
        )
        self.assertAlmostEqual(result["loss"].item(), 2.0)

    def test_metrics_are_record_weighted(self):
        prediction = torch.tensor([[[1.0, 0.0]], [[3.0, 0.0]]])
        metrics = record_weighted_metrics(prediction, torch.zeros_like(prediction))
        self.assertEqual(metrics["record_count"], 2)
        self.assertEqual(metrics["ade_sum"], 4.0)
        self.assertEqual(metrics["ade"], 2.0)

    def test_roles_and_resume_fail_closed(self):
        bad_role = {**spec("unused").as_dict(), "selection_role": "B"}
        with self.assertRaises(TrainingContractError):
            TrainingSpec(**bad_role).validate()
        bad_resume = {**spec("unused").as_dict(), "resume": True}
        with self.assertRaises(TrainingContractError):
            TrainingSpec(**bad_resume).validate()

    def test_seed_is_repeatable(self):
        set_reproducible_seed(11)
        first = (random_value := torch.rand(3), np.random.rand(3))
        set_reproducible_seed(11)
        second = (torch.rand(3), np.random.rand(3))
        self.assertTrue(torch.equal(first[0], second[0]))
        self.assertTrue(np.array_equal(first[1], second[1]))

    def test_grid_reuses_raw_without_inflating_physical_jobs(self):
        grid = expand_paired_grid(seeds=[1], codec_ids=["c1", "c2"], trials=["t1"])
        self.assertEqual(len(grid["physical_jobs"]), 15)
        self.assertEqual(len(grid["raw_codec_aliases"]), 6)
        self.assertEqual(sum(j["head"] == "raw_waypoint" for j in grid["physical_jobs"]), 3)

    def test_run_controller_selects_only_by_record_weighted_v0_ade(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = str(Path(directory) / "job")
            controller = RunController(spec(root))
            controller.start()
            model = nn.Linear(1, 1)
            optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
            self.assertTrue(controller.consider_checkpoint(step=1, v0_metrics={"role": "V0", "record_count": 2, "ade_sum": 4.0}, model=model, optimizer=optimizer))
            self.assertFalse(controller.consider_checkpoint(step=2, v0_metrics={"role": "V0", "record_count": 1, "ade_sum": 3.0}, model=model, optimizer=optimizer))
            self.assertTrue(controller.consider_checkpoint(step=3, v0_metrics={"role": "V0", "record_count": 4, "ade_sum": 4.0}, model=model, optimizer=optimizer))
            controller.note_update()
            result = controller.finish()
            self.assertEqual(result["best_step"], 3)
            self.assertTrue((Path(root) / "effective_config.json").exists())
            self.assertTrue((Path(root) / "best_checkpoint.pt").exists())

    def test_existing_output_dir_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            with self.assertRaises(TrainingContractError):
                RunController(spec(directory)).start()

    def test_failure_status_replaces_running(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = str(Path(directory) / "job")
            controller = RunController(spec(root))
            controller.start()
            controller.fail(RuntimeError("deliberate"))
            status = (Path(root) / "status.json").read_text(encoding="utf-8")
            self.assertIn('"status": "FAILED"', status)
            self.assertIn("deliberate", status)

    def test_timeout_cannot_exceed_execution_policy(self):
        policy = Path.cwd() / "s6-test-policy.json"
        try:
            policy.write_text('{"local_pilot":{"per_process_timeout_seconds":300}}', encoding="utf-8")
            self.assertEqual(load_authorized_timeout(policy, 300), 300)
            with self.assertRaises(RuntimeError):
                load_authorized_timeout(policy, 301)
        finally:
            policy.unlink(missing_ok=True)


class FormalGateTests(unittest.TestCase):
    registered = {
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "unresolved": {item: {"status": "FROZEN"} for item in S6_PREREGISTRATION_ITEMS},
    }

    def formal(self, root: str, policy, head="output_only_frozen_D", preregistration=None, **overrides):
        paths = {}
        for name, payload in (("policy", policy), ("preregistration", self.registered if preregistration is None else preregistration)):
            paths[name] = None
            if payload is not None:
                paths[name] = str(Path(root) / f"{name}.json")
                Path(paths[name]).write_text(json.dumps(payload), encoding="utf-8")
        values = dict(
            contract_id="SF-OBS-BOUNDARY-20261026-v1", mode="formal", q="full", head=head, seed=7,
            codec_id="d0-v0-codec-1", trial="t0", output_dir=str(Path(root) / "out"),
            execution_policy_path=paths["policy"], preregistration_path=paths["preregistration"],
            role_manifest_sha256="a" * 64, codec_provenance_id="codec-ledger-1",
        )
        values.update(overrides)
        return TrainingSpec(**values)

    authorized = {"schema": "skillformer_local_execution_policy_v1", "P0": {"formal_training_authorized": True}, "formal_experiment_budget": {"total_gpu_hours": 1}}

    def test_current_policy_shape_blocks_formal_mode(self):
        current = {"schema": "skillformer_local_execution_policy_v1", "P0": {"formal_training_authorized": False}, "formal_experiment_budget": None}
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaisesRegex(TrainingContractError, "does not authorize formal training"):
                self.formal(root, current).validate()
            with self.assertRaisesRegex(TrainingContractError, "budget is not registered"):
                self.formal(root, current).validate()

    def test_missing_policy_manifest_or_provenance_blocks(self):
        with tempfile.TemporaryDirectory() as root:
            for spec_value in (
                self.formal(root, None),
                self.formal(root, self.authorized, role_manifest_sha256="not-a-digest"),
                self.formal(root, self.authorized, codec_provenance_id=None),
                self.formal(root, self.authorized, codec_id="existing-unprovenanced-vae-engineering-only"),
            ):
                with self.assertRaises(TrainingContractError):
                    spec_value.validate()

    def test_unresolved_preregistration_or_malformed_policy_blocks(self):
        unresolved = {"contract_id": "SF-OBS-BOUNDARY-20261026-v1", "unresolved": {"seed_list": None}}
        registered_not_frozen = {
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "unresolved": {item: {"status": "REGISTERED"} for item in S6_PREREGISTRATION_ITEMS},
        }
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaisesRegex(TrainingContractError, "preregistration items unresolved"):
                self.formal(root, self.authorized, preregistration=unresolved).validate()
            with self.assertRaisesRegex(TrainingContractError, "not FROZEN"):
                self.formal(root, self.authorized, preregistration=registered_not_frozen).validate()
            with self.assertRaisesRegex(TrainingContractError, "must be a JSON object"):
                self.formal(root, ["not", "an", "object"]).validate()
            with self.assertRaisesRegex(TrainingContractError, "does not authorize"):
                self.formal(root, dict(self.authorized, P0=[True])).validate()

    def test_fully_recorded_gate_passes_and_raw_needs_no_codec_provenance(self):
        with tempfile.TemporaryDirectory() as root:
            self.formal(root, self.authorized).validate()
            self.formal(root, self.authorized, head="raw_waypoint", codec_id="NO_PHYSICAL_CODEC", codec_provenance_id=None).validate()

    def test_engineering_mode_is_unaffected(self):
        with tempfile.TemporaryDirectory() as root:
            spec(root).validate()


if __name__ == "__main__":
    unittest.main()
