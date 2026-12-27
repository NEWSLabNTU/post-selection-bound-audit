"""PC tests of CL1124 (O-1 to O-5) on the synthetic world of cl1123_zero/pc_world.py: order_ledger.py over all 5858 windows with a stand-in
model, verify_order.py, one case that must pass and the single-fault cases that must fail.   usage: python -B test_order_pc.py ROOT"""
import copy as C
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cl1123_zero")]
import pc_world as W
import verify_order as V

ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
RES = []


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).strip().replace("\n", " ")[-260:], flush=True)


W.build(ROOT, 3)
RT = ROOT / "rt"
INPUTS, HEADER, FIELDS = RT / "full_inputs", RT / "formal/HEADER.json", RT / "FIELDS.json"
HOST = W.host_checks(ROOT)
IN_SHA = hashlib.sha256((INPUTS / "INPUT.json").read_bytes()).hexdigest()
items = json.loads((INPUTS / "INPUT.json").read_text())["windows"]


def run(name, fault="none", stop=None):
    d = ROOT / name
    rc, text = W.call(ROOT, "order_ledger", fault, [RT, d, "06", stop or ROOT / "no_stop", ROOT / (name + "_ledgers")], HOST["formal"])
    return d, rc, text


def check(d, header=HEADER):
    try:
        return True, V.verify(INPUTS, d, "06", header, FIELDS, IN_SHA)
    except (V.Bad, KeyError, ValueError) as exc:
        return False, exc


good, rc, text = run("good")
case("order ledger over 5858 windows, own readback of the formal ledger, exit 0", rc == 0 and (good / "READBACK.json").is_file(), text)
ok, out = check(good)
nv = [sum(s is not None for s in i["meta"]["slot_ids"]) for i in items]
case("O-1 to O-5 pass; one action per occupied context slot, one per window equal to the native input", ok and out["totals"] == {
    "windows": 5858, "windows_without_context_object": sum(v == 1 for v in nv), "actions": sum(v - 1 for v in nv), "actions_equal_to_the_native_input": sum(v > 1 for v in nv)}, out if not ok else out["totals"])
(good / "ORDER_VERIFIED.json").rename(ROOT / "keep.json")


def shard(d, k):
    rows = [json.loads(x) for x in (d / "LEDGER.jsonl").read_text().splitlines()]
    with np.load(d / rows[k]["file"]) as x:
        a = {n: x[n] for n in x.files}
    return rows, a, json.loads(bytes(a.pop("side_json")).decode())


# single faults on one stored window, through check_shard (the function that verify calls for every window)
fields = json.loads(FIELDS.read_text())
K = 2
rows, a0, s0 = shard(good, K)
with np.load(INPUTS / items[K]["file"]) as x:
    native = {f: x["s0_" + f] for f in V.AGENT}


def one(name, change, word, f=fields):
    a, s = {k: v.copy() for k, v in a0.items()}, C.deepcopy(s0)
    if change:
        change(a, s)
    try:
        V.check_shard(items[K]["meta"], native, a, s, f)
        why = "accepted"
    except V.Bad as exc:
        why = str(exc)
    case(name, why == "accepted" if word is None else why.startswith(word), why)


def lose(a, s):
    for k in ("traj", "probs", "kept_ids", "kept_traj", "top1", "a_type", "o_slot", "i_index"):
        a[k] = np.delete(a[k], 4, axis=0)


def twice(a, s):
    a["o_slot"][5] = a["o_slot"][4]


def swap(a, s):
    a["traj"][[3, 9]] = a["traj"][[9, 3]]


one("one window as stored: accepted", None, None)
one("O-4 one key missing", lose, "O-4")
one("O-4 one key twice", twice, "O-4")
one("O-3 another batching", lambda a, s: s.__setitem__("batches", [16, 15]), "O-3")
one("O-5 one field missing", lambda a, s: a.pop("kept_traj"), "O-5")
one("O-5 one field in another type", lambda a, s: a.__setitem__("probs", a["probs"].astype(np.float64)), "O-5")
one("O-4 another object named for a row", lambda a, s: s["order_object_ids"].__setitem__(4, s["order_object_ids"][5]), "O-4")
one("O-5 trajectories of two rows exchanged", swap, "O-5")

