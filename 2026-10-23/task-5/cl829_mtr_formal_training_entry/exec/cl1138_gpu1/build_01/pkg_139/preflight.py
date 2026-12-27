"""CL1123, CL1124, CL1132, CL1138: CPU check of one host and one seed before any pass on a card: does this runtime folder build the model the programs ask for?
usage (environment as zero_queue.py sets it, CUDA_VISIBLE_DEVICES empty): python -B preflight.py RUNTIME REF_CERT_DIR OUT_DIR
  1 versions; digests of checkpoint and input lists   2 the production build_real() of the seed up to the point where it takes a card: configuration, entry package, anchors,
  route modules against their bound digests, checkpoint tensors against their receipt, strict load   3 the zero-amplitude program on 2 windows with its stand-in model
  4 one reference shard of the main certificate, the order ledger's input list, the walk over the environment files. No labels, no card."""
import json
import sys
import time
from pathlib import Path

runtime, ref, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.argv = sys.argv[:1]
import host_check
import noise_share as w
import zero32
import zero_share
import order_ledger
import cert_check
b, z = w.b, w.z
assert (b.torch.__version__, b.torch.version.cuda) == ("2.11.0+cu128", "12.8") and not b.torch.cuda.is_available()
print("IMPORTS_OK seed", b.SEED, "python", sys.version.split()[0], "numpy", b.np.__version__, "torch", b.torch.__version__, flush=True)
assert b.sha256_file(str(runtime / z.CKPT_NAME)) == z.CKPT_SHA and [b.sha256_file(str(runtime / "full_inputs" / n)) for n in ("INPUT.json", "SELECTION.json")] == [z.INPUT_SHA, z.SELECTION_SHA]


class Reached(Exception):
    pass


def stop_here(device):
    raise Reached(device)


keep, b.torch.cuda.set_device = b.torch.cuda.set_device, stop_here
try:
    z.build_real(runtime)
    raise SystemExit("PREFLIGHT_REFUSED build_real did not ask for a card")
except Reached as exc:
    print("MODEL_BUILT_ON_CPU seed", b.SEED, "next step would take", exc, flush=True)
b.torch.cuda.set_device = keep
if ref.joinpath("CERT_WINDOWS_32.json").is_file():
    a, side = cert_check.load_ref(ref, json.loads((ref / "CERT_WINDOWS_32.json").read_text())["windows"][0])
    assert side["batches"] == [1] * len(a["a_type"])
    print("REFERENCE_SHARD_OK actions", len(a["a_type"]), flush=True)
else:
    print("REFERENCE_SHARD_NOT_THERE_YET", ref, flush=True)
assert len(order_ledger.load_items(runtime / "full_inputs")["windows"]) == 5858
names, t = host_check.environment(z), time.time()
new = host_check.newer_than(runtime, t, names)
print("ENVIRONMENT_WALK seconds", round(time.time() - t, 1), "newer than now", len(new), flush=True)
assert not new
recent = host_check.newer_than(runtime, t - 2 * 86400, names)   # a file that others keep writing here would stop the ledger after its check
print("ENVIRONMENT_FILES of the last 2 days", len(recent), recent[:5], flush=True)
sys.argv = ["zero32.py", "synthetic", str(runtime), str(runtime / "ZERO_N2_WINDOWS_32.json"), str(out / "zero32_synthetic"), "2"]
zero32.main()
s = json.loads((out / "zero32_synthetic/ZERO32_RESULT.json").read_text())["summary"]
assert s["mode"] == "synthetic" and s["windows"] == 2
print("PREFLIGHT_OK seed", b.SEED, flush=True)
