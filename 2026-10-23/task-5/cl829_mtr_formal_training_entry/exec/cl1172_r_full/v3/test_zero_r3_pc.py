"""PC tests of CL1123 (Z-1 to Z-5) on the synthetic world of pc_world.py: the programs that will run, one case that must pass and the
single-fault cases that must fail, per property.   usage: python -B test_zero_pc.py ROOT      (ROOT must not exist)"""
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np

NEW = Path(__file__).resolve().parent
sys.path.insert(0, str(NEW.parent.parent / "cl1123_zero"))
import pc_world_r2 as W
sys.path.insert(0, str(NEW))
import verify_zero_seg as V
assert Path(V.__file__).parent == NEW

ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
RES = []
LO, HI = 0, 14


def case(name, ok, note=""):
    RES.append(ok)
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).strip().replace("\n", " ")[-260:], flush=True)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


W.build(ROOT)
shutil.copyfile(NEW / "zero_share.py", ROOT / "tree/tools/zero_share.py")   # the program of CL1172 in the place of the installed one
RT = ROOT / "rt"
INPUTS, FORMAL = RT / "full_inputs", RT / "formal/LEDGER.jsonl"
CODE = {p.name: sha(p) for p in (ROOT / "tree/tools").glob("*.py")}
CODE.update({p.name: sha(p) for p in (ROOT / "tree" / W.WORK).glob("*.py")})
CODE = {k: CODE[k] for k in V.EXPECT_CODE}
case("test tree holds the same program bytes as EXPECT_CODE", CODE == V.EXPECT_CODE)


def zero(name, fault="none", formal=FORMAL, stop=None, lo=LO, hi=HI):
    seg = ROOT / name / ("seg_%04d_%04d" % (lo, hi))
    seg.parent.mkdir(exist_ok=True)
    rc, text = W.call(ROOT, "zero_share", fault, [RT, seg, "06", "zero", "0", lo, hi, stop or ROOT / "no_stop", ROOT / name / "ledgers"], {"ZERO_FORMAL_LEDGER": str(formal)})
    return seg, rc, text


def check(seg, formal=FORMAL):
    try:
        out = V.verify(INPUTS, seg, "06", formal, sha(formal), CODE, sha(INPUTS / "INPUT.json"))
        return True, out
    except (V.Bad, KeyError, ValueError) as exc:
        return False, exc


def rewrite(seg, kind, pick, change, formal=False):
    """Changes one stored shard and its ledger line, as a fault of the producer would have left them."""
    p = seg / kind / "LEDGER.jsonl"
    rows = [json.loads(x) for x in p.read_text().splitlines()]
    f = seg / kind / rows[pick]["file"]
    with np.load(f) as x:
        a = {k: x[k] for k in x.files}
    side = json.loads(bytes(a.pop("side_json")).decode())
    change(a, side)
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(V.canon(side), dtype=np.uint8), **a)
    f.write_bytes(buf.getvalue())
    rows[pick]["sha256"] = hashlib.sha256(buf.getvalue()).hexdigest()
    if "n_rows" in side:
        rows[pick]["n_rows"] = side["n_rows"]
    p.write_bytes("".join(json.dumps(r) + "\n" for r in rows).encode())


def copy(seg, name):
    d = ROOT / name / seg.name
    shutil.copytree(seg, d)
    for n in ("SEG_VERIFIED.json", "SHA256SUMS.txt"):
        (d / n).unlink()
    return d