# O-1 and O-2 on the fed input
n = 32
for name, change, word in (
        ("O-1 one value of the moved object's history changed", lambda r: r["obj_trajs"].__setitem__((31, 4, 5), r["obj_trajs"][31, 4, 5] + 1), "O-2"),
        ("O-1 object left in its own slot", lambda r: [r[f].__setitem__(slice(None), native[f]) for f in V.AGENT], "O-1"),
        ("O-1 object last, two others exchanged", lambda r: [r[f].__setitem__([3, 4], r[f][[4, 3]]) for f in V.AGENT], "O-1"),
        ("O-2 one object missing", lambda r: [r[f].__setitem__(31, 0) for f in V.AGENT], "O-2"),
        ("O-2 mask of one object shifted by one frame against its history", lambda r: r["obj_trajs_mask"].__setitem__(31, np.roll(r["obj_trajs_mask"][31], 1)), "O-2"),
        ("right row accepted", lambda r: None, None)):
    row = {f: native[f][V.permutation(32, 7)].copy() for f in V.AGENT}
    change(row)
    try:
        V.check_input_row(native, 32, 7, row)
        why = "accepted"
    except V.Bad as exc:
        why = str(exc)
    case(name, why == "accepted" if word is None else why.startswith(word), why)

# the same faults inside the production program: refused before the forward pass; with that check taken out, found afterwards from the files
for fault in ("history", "keep_place", "object_missing", "mask_shift"):
    d, rc, text = run("live_" + fault, fault)
    case("production fault %s: refused before a forward pass" % fault, rc == 3 and "REFUSED" in text, text)
d, rc, text = run("silent", "silent_history")
ok2, why = check(d)
case("production fault history without the live check: verify_order finds it", rc == 0 and not ok2 and str(why).startswith("O-1/O-2"), why)

# O-3 header
for name, change in (("program editor.py", lambda h: h["code"].__setitem__("editor.py", "0")), ("checkpoint", lambda h: h["model"].__setitem__("checkpoint_sha256", "0")), ("window order", lambda h: h["window_order"].reverse())):
    h = json.loads(HEADER.read_text())
    change(h)
    (ROOT / "h.json").write_text(json.dumps(h))
    ok2, why = check(good, ROOT / "h.json")
    case("O-3 formal header with another %s: fails" % name, not ok2 and str(why).startswith("O-3"), why)
# O-4 windows
p = good / "LEDGER.jsonl"
keep = p.read_bytes()
p.write_bytes(b"".join(keep.splitlines(True)[:-1]))
ok2, why = check(good)
case("O-4 one window missing in the ledger: fails", not ok2 and str(why).startswith("O-4"), why)
p.write_bytes(keep)

# stop and resume
stop = ROOT / "STOP"
stop.write_text("x")
d, rc, text = run("resumed", stop=stop)
case("stop file: exit 0, no LEDGER.jsonl in the folder", rc == 0 and not (d / "LEDGER.jsonl").exists(), text)
stop.unlink()
shutil.copytree(good / "w", d / "w", dirs_exist_ok=True)
led = (ROOT / "good_ledgers/LEDGER.jsonl").read_text().splitlines()
(ROOT / "resumed_ledgers/LEDGER.jsonl").write_text("".join(x + "\n" for x in led[:5000]))
d, rc, text = run("resumed", stop=stop)
ok2, out2 = check(d)
case("resumed after 5000 windows: same ledger bytes, check passes", rc == 0 and (d / "LEDGER.jsonl").read_bytes() == keep and ok2, text)
print("TEST_ORDER_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
