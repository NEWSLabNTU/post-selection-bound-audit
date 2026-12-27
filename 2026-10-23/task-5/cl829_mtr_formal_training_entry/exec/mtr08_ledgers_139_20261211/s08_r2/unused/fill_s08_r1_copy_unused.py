"""CL1017-17 seed-08: on the server, derive the terminal facts from the NAS replica copied into the runtime and fill
womd_production_s08_r1_TEMPLATE.py into production_s08.py (exclusive create). Same inputs give the same bytes on 133 and
139, so the two certificate parts run byte-identical code.

usage: python -I -B fill_s08_r1.py RUNTIME8 CKPT_NAME     (CKPT_NAME = epoch=040-b<16 hex>.ckpt)
Reads RUNTIME8/STAGED.json {"attempt", "run_sha256"} written at staging, RUNTIME8/<CKPT_NAME>.replica and its
.tensor_digests.json, RUNTIME8/config_s08_<attempt>.json. Refuses (exit 3) when the receipt's seed identity, its
241 checkpoint path (run folder and file name) or the run configuration digest do not match. Prints FILL_OK json.
"""
import hashlib
import json
import re
import sys
from pathlib import Path


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    r8, name = Path(sys.argv[1]), sys.argv[2]
    if not re.fullmatch(r"epoch=040-b[0-9a-f]{16}\.ckpt", name):
        print("FILL_REFUSED checkpoint name %r" % name); return 3
    staged = json.loads((r8 / "STAGED.json").read_text())
    attempt, run_sha = staged["attempt"], staged["run_sha256"]
    if not re.fullmatch(r"a\d{4}", attempt) or not re.fullmatch(r"[0-9a-f]{64}", run_sha):
        print("FILL_REFUSED staged facts malformed"); return 3
    replica = r8 / (name + ".replica")
    receipt_path = r8 / (name + ".replica.tensor_digests.json")
    receipt = json.loads(receipt_path.read_bytes())
    want_ckpt = "/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261008-%s/checkpoints/%s" % (attempt, name)
    if receipt.get("identity") != "cl829-mtr-womd-s20261008":
        print("FILL_REFUSED receipt identity %r" % receipt.get("identity")); return 3
    if receipt.get("checkpoint") != want_ckpt:
        print("FILL_REFUSED receipt checkpoint %r is not %r" % (receipt.get("checkpoint"), want_ckpt)); return 3
    cfg = r8 / ("config_s08_%s.json" % attempt)
    if sha(cfg) != run_sha:
        print("FILL_REFUSED run configuration digest differs"); return 3
    ckpt_sha = sha(replica)
    receipt_sha = sha(receipt_path)
    keys = {"__ATTEMPT__": attempt, "__RUN_SHA__": run_sha, "__CKPT_SHA__": ckpt_sha, "__CKPT_NAME__": name,
            "__SOURCE_RECEIPT__": "NAS replica %s.replica sha256 %s, tensor receipt sha256 %s; terminal judged from the "
                                  "NAS replica and receipt (CL1017-17)" % (name, ckpt_sha, receipt_sha)}
    raw = (r8 / "womd_production_s08_r1_TEMPLATE.py").read_bytes()
    if b"\r" in raw:
        print("FILL_REFUSED template has CR"); return 3
    text = raw.decode("utf-8")
    for k, v in keys.items():
        text = text.replace(k, v)
    left = [k for k in keys if k in text]
    if left:
        print("FILL_REFUSED placeholders left %s" % left); return 3
    data = text.encode("utf-8")
    with (r8 / "production_s08.py").open("xb") as f:
        f.write(data)
    print("FILL_OK " + json.dumps({"attempt": attempt, "run_sha256": run_sha, "checkpoint": name, "checkpoint_sha256": ckpt_sha,
                                   "receipt_sha256": receipt_sha, "production_s08_sha256": hashlib.sha256(data).hexdigest()},
                                  sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
