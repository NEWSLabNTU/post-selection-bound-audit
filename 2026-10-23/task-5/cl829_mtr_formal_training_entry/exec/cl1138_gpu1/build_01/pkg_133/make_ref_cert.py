"""On 133, CPU only (CL1133 H-2): the 32 reference windows (k * 5858 // 32) of each seed's main certificate, gathered on the NAS for both hosts.
usage: python3 -I -B make_ref_cert.py CONFIG.json [SEED ..]     writes <ref_cert of the seed>/w/*.npz, MAIN_CERT_LEDGER.jsonl, MAIN_CERT_HEADER.json and last
CERT_WINDOWS_32.json (the queue waits for that file). Seed 06: shards of windows below 718 were brought from 241 through the PC (SEED06_241), the others lie on
the NAS where 133 computed them. Seeds 07 and 08: from 139 through the pull key; 08 only after its certificate was merged and read back there (asked every
WAIT seconds). Every shard is checked against the certificate's LEDGER.jsonl. An existing finished folder is checked again, nothing is replaced or deleted."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ACTIONS = 3150786


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def log(*a):
    print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)


def put(p, raw):
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        if sha(p.read_bytes()) != sha(raw):
            raise SystemExit("REF_REFUSED %s exists with other bytes" % p)
        return
    tmp = p.with_name(p.name + ".part")
    with open(tmp, "wb") as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)
    if sha(p.read_bytes()) != sha(raw):
        raise SystemExit("REF_REFUSED readback %s" % p)


def remote(c, command, tries=20):
    for k in range(tries):
        r = subprocess.run(c["ssh139"] + [command], stdin=subprocess.DEVNULL, capture_output=True, timeout=600)
        if r.returncode == 0:
            return r.stdout
        if r.returncode != 255:
            return None
        time.sleep(60)
    raise SystemExit("REF_REFUSED no connection to 139")


def build(c, seed):
    out, s = Path(c["ref_cert"][seed]), c["main_cert"][seed]
    if s.get("root139"):
        while remote(c, "cat %s/READBACK.json" % s["root139"]) is None:
            log("REF_WAIT seed", seed, "main certificate not read back yet")
            time.sleep(c.get("ref_wait_s", 900))
        ledger, header = (remote(c, "cat %s/%s" % (s["root139"], n)) for n in ("LEDGER.jsonl", "HEADER.json"))
        get = lambda row: remote(c, "cat %s/%s" % (s["root139"], row["file"]))
    else:
        ledger, header = (Path(s[n]).read_bytes() for n in ("ledger", "header"))
        where = {p.name: p for d in s["shards"] for p in Path("/").glob(d.lstrip("/") + "/*.npz")} if not s.get("plain") else {p.name: p for d in s["shards"] for p in Path(d).glob("*.npz")}
        get = lambda row: where[Path(row["file"]).name].read_bytes()
    if s.get("ledger_sha256") and sha(ledger) != s["ledger_sha256"]:
        raise SystemExit("REF_REFUSED main certificate ledger digest of seed %s is %s" % (seed, sha(ledger)))
    rows = [json.loads(x) for x in ledger.splitlines()]
    if len(rows) != 5858 or sum(r["n_actions"] for r in rows) != c.get("actions", ACTIONS) or json.loads(header)["packing"] != "certificate":
        raise SystemExit("REF_REFUSED main certificate of seed %s: counts or packing" % seed)
    picks = []
    for k in (q * 5858 // 32 for q in range(32)):
        raw = get(rows[k])
        if raw is None or sha(raw) != rows[k]["sha256"]:
            raise SystemExit("REF_REFUSED seed %s shard of window %d" % (seed, k))
        put(out / rows[k]["file"], raw)
        picks.append(dict(rows[k], ordinal=k, computed_on=next(h for lo, hi, h in s["computed_on"] if lo <= k < hi)))
    put(out / "MAIN_CERT_LEDGER.jsonl", ledger)
    put(out / "MAIN_CERT_HEADER.json", header)
    doc = {"rule": "ordinal = k * 5858 // 32, k = 0..31, in LEDGER.jsonl (manifest) order", "count": 32, "actions": sum(p["n_actions"] for p in picks), "certificate_ledger_sha256": sha(ledger),
           "certificate_header_sha256": sha(header), "windows": picks}
    put(out / "CERT_WINDOWS_32.json", json.dumps(doc, indent=1).encode())
    log("REF_OK seed", seed, "actions", doc["actions"], "ledger", sha(ledger), "header", sha(header), "computed on", json.dumps({h: sum(p["computed_on"] == h for p in picks) for h in sorted({p["computed_on"] for p in picks})}))


if __name__ == "__main__":
    cfg = json.loads(Path(sys.argv[1]).read_text())
    for x in sys.argv[2:] or ["07", "06", "08"]:
        build(cfg, x)
    log("REF_DONE")
