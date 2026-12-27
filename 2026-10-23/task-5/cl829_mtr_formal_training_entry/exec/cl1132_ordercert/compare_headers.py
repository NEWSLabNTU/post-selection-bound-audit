"""Q-3 and O-3 before the run: which entries of the main certificate HEADER of seed 06 and of the formal HEADERs agree with what order_ledger.py will write.
usage: python -I -B compare_headers.py NAME=HEADER.json .."""
import importlib.util
import json
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("v", Path(__file__).resolve().parent.parent / "cl1124_order/verify_order.py")
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)
for a in sys.argv[1:]:
    name, p = a.split("=", 1)
    h = json.loads(Path(p).read_text(encoding="utf-8"))
    print(name, "packing", h["packing"], "batch", h["batch_size"], "windows", len(h["window_order"]), "input", h["cache_header_sha256"][:16], "producer", h["input_producer"], "seed", h["model"]["seed"], "ckpt", h["model"]["checkpoint_sha256"][:16])
    print("   code", {k: h["code"].get(k, "MISSING")[:8] for k in V.SAME_CODE}, "model", {k: str(h["model"].get(k, "MISSING"))[:8] for k in V.SAME_MODEL})
