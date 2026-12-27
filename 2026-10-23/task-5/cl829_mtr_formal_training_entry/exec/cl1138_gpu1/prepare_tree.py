"""On 241, CPU and reading only outside its folder (CL1138, preparation): builds cl1138_gpu1/rt06, the layout the programs of 133 and 139 expect, from links to
seed 06's own environment, and the reference lists.   usage: /usr/bin/python3 -I -B prepare_tree.py ROOT     (ROOT/pkg is unpacked, ROOT/rt06 must not exist)
Links that leave the MTR folder (python environment, model source, two repositories, the base environment's packages) are made from the paths written in the
bound run configuration; they are not opened here. Every input shard, the checkpoint, the configuration, the anchors and the 32 formal shards are read
and compared with their digests. No labels, no card."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(sys.argv[1])
M = Path("/home/thsxw/mtr_formal_241")
T, REC = M / "throughput06_20261206", M / "evo_nas_cuda_recovery16"
CKPT = M / "runs/cl829-mtr-womd-s20261006-a0016/checkpoints/epoch=040-bc48603ed12b14ec1.ckpt"
FORMAL = T / "production_s06_gpu0_20261209/formal"
SHA = {"config": "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548", "ckpt": "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9",
       "INPUT.json": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390", "SELECTION.json": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e",
       "formal": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87"}


def digest(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""):
            h.update(c)
    return h.hexdigest()


def need(ok, what):
    if not ok:
        sys.exit("PREPARE_REFUSED " + what)


raw = (REC / "MTR_WOMD_S20261006_NAS.json").read_bytes()
need(hashlib.sha256(raw).hexdigest() == SHA["config"], "configuration digest")
cfg = json.loads(raw)
python, src = cfg["fields"]["interpreter_path"]["value"], cfg["fields"]["unitraj_root"]["value"]
purelib, metadrive, scenarionet = cfg["mtr"]["extra_purelib"]
need(python.endswith("/venv/bin/python") and metadrive.endswith("/MetaDrive") and scenarionet.endswith("/ScenarioNet"), "configuration paths")
anchors = cfg["mtr"]["anchors"]
need(digest(anchors["path"]) == anchors["sha256"], "anchor digest")
need(digest(CKPT) == SHA["ckpt"], "checkpoint digest")
td = CKPT.with_name(CKPT.name + ".tensor_digests.json")
need(json.loads(td.read_bytes())["identity"] == "cl829-mtr-womd-s20261006", "checkpoint receipt identity")
rt = ROOT / "rt06"
for d in (rt, rt / "shared", rt / "shared/repos", rt / "tools"):
    d.mkdir()
LINKS = {"runtime": python[: -len("/bin/python")], "full_inputs": T / "inputs_full_s06_20261209", "ref_formal": FORMAL, "config_s06_a0016.json": REC / "MTR_WOMD_S20261006_NAS.json",
         CKPT.name + ".replica": CKPT, CKPT.name + ".replica.tensor_digests.json": td, "shared/src": src, "shared/code": T / "code", "shared/entry_evo": REC / "entry_evo", "shared/repos/MetaDrive": metadrive, "shared/repos/ScenarioNet": scenarionet, "shared/base_site_packages": purelib}
for name, target in LINKS.items():
    os.symlink(str(target), str(rt / name))
    print("LINK", name, "->", target)
(rt / "shared/intention_A.pkl").write_bytes(Path(anchors["path"]).read_bytes())   # a file, not a link: the bound entry code (mtr_runtime.bound) refuses a path that resolves to another one
need(digest(rt / "shared/intention_A.pkl") == anchors["sha256"], "anchor copy")
for p in sorted((ROOT / "pkg/tools06").iterdir()):
    (rt / "tools" / p.name).write_bytes(p.read_bytes())
need(digest(rt / "shared/code/derived/womd_throughput_gpu0.py") == "f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2", "entry program digest")
inputs = rt / "full_inputs"
for n in ("INPUT.json", "SELECTION.json"):
    need(digest(inputs / n) == SHA[n], n)
items, t = json.loads((inputs / "INPUT.json").read_bytes())["windows"], time.time()
bad = [i["file"] for i in items if digest(inputs / i["file"]) != i["sha256"]]
need(len(items) == 5858 and not bad, "%d input shards differ" % len(bad))
(rt / "FULL_INPUTS_VERIFIED_133.json").write_text(json.dumps({"verdict": "pass", "root": os.path.realpath(inputs), "shards_checked": len(items), "shard_digest_mismatches": 0, "host": os.uname().nodename,
                                                           "note": "the programs read this name; this copy was checked on 241 for CL1138", "frozen_digests": {n: SHA[n] for n in ("INPUT.json", "SELECTION.json")}}, indent=1, sort_keys=True))
print("INPUTS_OK shards", len(items), "seconds", round(time.time() - t, 1))
led = (FORMAL / "LEDGER.jsonl").read_bytes()
rows = [json.loads(x) for x in led.splitlines()]
need(hashlib.sha256(led).hexdigest() == SHA["formal"] and len(rows) == 5858 and sum(r["n_actions"] for r in rows) == 3150786, "formal ledger")
picks = [dict(rows[k * 5858 // 32], ordinal=k * 5858 // 32) for k in range(32)]
need(all(digest(FORMAL / p["file"]) == p["sha256"] for p in picks), "a formal reference shard")
(rt / "ZERO_N2_WINDOWS_32.json").write_text(json.dumps({"rule": "ordinal = k * 5858 // 32, k = 0..31, in LEDGER.jsonl (manifest) order", "count": 32, "actions": sum(p["n_actions"] for p in picks),
                                                        "formal_ledger_sha256": SHA["formal"], "windows": picks}, indent=1))
nv = [sum(v is not None for v in i["meta"]["slot_ids"]) for i in items]
print("PREPARE_TREE_OK reference actions", sum(p["n_actions"] for p in picks), "order rows", sum(v - 1 for v in nv))
