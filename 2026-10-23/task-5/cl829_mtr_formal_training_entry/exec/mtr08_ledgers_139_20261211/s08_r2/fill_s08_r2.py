"""CL1017-17 seed-08, r2 (supersedes s08_r1/fill_s08_r1.py 902eaf3e, never run or sent): adds the 'check' mode, which
the trigger runs on the NAS receipt before it stops any noise, and fills the r2 template.

usage:
  python -I -B fill_s08_r2.py check RUNTIME8 RECEIPT CKPT_NAME   reads only; exit 0 CHECK_OK, 3 CHECK_REFUSED
  python -I -B fill_s08_r2.py fill  RUNTIME8 CKPT_NAME           writes RUNTIME8/production_s08.py (exclusive create)
CKPT_NAME = epoch=040-b<16 hex>.ckpt. RUNTIME8/STAGED.json {"attempt", "run_sha256"} is written at staging.
check: the receipt's seed identity is cl829-mtr-womd-s20261008 and its 241 checkpoint path is the staged attempt's run
folder with this file name; the staged run configuration RUNTIME8/config_s08_<attempt>.json has the staged digest.
fill: check on the local copy of the receipt, then the replica digest, then the template filled; same inputs give the
same bytes on 133 and 139. Prints FILL_OK json.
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


def check(r8, receipt_path, name):
    if not re.fullmatch(r"epoch=040-b[0-9a-f]{16}\.ckpt", name):
        return "checkpoint name %r" % name, None
    staged = json.loads((r8 / "STAGED.json").read_text())
    attempt, run_sha = staged["attempt"], staged["run_sha256"]
    if not re.fullmatch(r"a\d{4}", attempt) or not re.fullmatch(r"[0-9a-f]{64}", run_sha):
        return "staged facts malformed", None
    receipt = json.loads(Path(receipt_path).read_bytes())
    want = "/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261008-%s/checkpoints/%s" % (attempt, name)
    if receipt.get("identity") != "cl829-mtr-womd-s20261008":
        return "receipt identity %r" % receipt.get("identity"), None
    if receipt.get("checkpoint") != want:
        return "receipt checkpoint %r is not the staged attempt's %r" % (receipt.get("checkpoint"), want), None
    if sha(r8 / ("config_s08_%s.json" % attempt)) != run_sha:
        return "staged run configuration digest differs", None
    return None, (attempt, run_sha)


def main():
    mode = sys.argv[1]
    if mode == "check":
        r8, receipt_path, name = Path(sys.argv[2]), sys.argv[3], sys.argv[4]
        why, facts = check(r8, receipt_path, name)
        if why:
            print("CHECK_REFUSED " + why); return 3
        print("CHECK_OK attempt %s run_sha256 %s" % facts); return 0
    if mode != "fill":
        print("usage: check|fill"); return 2
    r8, name = Path(sys.argv[2]), sys.argv[3]
    replica = r8 / (name + ".replica")
    receipt_path = r8 / (name + ".replica.tensor_digests.json")
    why, facts = check(r8, receipt_path, name)
    if why:
        print("FILL_REFUSED " + why); return 3
    attempt, run_sha = facts
    ckpt_sha = sha(replica)
    receipt_sha = sha(receipt_path)
    keys = {"__ATTEMPT__": attempt, "__RUN_SHA__": run_sha, "__CKPT_SHA__": ckpt_sha, "__CKPT_NAME__": name,
            "__SOURCE_RECEIPT__": "NAS replica %s.replica sha256 %s, tensor receipt sha256 %s; terminal judged from the "
                                  "NAS replica and receipt (CL1017-17)" % (name, ckpt_sha, receipt_sha)}
    raw = (r8 / "womd_production_s08_r2_TEMPLATE.py").read_bytes()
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
