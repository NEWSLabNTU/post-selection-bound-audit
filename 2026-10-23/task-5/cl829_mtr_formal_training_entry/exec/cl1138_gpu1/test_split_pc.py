"""PC test of split_cert32.py on made-up receipts: one case that must pass per checking host, and single-field changes that must be caught.   usage: python -I -B test_split_pc.py NEW_FOLDER"""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE, ROOT = Path(__file__).resolve().parent, Path(sys.argv[1])
ROOT.mkdir(parents=True)
RULE = [k * 5858 // 32 for k in range(32)]
zero = {k: 0 for k in ("a_type", "i_index", "kept_ids", "o_slot", "probs", "top1", "traj")}
on = lambda q: "139" if q < 3645 else "133"
PICKS = {"windows": [{"ordinal": q, "computed_on": on(q), "n_actions": 300 + q % 7} for q in RULE]}
MERGED = {"merged_parts": {"a_windows": 3645, "b_windows": 2213, "a_range": [0, 3644], "b_range": [3645, 5857]}, "part_A": {"host": "newslab-server139"}, "part_B": {"host": "newslab-server133"}}


def receipt(host):
    return {"packing": "certificate", "identity": {"seed": 20261008}, "host": host, "gpu_uuid": "GPU-test", "summary": {"mode": "real", "all_windows_bitwise_equal": True, "controls_failed_as_required": True},
            "windows": [dict(p, **{"pass": True, "one_action_per_call": True, "fed_inputs_equal": True, "kept_traj_bitwise": True, "rows_differing": dict(zero), "max_abs_diff": {"traj": 0.0, "probs": 0.0},
                                   "argmax_probs_flips": 0}) for p in PICKS["windows"]]}


n, good = 0, 0


def case(name, rc, want, change=None, host="newslab-server139", picks_after=None):
    global n, good
    n += 1
    r, p, m, d = receipt(host), copy.deepcopy(PICKS), copy.deepcopy(MERGED), ROOT / ("c%02d" % n)
    d.mkdir()
    if change:
        change(r, p, m)
    raw = json.dumps(p).encode()
    r["picks_sha256"] = hashlib.sha256(raw).hexdigest()
    (d / "picks.json").write_bytes(raw + (picks_after or b""))
    (d / "receipt.json").write_text(json.dumps(r))
    (d / "merged.json").write_text(json.dumps(m))
    x = subprocess.run([sys.executable, "-I", "-B", str(HERE / "split_cert32.py")] + [str(d / f) for f in ("receipt.json", "picks.json", "merged.json", "out.json")], capture_output=True, text=True)
    ok = x.returncode == rc and want in x.stdout and (d / "out.json").exists() == (rc != 3)
    good += ok
    print("CASE", "PASS" if ok else "FAIL", name, "| rc", x.returncode, "|", " / ".join(x.stdout.splitlines())[-330:], x.stderr[-300:])
    return json.loads((d / "out.json").read_text()) if rc != 3 and ok else None


def one_bit(q):
    def f(r, p, m):
        w = r["windows"][RULE.index(q)]
        w["rows_differing"]["traj"], w["pass"], w["max_abs_diff"]["traj"] = 1, False, 1e-7
        r["summary"]["all_windows_bitwise_equal"] = False
    return f


a = case("checked on 139, all equal: cross-host evidence is part B, 12 windows", 0, "SPLIT part B windows 12 equal 12")
b = case("checked on 133, all equal: cross-host evidence is part A, 20 windows", 0, "SPLIT part A windows 20 equal 20", host="newslab-server133")
for doc, part in ((a, "B"), (b, "A")):
    n += 1
    ok = bool(doc) and doc["cross_host_evidence_from_part"] == part and [doc["parts"][k]["other_host"] for k in "AB"] == [part == "A", part == "B"]
    good += ok
    print("CASE", "PASS" if ok else "FAIL", "the file names part", part, "as the cross-host one")
d = case("one row of a window of part B differs: exit 4, named in part B", 4, "SPLIT part B windows 12 equal 11", one_bit(3661))
n += 1
ok = bool(d) and d["parts"]["B"]["ordinals_differing"] == [3661] and d["parts"]["A"]["all_bitwise_equal"] and not d["all_32_bitwise_equal"]
good += ok
print("CASE", "PASS" if ok else "FAIL", "the differing window is written in part B and not in part A")
case("one row of a window of part A differs: exit 4", 4, "SPLIT part A windows 20 equal 19", one_bit(3478))
case("a window differs while the summary says all equal: refused", 3, "disagree", lambda r, p, m: r["windows"][3]["rows_differing"].update(probs=1))
case("a negative control was not found: exit 4", 4, "SPLIT_DIFFERS", lambda r, p, m: r["summary"].update(controls_failed_as_required=False))
case("the border of the parts is another one than in the window list: refused", 3, "names another host", lambda r, p, m: m["merged_parts"].update(a_windows=3700, b_windows=2158, a_range=[0, 3699], b_range=[3700, 5857]))
case("the parts leave a window out: refused", 3, "not two unbroken pieces", lambda r, p, m: m["merged_parts"].update(b_range=[3646, 5857], b_windows=2212))
case("31 windows: refused", 3, "not the 32 of the rule", lambda r, p, m: r["windows"].pop())
case("receipt of seed 07: refused", 3, "seed 20261007", lambda r, p, m: r["identity"].update(seed=20261007))
case("receipt of the formal packing: refused", 3, "not a real single-action check", lambda r, p, m: r.update(packing="formal"))
case("window list changed after the check: refused", 3, "another window list", picks_after=b" ")
case("checked on a third host: refused", 3, "neither or both", host="newslab-server-241")
print("TEST_SPLIT_PC", "ALL_PASS" if good == n else "FAIL", good, "of", n)
sys.exit(good != n)