seg, rc, text = zero("good")
case("zero ledgers computed, exit 0", rc == 0 and "ZERO_CHECK_FAILED" not in text, text)
ok, out = check(seg)
items = json.loads((INPUTS / "INPUT.json").read_text())["windows"][LO:HI]
want = (sum(32 + 31 * len(i["meta"]["cand_ids"]) for i in items), sum(31 * len(i["meta"]["cand_ids"]) for i in items))
case("Z-1 to Z-4 pass on the good segment, counts as enumerated here", ok and (out["totals"]["V_actions"], out["totals"]["R_rows"]) == want, out if not ok else json.dumps([out["totals"], out["R"]]))
case("R reports the 2e-5 m that another batch size makes", ok and 1e-5 < out["R"]["max_six_m"] < 4e-5 and out["R"]["six_above_1e-4"] == 0)
lines = [json.loads(x) for x in (seg / "CHECK.jsonl").read_text().splitlines()]
case("running check agrees with the check from the stored files", len(lines) == HI - LO and all(x["V"]["pass"] and x["R"]["pass"] for x in lines)
     and max(x["R"]["max_six_m"] for x in lines) == out["R"]["max_six_m"] and max(x["R"]["max_64_m"] for x in lines) == out["R"]["max_64_m"])

# Z-1 must fail
d = ROOT / "formal_bit"
shutil.copytree(RT / "formal", d)
rows = [json.loads(x) for x in (d / "LEDGER.jsonl").read_text().splitlines()]
with np.load(d / rows[5]["file"]) as x:
    a = {k: x[k] for k in x.files}
