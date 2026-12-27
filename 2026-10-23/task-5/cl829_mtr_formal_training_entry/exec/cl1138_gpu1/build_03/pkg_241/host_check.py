"""CL1133 H-1 to H-3: may this seed's order ledger be computed on this host, on this card, in this environment?
It reads the receipt of the bitwise check done here before: for the formal order ledger the zero-amplitude check on 32 windows
(ZERO32_RESULT.json of zero32.py, against the seed's formal ledger), for the certificate twin CERT32_RESULT.json (cert_check.py, against the seed's
main certificate). It computes nothing again and changes nothing; it writes HOST_CHECK json, which order_ledger.py demands.
Usage (runtime env, CURVE_SEED): python -B host_check.py RUNTIME RECEIPT.json SEED formal|certificate OUT.json     exit 0 pass, 4 not passed
  H-1 / H-2  32 windows of the rule, every stored key bitwise equal, no differing row, both negative controls found
  H-3        same host and card, same checkpoint, run configuration and programs as installed now, and no file of the environment, the
             shared model code, the configuration or the checkpoint is newer than the receipt
"""
import json
import os
import socket
import subprocess
import sys
from pathlib import Path


def gpu_uuids():
    r = subprocess.run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True, text=True, timeout=60)
    return [x.strip() for x in r.stdout.splitlines() if x.strip()]


def card_in_use(b):
    """UUID of the card this process computes on, asked of the card itself; CUDA_VISIBLE_DEVICES must name the same one."""
    named = os.environ.get("CUDA_VISIBLE_DEVICES")
    if not b.torch.cuda.is_available():   # tests without a card
        return named
    card = "GPU-%s" % b.torch.cuda.get_device_properties(0).uuid
    if card != named:
        raise b.Refused("the process computes on %s, CUDA_VISIBLE_DEVICES names %s" % (card, named))
    return card


def newer_than(runtime, stamp, names):
    """Files written after the check (byte code of Python does not count). Links are followed, each folder is looked at once."""
    out, seen = [], set()
    for name in names:
        p = runtime / name
        found = [p] if p.is_file() else []
        for d, dirs, files in os.walk(p, followlinks=True) if p.is_dir() else ():
            real = os.path.realpath(d)
            if real in seen:
                dirs[:] = []
                continue
            seen.add(real)
            found += [Path(d) / f for f in files if not f.endswith(".pyc")]
        for q in found:
            t = max(q.lstat().st_mtime, q.stat().st_mtime if q.exists() else 0)
            if t > stamp:
                out.append(str(q.relative_to(runtime)))
    return out


def environment(z):
    return "runtime", "shared", z.CKPT_NAME, "full_inputs/INPUT.json"


def check(runtime, receipt, seed, packing, z, uuids):
    b, why = z.b, []
    r, s = json.loads(receipt.read_text()), None
    s = r["summary"]
    need = {"mode": "real", "windows": 32, "windows_pass": 32, "all_windows_bitwise_equal": True, "controls_failed_as_required": True}
    why += ["summary %s is %s" % (k, s.get(k)) for k, v in need.items() if s.get(k) != v]
    why += ["rows differ: %s" % s["rows_differing_total"]] if any(s["rows_differing_total"].values()) else []
    why += [] if [x["ordinal"] for x in r["windows"]] == [k * 5858 // 32 for k in range(32)] else ["windows are not those of the rule"]
    why += [] if r.get("packing", "formal") == packing else ["the receipt is of the %s packing" % r.get("packing", "formal")]
    why += [] if r["identity"]["seed"] == b.SEED == 20261000 + int(seed) else ["seed"]
    for k, v in (("checkpoint_sha256", z.CKPT_SHA), ("run_config_sha256", z.RUN_SHA), ("torch", b.torch.__version__)):
        why += [] if r["identity"][k] == v else ["%s is %s" % (k, r["identity"][k])]
    for p in (Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py"):
        why += [] if r["code"].get(p.name) == b.sha256_file(str(p)) else ["program %s is another one now" % p.name]
    new = newer_than(runtime, receipt.stat().st_mtime, environment(z))
    why += ["changed after the check: %s" % ", ".join(new[:3])] if new else []
    host = socket.gethostname()
    why += [] if r.get("host", host) == host else ["the receipt is of host %s" % r["host"]]
    card = r.get("gpu_uuid") or (uuids[0] if len(uuids) == 1 else None)   # the older zero check does not name the card: only a host with one card will do
    why += [] if card in uuids else ["the card of the receipt is not in this host"]
    return {"pass": not why, "why": why, "packing": packing, "seed": b.SEED, "host": host, "gpu_uuid": card, "gpu_named_by": "receipt" if r.get("gpu_uuid") else "the host has one card",
            "runtime": str(runtime), "checkpoint_sha256": z.CKPT_SHA, "run_config_sha256": z.RUN_SHA, "receipt": str(receipt), "receipt_sha256": b.sha256_file(str(receipt)),
            "actions": s.get("actions"), "rows_differing_total": s["rows_differing_total"], "max_abs_diff_overall": s.get("max_abs_diff_overall"), "argmax_probs_flips_total": s.get("argmax_probs_flips_total"),
            "checked_utc": b.utc()}


def require(path, runtime, seed, packing, z):
    """Called by order_ledger.py in the process that will compute: the same host, card, environment, checkpoint and packing as checked."""
    b = z.b
    if not path or not Path(path).is_file():
        raise b.Refused("no bitwise check of this host: HOST_CHECK is missing")
    c = json.loads(Path(path).read_text())
    now = {"pass": True, "packing": packing, "seed": seed, "host": socket.gethostname(), "gpu_uuid": card_in_use(b), "runtime": str(runtime), "checkpoint_sha256": z.CKPT_SHA}
    bad = {k: c.get(k) for k, v in now.items() if c.get(k) != v}
    if bad:
        raise b.Refused("the bitwise check of this host does not cover this run: %s" % json.dumps(bad, sort_keys=True))
    if not Path(c["receipt"]).is_file() or b.sha256_file(c["receipt"]) != c["receipt_sha256"]:
        raise b.Refused("the receipt behind HOST_CHECK is missing or changed")
    new = newer_than(Path(runtime), Path(c["receipt"]).stat().st_mtime, environment(z))
    if new:
        raise b.Refused("changed after the check: %s" % ", ".join(new[:3]))
    return {"file": str(path), "sha256": b.sha256_file(str(path)), "receipt": c["receipt"], "receipt_sha256": c["receipt_sha256"]}


def main():
    import noise_share as w
    runtime, receipt, seed, packing, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
    c = check(runtime, receipt, seed, packing, w.z, gpu_uuids())
    w.b.atomic_write_json(out, c)
    print("HOST_CHECK", "PASS" if c["pass"] else "FAIL", json.dumps(c, sort_keys=True), flush=True)
    return 0 if c["pass"] else 4


if __name__ == "__main__":
    sys.exit(main())
