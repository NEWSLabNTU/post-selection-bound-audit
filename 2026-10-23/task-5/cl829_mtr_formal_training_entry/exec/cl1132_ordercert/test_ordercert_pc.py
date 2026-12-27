"""PC tests of CL1132 (Q-1 to Q-5) on the synthetic world of cl1123_zero/pc_world.py.   usage: python -B test_ordercert_pc.py ROOT"""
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
import verify_ordercert as T

V = T.load(str(HERE.parent / "cl1124_order/verify_order.py"))
ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
RES = []


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).strip().replace("\n", " ")[-260:], flush=True)


W.build(ROOT, 3)
RT = ROOT / "rt"
INPUTS, FIELDS, CERT = RT / "full_inputs", RT / "FIELDS.json", ROOT / "CERT_HEADER.json"
HOST = W.host_checks(ROOT)
IN_SHA = hashlib.sha256((INPUTS / "INPUT.json").read_bytes()).hexdigest()
h = json.loads((RT / "formal/HEADER.json").read_text())
h.update(packing="certificate", batch_size=1)   # the main certificate's HEADER differs from the formal one in these two entries
CERT.write_text(json.dumps(h))


def run(name, *more, fault="none"):
    rc, text = W.call(ROOT, "order_ledger", fault, [RT, ROOT / name, "06", ROOT / "no_stop", ROOT / (name + "_ledgers"), *more], HOST[more[0] if more else "formal"])
    return ROOT / name, rc, text


def check(twin, formal, header=CERT):
    try:
        return True, T.verify_twin(V, INPUTS, twin, formal, "06", header, FIELDS, IN_SHA)
    except (V.Bad, KeyError, ValueError, OSError) as exc:
        return False, exc


formal, rc, text = run("order")
case("formal order ledger computed", rc == 0, text)
_, rc, text = run("early", "certificate", formal)
case("Q-5 twin asked for before the formal order ledger was verified: refused, nothing written", rc == 3 and "REFUSED" in text and not (ROOT / "early").exists(), text)
V.verify(INPUTS, formal, "06", RT / "formal/HEADER.json", FIELDS, IN_SHA)
twin, rc, text = run("twin", "certificate", formal)
case("twin computed, exit 0", rc == 0, text)
ok, out = check(twin, formal)
items = json.loads((INPUTS / "INPUT.json").read_text())["windows"]
n = sum(sum(s is not None for s in i["meta"]["slot_ids"]) - 1 for i in items)
case("Q-1 to Q-5 pass, same number of actions as the formal order ledger", ok and out["totals"]["actions"] == n == json.loads((formal / "ORDER_VERIFIED.json").read_text())["totals"]["actions"], out if not ok else out["totals"])
(twin / "ORDERCERT_VERIFIED.json").rename(ROOT / "keep.json")


def faulty(name, change, word, k=2, resum=True):
    """One stored window of the twin changed as a fault of the producer would have left it."""
    p = twin / "LEDGER.jsonl"
    keep = p.read_bytes()
    rows = [json.loads(x) for x in keep.decode().splitlines()]
    f = twin / rows[k]["file"]
    old = f.read_bytes()
    with np.load(io.BytesIO(old)) as x:
        a = {q: x[q] for q in x.files}
    side = json.loads(bytes(a.pop("side_json")).decode())
    change(a, side)
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(V.canon(side), dtype=np.uint8), **a)
    f.write_bytes(buf.getvalue())
    rows[k].update(sha256=hashlib.sha256(buf.getvalue()).hexdigest(), n_actions=len(a["o_slot"]))
    p.write_bytes("".join(json.dumps(r) + "\n" for r in rows).encode())
    good, why = check(twin, formal)
    case(name, not good and word in str(why), why)
    f.write_bytes(old)
    p.write_bytes(keep)


ROWS = ("traj", "probs", "kept_ids", "kept_traj", "top1", "a_type", "o_slot", "i_index")
LISTS = ("order_object_ids", "tensor_sha256", "post_ids", "post_ids_sha256")


