"""PC-only inputs to a future custodian. No model, window, transport or scoring.

Use the original accepted administrative projection and its same raw response.
The two CLOSED hashes are candidates for staged.Journal's order argument.
This does not authenticate private inputs, select a primary arm or release a read.
"""
import csv
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MT = ROOT / "cl829_mtr_formal_training_entry/exec/cl1330_mt"
GRANTS = {
    "06": ("grant06.json", "dbe7da191127313cb89d0f983e21ce6c597f503bc71c02c43c5a8b8c658fd253"),
    "07": ("grant_s07.json", "e362462baf8b0dcf587fc82f9284af3528e41c3315a3c1ce9184ed1c5d914928"),
    "08": ("grant_s08.json", "0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb"),
}
FEED = "06b3b5b5e3de1c7fc2fb28edf914a4096256e84b7cb15161b72461dc837bd70e"
BINDINGS = "9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600"


def need(ok):
    if not ok:
        raise ValueError("order receipt mismatch or incomplete handoff")


def checked(path, digest):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == digest)
    return raw


def wire(x):
    return (json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def project(seed, raw, stdout_sha, accepted):
    """For 07/08 pass the matching receive_s07/receive_s08.verify result only."""
    name, grant_sha = GRANTS[seed]
    grant = json.loads(checked(HERE / name, grant_sha))
    need(sha256(raw).hexdigest() == stdout_sha and accepted["seed"] == grant["seed"] == seed)
    need(accepted["exit"] == "0" and accepted["scientific_release"] is False)
    if seed != "06":
        need(accepted["chain_exit"] == "0" and grant["attempt"] == "ORDER139S" + seed)
    host = "241" if seed == "06" else "139"
    package = MT / ("orderhigh" if seed == "06" else "order139s" + seed)
    files = checked(package / "FILES", grant["package"]).decode().splitlines()
    pins = {n: h for h, n in (line.split("  ") for line in files)}
    need(pins["BINDINGS.tsv"] == BINDINGS)
    need(pins["highest_order.py"] == "adaebb598c173997a1c0908be6d862936bd73f9344f7a3056078305973970ad7")
    rows = checked(package / "BINDINGS.tsv", BINDINGS).decode("utf-8-sig").splitlines()
    model, = (r for r in csv.DictReader(rows, delimiter="\t") if r["seed"] == "202610" + seed)
    training = json.loads(checked(MT / "receive08/origins.json", FEED))["c" + seed]
    result = dict(seed=int(model["seed"]), host=host, epoch=int(model["epoch"]),
                  checkpoint=model["checkpoint_sha256"], training=training["closed"],
                  feed=FEED, grant=grant_sha, package=grant["package"], receipt=stdout_sha,
                  precision="highest", pair=accepted["pair"], release=False)
    lines = raw.decode().splitlines()
    arms = {}
    for role, label in (("formal", "O"), ("certificate", "O_CERT")):
        summary = accepted["arms"][role]
        need(summary["H"] == "pass")
        line, = (s for s in lines if s.startswith(role + " CLOSED "))
        _, _, digest, data = line.split(" ", 3)
        arm = arms[role] = json.loads(data)
        need(sha256(wire(arm)).hexdigest() == digest == summary["closed"])
        need(arm["start"] == summary["start"] and arm["role"] == role and arm["release"] is False)
        need(set(arm["pins"]) == {"HEADER.json", "LEDGER.jsonl", "READBACK.json", "RUN_IDENTITY.json"})
        need(all(re.fullmatch("[0-9a-f]{64}", v) for v in arm["pins"].values()))
        result[label] = dict(closed=digest, host_check=arm["host"], manifest=arm["manifest"],
                             verification=arm["verification"], pins=arm["pins"])
    pair = dict(grant=grant_sha, seed=seed, arms=arms, release=False)
    need(sha256(wire(pair)).hexdigest() == accepted["pair"])
    need(lines.count("PAIR_CLOSED " + accepted["pair"]) == 1)
    if seed == "07":
        need(accepted["receipt"] == stdout_sha)
        result.update(nss=accepted["nss"], original_C_exit=1, original_C_end="UNKNOWN")
    return result


def received06():
    receipt = "436a13ee4ba06fb6108eb88aaa331c75e30a0ed03846636781782f83a7796ec4"
    raw = checked(ROOT / "cl131_post_seed2_tools/phase_b/ssh_log/10304_10.4.42.241/stdout.txt", receipt)
    saved = checked(HERE.parents[1] / "records/return_10304.txt",
                    "1e66c64a0dd15c0e33d720f4ecdca957dec50c74bceae127d87328df533d8f0e")
    return project("06", raw, receipt, json.loads(saved))


if __name__ == "__main__":
    print(wire(received06()).decode(), end="")
