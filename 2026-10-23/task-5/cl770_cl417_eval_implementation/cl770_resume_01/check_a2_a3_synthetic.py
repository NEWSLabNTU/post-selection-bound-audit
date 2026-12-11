"""Exercise frozen A2/A3 acceptance with only fabricated values."""
import copy
import hashlib
from pathlib import Path


def assert_refuses(callback):
    try:
        callback()
    except ValueError as error:
        print(f"EXPECTED_REFUSAL {error}")
    else:
        raise AssertionError("missing refusal")


request = Path(__file__).with_name("launch_241_a2_a3_once.sh")
raw = request.read_bytes()
source = raw.decode("utf-8")
preflight = source.split("<<'PINS'\n", 1)[1].split("\nPINS\n", 1)[0]
validator = source.split("<<'VERIFY'\n", 1)[1].split("\nstage, directory", 1)[0]
compile(preflight, str(request) + ":PINS", "exec")
ns = {}
exec(compile(validator, str(request) + ":VERIFY", "exec"), ns)
print(f"REQUEST_SHA256 {hashlib.sha256(raw).hexdigest()}")

digest = "1" * 64
model = dict(checkpoint_sha256=digest, epoch_completed=100, device="cuda:0", matmul_precision="highest", deterministic=True)
header = dict(version=1, tools_sha256="2" * 64, cache_header_sha256="3" * 64, split="synthetic",
              store="full", batch_size=128, model=model)
ns["ledger_binding"](header, header, digest)
for key, value in (("batch_size", 64), ("cache_header_sha256", "4" * 64)):
    changed = copy.deepcopy(header)
    changed[key] = value
    assert_refuses(lambda: ns["ledger_binding"](changed, header, digest))
assert_refuses(lambda: ns["ledger_binding"](header, header, "5" * 64))
for tolerance, probability in ((1e-5, True), (1e-3, False)):
    passed = dict(max_xy_m=tolerance, max_prob=1e-6, top1_same=True)
    assert ns["comparison"](passed, tolerance, probability)
    assert not ns["comparison"](dict(passed, max_xy_m=tolerance * 1.001), tolerance, probability)
    assert not ns["comparison"](dict(passed, top1_same=False), tolerance, probability)
    if probability:
        assert not ns["comparison"](dict(passed, max_prob=1.01e-6), tolerance, probability)
print("PASS header/model/batch and tolerance boundaries")
