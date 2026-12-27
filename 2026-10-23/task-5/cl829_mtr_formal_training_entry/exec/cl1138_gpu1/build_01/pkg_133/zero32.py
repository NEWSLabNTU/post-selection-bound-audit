"""CL1133 H-1: the zero-amplitude check of this host, this card and this seed on the 32 reference windows, by the program every noise arm
already used (zero_reg.py: zero_n2_s0X.main() with the registered N2 arithmetic), and a receipt that also names the host and the card.
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them, CURVE_SEED names the seed):
  runtime/bin/python -Bu zero32.py real RUNTIME PICKS.json OUT_DIR      |   zero32.py synthetic RUNTIME PICKS.json OUT_DIR LIMIT  (CPU, mechanics)
Writes ZERO_N2_RESULT.json (the program's own) and ZERO32_RESULT.json (the same with host, gpu_uuid and the digests of the programs) into OUT_DIR,
which must not exist. No labels, no scoring. The verdict is in the file; exit 3 on a refusal."""
import json
import socket
import sys
from pathlib import Path

argv, sys.argv = sys.argv, sys.argv[:1]
import host_check
import noise_reg as r
sys.argv = argv
b, z, np = r.b, r.z, r.np


def main():
    z.main()
    out = Path(sys.argv[4])
    if b.n2_perturb is not r.n2_perturb or not r.CALLS["n2_perturb"]:
        raise b.Refused("the registered N2 construction was not the one used")
    res = json.loads((out / "ZERO_N2_RESULT.json").read_text())
    res.update(host=socket.gethostname(), gpu_uuid=host_check.card_in_use(b), result_sha256=b.sha256_file(str(out / "ZERO_N2_RESULT.json")),
               programs={p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(r.__file__), Path(r.c.__file__), Path(z.__file__))})
    b.atomic_write_json(str(out / "ZERO32_RESULT.json"), res)
    print("ZERO32_RECEIPT", res["host"], res["gpu_uuid"], json.dumps(res["summary"], sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("ZERO32_REFUSED", str(exc), flush=True)
        sys.exit(3)