a["traj"][77].reshape(-1).view(np.uint32)[11] ^= 1
buf = io.BytesIO()
np.savez(buf, **a)
rows[5]["sha256"] = hashlib.sha256(buf.getvalue()).hexdigest()
(d / "LEDGER.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
s2, rc, text = zero("formal_one_bit", formal=d / "LEDGER.jsonl")
case("Z-1 one bit of one value of the formal ledger differs: run ends with exit 4 at that window", rc == 4 and "ZERO_CHECK_FAILED" in text and '"ordinal": 5' in text, text)
s2 = copy(seg, "stored_bit")
rewrite(s2, "n2", 3, lambda a, s: a["probs"][100].view(np.uint32).__setitem__(5, a["probs"][100].view(np.uint32)[5] ^ 1))
case("Z-1 one bit of one stored value differs: check fails", not check(s2)[0], check(s2)[1])
s2, rc, text = zero("live", fault="live_0p01m")
case("Z-1 amplitude 0.01 m instead of 0: exit 4", rc == 4, text)


def cut(a, s, j):
    for k in ("traj", "probs", "kept_ids", "top1", "a_type", "o_slot", "i_index"):
        a[k] = np.delete(a[k], j, axis=0)
    s["n_rows"], s["batches"] = len(a["top1"]), V.chunks(len(a["top1"]))


def twice(a, s, change=None):
    for k in ("traj", "probs", "kept_ids", "top1", "a_type", "o_slot", "i_index"):
        a[k] = np.concatenate([a[k], a[k][-1:]])
    if change:
        a["i_index"][-1] += 1
    s["n_rows"], s["batches"] = len(a["top1"]), V.chunks(len(a["top1"]))


for name, fn in (("Z-2 (and Z-1) one key missing", lambda a, s: cut(a, s, 60)), ("Z-2 one key twice", lambda a, s: twice(a, s)), ("Z-2 one key too many", lambda a, s: twice(a, s, 1))):
    s2 = copy(seg, name.split()[0] + name.split()[-1] + name.split()[2])
    rewrite(s2, "n2", 2, fn)
    ok2, why = check(s2)
    case(name + ": check fails at the keys", not ok2 and "key" in str(why), why)
s2 = copy(seg, "window_missing")
p = s2 / "n2/LEDGER.jsonl"
p.write_text("".join(x + "\n" for x in p.read_text().splitlines()[1:]))
case("Z-2 one window missing: check fails", not check(s2)[0], check(s2)[1])

# Z-3 under CL1172: V and Top-1 stop, the size of a difference is recorded
lines_r = [json.loads(x) for x in (seg / "R_WINDOWS.jsonl").read_text().splitlines()]
host = __import__("platform").node()
case("R_WINDOWS.jsonl: one line per window with N1 rows, rows of the last batch, flags, full batches equal to S0; host in the receipt; registered R passed",
     len(lines_r) == out["totals"]["R_windows"] and all(x["last_batch_rows"] == (x["rows"] % 128 or 128) and x["top1_same"] and not x["above_1e-4"] and x["pass"] and x["full_batches_max_64_m"] == 0.0 for x in lines_r)
     and out["hosts"] == [host] and out["R_registered"] == "PASS", lines_r[4])
case("the running check writes the same five fields for every window", all(x["R"]["last_batch_rows"] == y["last_batch_rows"] and x["R"]["max_six_m"] == y["max_six_m"] and x["R"]["above_1e-4"] == y["above_1e-4"] and x["R"]["above_1e-3"] == y["above_1e-3"]
     and x["R"]["top1_same"] == y["top1_same"] and x["R"]["max_prob"] == y["max_prob"] for x, y in zip([q for q in lines if "R" in q], lines_r)))
s2, rc, text = zero("run_top1", fault="top1")
ok2, out2 = check(s2)
nw = out["totals"]["R_windows"]
case("Top-1 differs in the last batches: the run goes on to the end, every window is counted and not passed, the segment is verified as NOT_PASSED", rc == 0 and "ZERO_CHECK_FAILED" not in text and '"range_complete": true' in text and ok2
     and out2["R"]["windows_top1_differs_in_last_batch"] == nw == out2["R"]["windows_not_passed"] and out2["R_registered"] == "NOT_PASSED", out2["R"] if ok2 else out2)
tl = [json.loads(x) for x in (s2 / "R_WINDOWS.jsonl").read_text().splitlines()] if ok2 else []
case("its window lines: the rows of the last batch, none of the full batches, the gap of the two largest probabilities", tl and all(x["last_batch_top1_differs"] == x["last_batch_rows"] and x["full_batches_top1_differs"] == 0 and 0 <= x["s0_gap_first_second"] < 1 for x in tl), tl[:1])
s2, rc, text = zero("run_top1_full", fault="top1_full")
case("Top-1 differs in a full batch: the run stops at the first window that has one (the third; the first two have 93 and 124 rows) with exit 4", rc == 4 and "ZERO_CHECK_FAILED" in text and '"stop_reason": "check failed: R Top-1"' in text and '"windows_this_process": 3,' in text, text)
s2, rc, text = zero("run_two_mm", fault="two_mm")
ok2, out2 = check(s2)
n_tail = sum(31 * len(i["meta"]["cand_ids"]) % 128 != 0 for i in items)
case("the last batches are 2 mm off in the six modes: the run goes on to the end (exit 0), every window is recorded as not passed, the segment is verified as NOT_PASSED",
     rc == 0 and "ZERO_CHECK_FAILED" not in text and '"range_complete": true' in text and ok2 and out2["R"]["windows_not_passed"] == n_tail == out2["totals"]["R_windows"] and out2["R_registered"] == "NOT_PASSED" and out2["R"]["max_full_batches_six_m"] == 0.0
     and '"r_windows_not_passed_this_process": %d' % n_tail in text, (out2["R"] if ok2 else out2))
mm = s2


def top1(a, s):
    a["top1"][50] = (int(a["top1"][50]) + 1) % 64


def two_mm(a, s):
    a["traj"][50, int(a["kept_ids"][50][3]), 7, 1] += 2e-3


def other_query(a, s):
    q = next(q for q in range(64) if q not in a["kept_ids"][50].tolist())
    a["traj"][50, q, 7, 1] += 2e-3


s2 = copy(seg, "top1")
rewrite(s2, "n1", 4, top1)
ok2, why = check(s2)
case("stored Top-1 of one row of a full batch changed, trajectories within tolerance: the segment check fails", not ok2 and str(why).startswith("R: Top-1"), why)


def top1_last(a, s):
    a["top1"][-1] = (int(a["top1"][-1]) + 1) % 64


s2 = copy(seg, "top1_last")
rewrite(s2, "n1", 4, top1_last)
ok2, out2 = check(s2)
case("stored Top-1 of the last row changed: verified, counted in one window, R NOT_PASSED", ok2 and out2["R"]["windows_top1_differs_in_last_batch"] == 1 == out2["R"]["windows_not_passed"] and out2["R_registered"] == "NOT_PASSED", out2 if not ok2 else out2["R"])
s2 = copy(seg, "two_mm")
rewrite(s2, "n1", 4, two_mm)
ok2, out2 = check(s2)
case("one stored value 2e-3 m off in a returned mode: verified, that one window is not passed, R NOT_PASSED", ok2 and out2["R"]["windows_not_passed"] == 1 and out2["R_registered"] == "NOT_PASSED" and 1.9e-3 < out2["R"]["max_six_m"] < 2.1e-3, out2 if not ok2 else out2["R"])
s2 = copy(seg, "other_query")
rewrite(s2, "n1", 4, other_query)
ok2, out2 = check(s2)
case("one stored value 2e-3 m off in a query that is not returned: recorded, the window passes as registered", ok2 and out2["R"]["windows_not_passed"] == 0 and 1.9e-3 < out2["R"]["max_64_m"] < 2.1e-3 and out2["R_registered"] == "PASS", out2 if not ok2 else out2["R"])
s2 = copy(seg, "half_mm")
rewrite(s2, "n1", 4, lambda a, s: a["traj"][50, int(a["kept_ids"][50][3]), 7].__iadd__(5e-4))
ok2, out2 = check(s2)
case("0.5 mm in one row: passes, counted above 1e-4 m", ok2 and out2["R"]["windows_above_1e-4"] == 1 and out2["R"]["windows_not_passed"] == 0 and 4e-4 < out2["R"]["max_six_m"] < 6e-4, out2 if not ok2 else out2["R"])

# Z-4 must fail
for name, kind in (("Z-4 N1 in other batches", "n1"), ("Z-4 N2 in other batches", "n2")):
    s2 = copy(seg, "batches_" + kind)
    rewrite(s2, kind, 4, lambda a, s: s.__setitem__("batches", [64] + V.chunks(s["n_rows"] - 64)))
    case(name + ": check fails", not check(s2)[0], check(s2)[1])
s2 = copy(seg, "code")
p = next(s2.glob("START_*.json"))
j = json.loads(p.read_text())
j["code"]["noise_curve.py"] = "0" * 64
p.write_text(json.dumps(j))
case("Z-4 another program digest in the START receipt: check fails", not check(s2)[0], check(s2)[1])
s2 = copy(seg, "ckpt")
rewrite(s2, "n1", 4, lambda a, s: s.__setitem__("checkpoint_sha256", "0" * 64))
case("Z-4 another checkpoint in one shard: check fails", not check(s2)[0], check(s2)[1])

# stop and resume
stop = ROOT / "STOP"
stop.write_text("x")
s3, rc, text = zero("resume", stop=stop)
case("stop file: exit 0, range not complete, no ledger in the segment", rc == 0 and '"range_complete": false' in text and not (s3 / "n2/LEDGER.jsonl").exists(), text)
stop.unlink()
s3, rc, _ = zero("resume", stop=stop, hi=HI)
led = ROOT / "resume/ledgers/n1/LEDGER.jsonl"
for n in ("n2", "n1"):
    (s3 / n / "LEDGER.jsonl").unlink()
led.write_text("".join(x + "\n" for x in led.read_text().splitlines()[:-1]))   # the process died between the two ledger lines of the last window
s3, rc, text = zero("resume", stop=stop)
same = all((s3 / n / "LEDGER.jsonl").read_bytes() == (seg / n / "LEDGER.jsonl").read_bytes() for n in ("n2", "n1"))
case("resumed run: same ledger bytes as the run in one piece, check passes", rc == 0 and same and check(s3)[0], text)

# Z-5, check K
ARGS = [("noise_reg", "0p1m", "0.1"), ("noise_reg", "n2_0p01m", "0.01"), ("noise_share", "n2_0p01m", "0.01"), ("noise_share", "1", "0.3"), ("noise_curve", "2", "1.0"), ("noise_curve", "3", "3.0")]


def k(name, prog, st, amp, fault=None):
    s = ROOT / "k" / name
    s.parent.mkdir(exist_ok=True)
    rc, text = W.call(ROOT, "k_run", "none", [prog, RT, s, "06", st, amp, LO, HI] + ([fault] if fault else []))
    import subprocess
    r = subprocess.run([sys.executable, "-I", "-B", str(W.HERE / "k_tags.py"), "read", str(INPUTS), str(s), "06", st, amp, str(LO), str(HI), str(ROOT / "k" / (name + ".json"))], capture_output=True, text=True)
    return rc, text, r.returncode, r.stdout + r.stderr


for n, (prog, st, amp) in enumerate(ARGS):
    rc, text, rr, rt = k("%d_%s_%s" % (n, prog, st), prog, st, amp)
    info = [x for x in text.splitlines() if x.startswith("K_RUN")]
    case("Z-5 %s set %s: every key returns its tag" % (prog, st), rc == 0 and rr == 0 and bool(info) and '"unknown": 0' in info[0], rt if rc == 0 else text)
r = json.loads((ROOT / "k/0_noise_reg_0p1m.json").read_text())["arms"]["n1 0.1"]
case("Z-5 later batches and partial tails are in the comparison", r["rows_in_later_batches"] > 0 and r["rows_in_partial_tails"] > 0, r)
for fault in ("swap", "tail"):
    rc, text, rr, rt = k("fault_" + fault, "noise_reg", "0p1m", "0.1", fault)
    case("Z-5 %s: check fails" % {"swap": "two rows of one batch exchanged", "tail": "tail batch dropped"}[fault], rc == 0 and rr == 4, rt)
# the sums per seed and per host
import sum_zero_r2 as S
real = [S.load(seg), S.load(mm)]
case("a segment folder is read with its lines; the one with 2 mm is NOT_PASSED in the table", S.table(real[:1])[1]["R_registered"] == "PASS" and S.table(real[1:])[1]["R_registered"] == "NOT_PASSED" and S.table(real[1:])[1]["R_windows_not_passed"] == n_tail)
d = copy(seg, "lines_changed")
check(d)
p = d / "R_WINDOWS.jsonl"
p.write_text(p.read_text().replace('"above_1e-3": false', '"above_1e-3": true', 1))
try:
    S.load(d)
    refused = False
except SystemExit as exc:
    refused = "REFUSED" in str(exc)
case("a changed line of R_WINDOWS.jsonl is refused", refused)
base, lines0 = real[0][0], real[0][1]
part = lambda x, y, h, tot, rows: (dict(base, range=[x, y], hosts=[h], totals=dict(base["totals"], **tot)), rows)
none = dict(V_windows=0, V_windows_bitwise_equal=0, V_actions=0, R_rows=0, R_windows=0)
eight = [part(x, x + 750, "139" if x % 1500 else "133", none, []) for x in range(0, 5250, 750)] + [part(5250, 5858, "133", S.WANT, lines0 + real[1][1])]
done, t = S.table(eight)
case("eight segments of two hosts: complete, and not passed because of the windows of one segment", done and t["R_registered"] == "NOT_PASSED" and t["R_windows_not_passed"] == n_tail and t["windows_once_each"], t)
case("the windows are counted in one class of last-batch rows each", sum(v[0] for v in t["by_last_batch_rows"].values()) == len(lines0) * 2 and sum(v[1] for v in t["by_last_batch_rows"].values()) == n_tail, t["by_last_batch_rows"])
case("one segment missing, or one twice: not complete", not S.table(eight[1:])[0] and not S.table(eight + eight[:1])[0])
print("TEST_ZERO_R2_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
