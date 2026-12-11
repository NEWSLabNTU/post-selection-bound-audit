"""Synthetic export checks; no actual user checkpoints or SDK are imported."""
import json
from pathlib import Path
from types import SimpleNamespace
import tarfile
import tempfile
import unittest
from unittest.mock import patch

from confirmation_experiment_v1 import assets
from confirmation_experiment_v1.common import digest_json, read_json, sha256, verify_signature, write_json


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.skill = self.root / "skill"
        self.direct = self.root / "direct"
        self.maps = self.root / "maps"
        self.sdk = self.root / "sdk"
        self.models, inventory, pilots = [], [], []
        sid = "0123456789abcdef__0"
        pool_dir = self.skill / "diagnostic_pools_val_v1"
        pool_dir.mkdir(parents=True)
        (pool_dir / (sid + ".npz")).write_bytes(b"synthetic-pool")
        write_json(pool_dir / (sid + ".json"), {"scene_id": sid, "K": 18, "N": 20})
        for mid in assets.MODEL_IDS:
            native = self.direct if mid == "direct_wayformer" else self.skill
            (native / "Wayformer").mkdir(parents=True, exist_ok=True)
            (native / "Wayformer" / "wayformer.py").write_text("# unchanged native model\n", encoding="utf-8")
            (native / "Wayformer" / "wayformer_config.py").write_text("# unchanged native config\n", encoding="utf-8")
            cp = native / "output" / mid / "checkpoint.ckpt"
            cp.parent.mkdir(parents=True)
            cp.write_bytes(mid.encode())
            spec = {"id": mid, "kind": "direct_wayformer" if mid == "direct_wayformer" else "skillformer",
                    "enabled": True, "project_root": str(native), "checkpoint": str(cp),
                    "user_reported_training_scope": "nuplan-mini", "z_stats": None}
            record = {"id": mid, "checkpoint": {"path": str(cp), "sha256": sha256(cp), "exists": True}}
            if mid != "direct_wayformer":
                vae = native / "pth" / "vae.pth"
                vae.parent.mkdir(exist_ok=True)
                vae.write_bytes(b"vae")
                z = native / "z_stats.pt"
                z.write_bytes(b"z-stats")
                spec.update(vae_weights=str(vae), z_stats_source_file=str(z))
                record.update(vae_weights={"path": str(vae), "sha256": sha256(vae), "exists": True},
                              z_stats_source_file={"path": str(z), "sha256": sha256(z), "exists": True})
                if mid == "skillformer_v2":
                    spec["z_stats"] = str(z)
                    record["z_stats_override"] = record["z_stats_source_file"]
            else:
                spec.update(contract_verified=True, contract_review={"checkpoint_sha256": sha256(cp)})
            code = {"Wayformer/" + p.name: sha256(p) for p in (native / "Wayformer").glob("*.py")}
            pilot = {"model": dict(spec), "checkpoint_sha256": sha256(cp), "code_sha256": code,
                     "vae_sha256": sha256(spec["vae_weights"]) if spec.get("vae_weights") else None,
                     "z_stats_sha256": sha256(spec["z_stats"]) if spec.get("z_stats") else None}
            pilot["signature"] = digest_json(pilot)
            pilot["adapter"] = {"config": {"NUM_AGENTS": 19}}
            folder = "diagnostic_transfer_runs_v1" if mid == "skillformer_v2" else "diagnostic_transfer_p2_runs_v1"
            pilot_path = self.skill / folder / mid / "run_manifest.json"
            write_json(pilot_path, pilot)
            result_dir = pilot_path.parent / sid
            result_dir.mkdir()
            gains = result_dir / "gains.npz"
            gains.write_bytes(b"synthetic-gains")
            write_json(result_dir / "result.json", {
                "status": "complete", "scene_id": sid, "model": mid, "signature": pilot["signature"],
                "pool_sha256": sha256(pool_dir / (sid + ".npz")),
                "metadata_sha256": sha256(pool_dir / (sid + ".json")),
                "r1_subsets": 36, "gains_sha256": sha256(gains), "baseline_ADE": .3})
            pilots.append({"path": str(pilot_path), "sha256": sha256(pilot_path),
                           "status": "verified", "model": dict(spec)})
            self.models.append(spec)
            inventory.append(record)
        self.maps.mkdir()
        write_json(self.maps / "metadata.json", {"map-version": "nuplan-maps-v1.0"})
        (self.maps / "map.gpkg").write_bytes(b"maps")
        (self.sdk / "nuplan").mkdir(parents=True)
        (self.sdk / "nuplan" / "__init__.py").write_text("", encoding="utf-8")
        (self.sdk / "setup.py").write_text("# sdk installer", encoding="utf-8")
        (self.sdk / ".git").mkdir()
        (self.sdk / ".git" / "config").write_text("private-repo-metadata", encoding="utf-8")
        self.audit = self.root / "audit.json"
        write_json(self.audit, {"summary": {"inspection_issues": 0},
                               "config": {"models": self.models}, "model_assets": inventory,
                               "pilot_manifests": pilots})
        self.args = SimpleNamespace(audit=str(self.audit), output=str(self.root / "export"),
                                    map_root=str(self.maps), sdk_root=str(self.sdk), pools=None)
        self.env = patch.object(assets, "_environment", return_value=(
            {**assets.EXPECTED_ENVIRONMENT, "no_model_import_performed": True},
            ["torch==2.7.1+cu118", "numpy==2.0.2"], ["numpy==2.0.2"]))
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.temp.cleanup()

    def test_portable_contains_frozen_assets_and_one_old_scene(self):
        summary = assets.export_assets(self.args)
        stage = Path(self.args.output) / "portable"
        manifest = verify_signature(read_json(stage / "asset_manifest.json"))
        self.assertEqual([x["spec"]["id"] for x in manifest["models"]], list(assets.MODEL_IDS))
        self.assertEqual(manifest["replay"]["scene_id"], "0123456789abcdef__0")
        self.assertEqual(set(manifest["replay"]["references"]), set(assets.MODEL_IDS))
        for rel, digest in manifest["filehashes"].items():
            self.assertEqual(sha256(stage / rel), digest)
        self.assertIsNone(manifest["models"][0]["z_stats_rel"])
        self.assertIsNotNone(manifest["models"][0]["z_stats_source_rel"])
        self.assertIsNotNone(manifest["models"][1]["z_stats_rel"])
        self.assertEqual(summary["archive_sha256"], sha256(summary["archive"]))
        with tarfile.open(summary["archive"]) as archive:
            names = archive.getnames()
        self.assertIn("asset_manifest.json", names)
        self.assertNotIn("nuplan-devkit/.git/config", names)
        self.assertFalse(any("ex_list" in n or "ego_trajs.npy" in n for n in names))

    def test_changed_checkpoint_stops_without_publishing_archive(self):
        Path(self.models[0]["checkpoint"]).write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "changed since"):
            assets.export_assets(self.args)
        self.assertFalse((Path(self.args.output) / "portable.tar.gz").exists())

    def test_export_unpack_and_relocation_preserve_frozen_bytes(self):
        from confirmation_experiment_v1.deployment import unpack, configure, verify_config
        summary = assets.export_assets(self.args)
        cloud = self.root / "different-cloud-directory"
        unpack(SimpleNamespace(archive=summary["archive"], output=str(cloud)))
        config_path = self.root / "cloud_models.json"
        configure(SimpleNamespace(assets=str(cloud), output=str(config_path)))
        config, manifest = verify_config(config_path)
        self.assertFalse(config["legacy_result_reuse"])
        self.assertEqual(config["models"][0]["z_stats"], None)
        for spec, record in zip(config["models"], manifest["models"]):
            self.assertEqual(sha256(spec["checkpoint"]), record["expected"]["checkpoint_sha256"])
            self.assertTrue(str(spec["project_root"]).startswith(str(cloud)))
            self.assertNotIn("reuse_results", spec)
        self.assertTrue(Path(config["models"][0]["z_stats_source_file"]).is_file())

    def test_changed_native_code_stops(self):
        (self.skill / "Wayformer" / "wayformer.py").write_text("# modified", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "changed since"):
            assets.export_assets(self.args)
        self.assertFalse((Path(self.args.output) / "portable.tar.gz").exists())

    def test_added_native_module_stops(self):
        (self.skill / "Wayformer" / "extra_module.py").write_text("# new unaudited module", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "source inventory differs"):
            assets.export_assets(self.args)

    def test_changed_gain_file_stops(self):
        gain = next((self.skill / "diagnostic_transfer_runs_v1").rglob("gains.npz"))
        gain.write_bytes(b"damaged-gains")
        with self.assertRaisesRegex(ValueError, "changed since"):
            assets.export_assets(self.args)

    def test_changed_manifest_signature_stops(self):
        audit = read_json(self.audit)
        m = audit["pilot_manifests"][0]
        manifest = read_json(m["path"])
        manifest["checkpoint_sha256"] = "changed"
        write_json(m["path"], manifest)
        m["sha256"] = sha256(m["path"])
        write_json(self.audit, audit)
        with self.assertRaisesRegex(ValueError, "signature is invalid"):
            assets.export_assets(self.args)

    def test_output_cannot_overlap_copied_maps(self):
        self.args.output = str(self.maps / "new-output")
        with self.assertRaisesRegex(ValueError, "inside copied map"):
            assets.export_assets(self.args)
        self.assertFalse(Path(self.args.output).exists())

    def test_runtime_pins_are_checked_without_importing_torch(self):
        self.env.stop()
        with patch.object(assets.platform, "python_version", return_value="3.10.8"), \
                patch.object(assets.importlib.metadata, "version", side_effect=lambda p: assets.EXPECTED_ENVIRONMENT[p]):
            with self.assertRaisesRegex(ValueError, "environment differs.*python"):
                assets._environment()
        self.env.start()

    def test_requirements_separate_cuda_and_editable_packages(self):
        self.env.stop()
        freeze = "torch==2.7.1+cu118\nnvidia-cudnn-cu11==9.1\n-e file:///sdk\nnuplan-devkit==1.2\nnumpy==2.0.2\n"
        with patch.object(assets.platform, "python_version", return_value="3.9.25"), \
                patch.object(assets.importlib.metadata, "version", side_effect=lambda p: assets.EXPECTED_ENVIRONMENT[p]), \
                patch.object(assets.subprocess, "run", return_value=SimpleNamespace(stdout=freeze)):
            environment, raw, others = assets._environment()
        self.assertEqual(others, ["numpy==2.0.2"])
        self.assertEqual(len(environment["omitted_requirements"]), 4)
        self.env.start()


if __name__ == "__main__":
    unittest.main()
