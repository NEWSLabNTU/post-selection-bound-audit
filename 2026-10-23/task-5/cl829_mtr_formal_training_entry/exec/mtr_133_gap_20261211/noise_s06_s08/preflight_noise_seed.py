"""CPU path preflight of a seed's noise folder: no card, no forward pass, no ledger, no labels; writes nothing.
usage (cwd = the folder, PYTHONPATH and process environment as the driver sets them, CUDA_VISIBLE_DEVICES=""):
  runtime/bin/python -B preflight_noise_seed.py MODULE        MODULE = zero_n2_s06 or zero_n2_s08
Runs MODULE.build_real with the card calls replaced (set_device, device name, adapter construction), so that the run
configuration digest, environment, shared paths, anchors, Torch and CUDA build, entry package, checkpoint digest, receipt
identity and the model with its recomputed tensor digests are the ones the real run will use; then the input digests.
"""
import importlib
import json
import sys
from pathlib import Path

z = importlib.import_module(sys.argv[1])
b = z.b
b.torch.cuda.set_device = lambda *a, **k: None
b.torch.cuda.get_device_name = lambda *a, **k: "preflight on the CPU"
b.mtr_adapter.Adapter = lambda model, nms, pred, ident, dev: ("no adapter", ident["run_identity"])
root = Path.cwd()
adapter, ident, entry = z.build_real(root)
inputs = root / "full_inputs"
got = [b.sha256_file(str(inputs / "INPUT.json")), b.sha256_file(str(inputs / "SELECTION.json"))]
if got != [z.INPUT_SHA, z.SELECTION_SHA]:
    raise SystemExit("PFN_REFUSED inputs")
keep = ("seed", "run_identity", "checkpoint_sha256", "run_config_sha256", "torch", "epoch")
print("PFN_PASS", sys.argv[1], json.dumps({k: ident[k] for k in keep}, sort_keys=True), flush=True)
