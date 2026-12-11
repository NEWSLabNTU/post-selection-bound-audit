"""Check candidate discovery without selecting by model performance."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from transfer_pilots_p2_v1.prepare_probe import main, write_once


class PrepareProbeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "native project (1)"
        self.output = Path(self.tmp.name) / "setup"
        (self.root / "Wayformer").mkdir(parents=True)
        (self.root / "Wayformer" / "wayformer.py").write_text("# direct native model\n")
        self.add_run(0)

    def tearDown(self):
        self.tmp.cleanup()

    def add_run(self, number):
        folder = self.root / "output" / "wayformer.1" / f"version_{number}" / "checkpoints"
        folder.mkdir(parents=True)
        (folder / "last.ckpt").write_bytes(b"same checkpoint")
        (folder / "epoce=0-val_loss=-17.4403.ckpt").write_bytes(b"same checkpoint")

    def run_prepare(self):
        argv = ["prepare", "--root", str(self.root), "--output", str(self.output)]
        with patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()):
            main()

    def test_unique_run_selects_last_by_protocol_without_loading_it(self):
        self.run_prepare()
        report = json.loads((self.output / "preflight.json").read_text())
        spec = json.loads((self.output / "direct_spec.json").read_text())
        self.assertEqual(report["versions"], ["version_0"])
        self.assertEqual(report["checkpoint_files"], 2)
        self.assertTrue(report["same_checkpoint_file_bytes"])
        self.assertFalse(report["weights_loaded"])
        self.assertFalse(report["model_inference_performed"])
        self.assertEqual(Path(spec["checkpoint"]).name, "last.ckpt")
        self.assertEqual(spec["predict_kwargs"], {"num_query": 1})
        self.assertFalse(spec["enabled"])
        self.assertFalse(spec["contract_verified"])

    def test_multiple_runs_stop_without_choosing_by_loss_or_recency(self):
        self.add_run(1)
        with self.assertRaisesRegex(ValueError, "uniquely identified"):
            self.run_prepare()
        self.assertFalse((self.output / "direct_spec.json").exists())

    def test_identical_repeat_preserves_saved_files(self):
        self.run_prepare()
        before = {p.name: p.read_bytes() for p in self.output.iterdir()}
        self.run_prepare()
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.output.iterdir()})

    def test_changed_user_spec_not_overwritten(self):
        self.run_prepare()
        path = self.output / "direct_spec.json"
        original = path.read_bytes()
        with self.assertRaises(FileExistsError):
            write_once(path, {"checkpoint": "some different checkpoint"})
        self.assertEqual(original, path.read_bytes())

    def test_changed_checkpoint_is_not_silently_reused(self):
        self.run_prepare()
        last = self.root / "output/wayformer.1/version_0/checkpoints/last.ckpt"
        last.write_bytes(b"changed weights")
        with self.assertRaises(FileExistsError):
            self.run_prepare()


if __name__ == "__main__":
    unittest.main()