def lose(a, s):
    for q in ROWS:
        a[q] = np.delete(a[q], 4, axis=0)
    for q in LISTS:
        s[q].pop(4)
    s.update(n_actions=len(a["o_slot"]), batches=[1] * len(a["o_slot"]))


def extra(a, s):
    for q in ROWS:
        a[q] = np.concatenate([a[q], a[q][-1:]])
    a["o_slot"][-1] += 1
    for q in LISTS:
        s[q].append(s[q][-1])
    s.update(n_actions=len(a["o_slot"]), batches=[1] * len(a["o_slot"]))


faulty("Q-1 one key missing: fails", lose, "Q-1")
faulty("Q-1 one key too many: fails", extra, "Q-1")
faulty("Q-2 two actions in one batch: fails", lambda a, s: s.__setitem__("batches", [2] + [1] * (s["n_actions"] - 2)), "Q-2")
faulty("Q-4 one field missing: fails", lambda a, s: a.pop("probs"), "Q-4")
faulty("Q-3 another checkpoint in one shard: fails", lambda a, s: s.__setitem__("checkpoint_sha256", "0" * 64), "checkpoint")
for name, change in (("Q-3 another checkpoint than the main certificate", lambda q: q["model"].__setitem__("checkpoint_sha256", "0")), ("Q-3 another input list", lambda q: q.__setitem__("cache_header_sha256", "0")),
                     ("Q-3 another program", lambda q: q["code"].__setitem__("mtr_adapter.py", "0"))):
    q = json.loads(CERT.read_text())
    change(q)
    (ROOT / "h.json").write_text(json.dumps(q))
    good, why = check(twin, formal, ROOT / "h.json")
    case(name + ": fails", not good and "Q-3" in str(why), why)

# Q-1 against the formal order ledger itself: one fed row recorded there with another digest
f2 = ROOT / "order_other"
shutil.copytree(formal, f2)
rows = [json.loads(x) for x in (f2 / "LEDGER.jsonl").read_text().splitlines()]
with np.load(f2 / rows[2]["file"]) as x:
    a = {q: x[q] for q in x.files}
s = json.loads(bytes(a.pop("side_json")).decode())
s["tensor_sha256"][4] = "0" * 64
buf = io.BytesIO()
np.savez(buf, side_json=np.frombuffer(V.canon(s), dtype=np.uint8), **a)
(f2 / rows[2]["file"]).write_bytes(buf.getvalue())
rows[2]["sha256"] = hashlib.sha256(buf.getvalue()).hexdigest()
(f2 / "LEDGER.jsonl").write_bytes("".join(json.dumps(r) + "\n" for r in rows).encode())
good, why = check(twin, f2)
case("Q-5 twin held against another formal order ledger: fails", not good and "Q-5" in str(why), why)
r = json.loads((twin / "RUN_IDENTITY.json").read_text())
keep = (twin / "RUN_IDENTITY.json").read_bytes()
r["certificate_of"]["LEDGER.jsonl"] = V.sha_file(f2 / "LEDGER.jsonl")
(twin / "RUN_IDENTITY.json").write_text(json.dumps(r))
good, why = check(twin, f2)
case("Q-1 one row of the formal order ledger was fed another input: fails", not good and "Q-1" in str(why), why)
r = json.loads(keep)
r["started_utc"] = "2026-01-01T00:00:00+00:00"
(twin / "RUN_IDENTITY.json").write_text(json.dumps(r))
good, why = check(twin, formal)
case("Q-5 twin started before the formal order ledger was verified: fails", not good and "Q-5" in str(why), why)
(twin / "RUN_IDENTITY.json").write_bytes(keep)
(twin / "READBACK.json").rename(ROOT / "rb.json")
good, why = check(twin, formal)
case("Q-5 twin without its own readback receipt: fails", not good and "Q-5" in str(why), why)
(ROOT / "rb.json").rename(twin / "READBACK.json")
good, why = check(twin, formal)
case("the twin as it was passes again", good, why if not good else why["totals"])
print("TEST_ORDERCERT_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
