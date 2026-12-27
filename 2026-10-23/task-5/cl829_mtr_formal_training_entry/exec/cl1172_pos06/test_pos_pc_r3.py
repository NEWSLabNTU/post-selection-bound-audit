"""PC test of pos_queue.py and reserve_06.py: the installed programs of 241, noise_share.py of the positive arms, their own command lines and environment, synthetic inputs and
stand-in model as in cl1138_gpu1/fix_cert32_01/test_real_argv_pc.py. usage: python -B test_pos_pc.py ROOT"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = HERE.parent
G, PKG = E / "mtr_133_gap_20261211", E / "cl1138_gpu1/build_03/pkg_241"
sys.path[:0] = [str(E / "cl1123_zero"), str(PKG)]
import pc_world as W
import zero_queue as Q
import pos_queue as P

P.SEGS[:] = ["seg_0000_0014", "seg_0014_0028", "seg_0028_0040"]
ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
RES = []
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).replace("\n", " ")[-420:], flush=True)


W.build(ROOT, 40)
RT = ROOT / "rt"
for p in (ROOT / "tree").iterdir():
    shutil.copytree(p, RT / p.name)
with open(RT / "tools/zero_n2_s06.py", "a", newline="\n") as f:
    f.write('''

# ---- stand-in of the PC test
import hashlib as _h
import os as _os
from pc_world import Model as _M
_rt = Path(__file__).resolve().parent.parent
INPUT_SHA, SELECTION_SHA = (_h.sha256((_rt / "full_inputs" / n).read_bytes()).hexdigest() for n in ("INPUT.json", "SELECTION.json"))
_ident = {"seed": b.SEED, "mode": "real", "checkpoint_sha256": CKPT_SHA, "epoch": 40, "mtr_source_sha256": "m", "nms_source_sha256": "n", "anchors_sha256": "a", "run_config_sha256": RUN_SHA,
          "entry_sha256": "e", "matmul_precision": "medium", "torch": b.torch.__version__}
class _S(_M):
    def forward(self, *a):
        import time
        time.sleep(.02)
        p = super().forward(*a)
        if (_rt / "OTHER_CARD").exists():
            p["traj"] = p["traj"] + 1e-3
        return p
build_real = lambda runtime: (_S("none"), _ident, None)
''')
home = ROOT / "pkg"
home.mkdir()
SWAP = {b"a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390": sha(RT / "full_inputs/INPUT.json").encode(), b"808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87": sha(RT / "formal/LEDGER.jsonl").encode()}
for p in [PKG / n for n in ("zero32.py", "host_check.py", "noise_share.py")] + [G / "curves_s28/verify_curve_seg.py"]:
    raw = p.read_bytes()
    for k, v in SWAP.items():
        raw = raw.replace(k, v)
    (home / p.name).write_bytes(raw)
OTHER = ROOT / "OTHER_RUN"
CARD = subprocess.run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True, text=True).stdout.split()[0]   # host_check.py asks the host for its cards; nothing is computed on it


class Host(P.Pos):
    def __init__(self, c):
        self.lines = []
        super().__init__("241p0", c)

    def free_mib(self):
        return 20000

    def dense_alive(self):
        return OTHER.exists()

    def sample(self):
        return {}

    def env(self, seed, extra):
        return {**{k: v for k, v in os.environ.items() if not k.upper().startswith(("PYTHON", "CUDA", "CURVE"))}, **super().env(seed, extra)}

    def log(self, *a):
        self.lines.append(" ".join(str(x) for x in a))
        print("  Q", self.lines[-1][:300], flush=True)


def conf(tag, **more):
    for q in ("run_" + tag, "out_" + tag):
        (ROOT / q).mkdir(exist_ok=True)
    return dict({"home": str(home), "work": str(ROOT / ("run_" + tag)), "out_root": str(ROOT), "runtime": {"06": str(RT)}, "python": sys.executable, "gpu_uuid": CARD, "need_order": 0, "need_row": 0, "floor_bytes": 0,
                 "out": {"06": str(ROOT / ("out_" + tag))}, "repro": {"folder": str(ROOT / "stored/seg_0000_0014"), "set": "amp1_0p3m", "hi": 5}, "user": "x", "dense_pattern": "x", "sample_s": 3600,
                 "gap_s": 0, "retry_s": .2, "poll_s": .1, "yield_s": .05, "card_wait_max_s": 60}, **more)


def share(seg, idx, amp, lo, hi, led):
    h = Host(conf("make"))
    rc, p = h.run("make_%s" % led, "06", "noise_share.py", [RT, seg, "06", idx, amp, lo, hi, ROOT / "no_stop", ROOT / "led" / led])
    assert rc == 0, p.read_text()


# the stored row of another host, and the rows of the test in one piece
(ROOT / "stored").mkdir()
share(ROOT / "stored/seg_0000_0014", "1", "0.3", 0, 14, "stored")
r = subprocess.run([sys.executable, "-I", "-B", str(home / "verify_curve_seg.py"), str(RT), str(ROOT / "stored/seg_0000_0014"), "06", "1", "0.3"], capture_output=True, text=True)
assert r.returncode == 0, r.stdout
(ROOT / "whole").mkdir()
share(ROOT / "whole/seg_0014_0028", "3", "3.0", 14, 28, "whole")

rowsf = ROOT / "ROWS.json"
rowsf.write_text(json.dumps({"rows": [["06", "amp3_3p0m", "seg_0014_0028"], ["06", "amp3_3p0m", "seg_0028_0040"]]}))
a = Host(conf("a"))
case("rows asked before the check of the card: refused, nothing computed", a.main(["rows", str(rowsf), sha(rowsf)]) == 4 and "has not passed" in a.lines[-1] and not list((ROOT / "out_a").iterdir()), a.lines[-1])
a = Host(conf("a"))
rc = a.main(["check"])
c = json.loads((ROOT / "run_a/CHECK_PASS.json").read_text()) if rc == 0 else {}
case("check: 32-window zero check, then 5 windows of the positive arm equal to the stored ledger lines, shifted copy unequal", rc == 0 and c["pass"] and all(v["equal"] and v["shifted_copy_is_unequal"] for v in c["kinds"].values()), a.lines[-2])

(RT / "OTHER_CARD").write_text("x")
b_ = Host(conf("b"))
rc = b_.main(["check"])
case("a card that computes other numbers does not pass the 32 windows", rc == 4 and not (ROOT / "run_b/CHECK_PASS.json").exists(), b_.lines[-1])
(RT / "OTHER_CARD").rename(RT / "OTHER_CARD_off")
bad = ROOT / "stored_bad/seg_0000_0014"
shutil.copytree(ROOT / "stored/seg_0000_0014", bad)
led = bad / "n1b/LEDGER.jsonl"
old = led.read_bytes()
lines = [json.loads(x) for x in old.decode().splitlines()]
lines[2]["sha256"] = "0" * 64
led.write_bytes("".join(json.dumps(x, sort_keys=True, separators=(",", ":")) + "\n" for x in lines).encode())
d = Host(conf("c", repro={"folder": str(bad), "set": "amp1_0p3m", "hi": 5}))
case("a stored ledger that is not the verified one is refused", d.main(["check"]) == 4 and "not the verified one" in d.lines[-1], d.lines[-1])
s = bad / "SHA256SUMS.txt"
s.write_text(s.read_text().replace(hashlib.sha256(old).hexdigest(), sha(led)))
d = Host(conf("d", repro={"folder": str(bad), "set": "amp1_0p3m", "hi": 5}))
case("one shard of the positive arm that differs from the stored one: the card does not pass", d.main(["check"]) == 4 and "not bitwise equal" in d.lines[-1] and not (ROOT / "run_d/CHECK_PASS.json").exists(), d.lines[-1])

a = Host(conf("e", repro=None))
rc = a.main(["check"])
c = json.loads((ROOT / "run_e/CHECK_PASS.json").read_text()) if rc == 0 else {}
case("reference off, as on 241: the 32 windows alone, no positive program started", rc == 0 and c["pass"] and c["repro"] is None and not [p for p in (ROOT / "run_e/logs").iterdir() if "repro" in p.name], a.lines[-2])
a = Host(conf("a"))
case("another digest of the list: refused", a.main(["rows", str(rowsf), "0" * 64]) == 4 and "digest" in a.lines[-1])
e = ROOT / "ROWS_07.json"
e.write_text(json.dumps({"rows": [["07", "amp3_3p0m", "seg_0014_0028"]]}))
a = Host(conf("a"))
case("a row of another seed: refused", a.main(["rows", str(e), sha(e)]) == 4 and "not a list of rows of seed 06" in a.lines[-1])


def other():
    """The other run starts after two windows of the first row and is there for a second."""
    while not (ROOT / "run_a_with_reference").exists():
        time.sleep(.01)
    n1 = ROOT / "run_a/ledgers/06__amp3_3p0m__seg_0014_0028/n1/LEDGER.jsonl"
    while not (n1.is_file() and len(n1.read_text().splitlines()) >= 2):
        time.sleep(.01)
    OTHER.write_text("x")
    time.sleep(6)
    OTHER.rename(ROOT / "OTHER_RUN_gone")


threading.Thread(target=other, daemon=True).start()
shutil.move(str(ROOT / "run_a"), str(ROOT / "run_a_with_reference"))
shutil.copytree(ROOT / "run_e", ROOT / "run_a")   # the rows go on from the check as it is on 241
a = Host(conf("a", repro=None))
rc = a.main(["rows", str(rowsf), sha(rowsf)])
text = "\n".join(a.lines)
final = ROOT / "out_a/amp3_3p0m"
case("rows: both computed, checked and renamed", rc == 0 and sorted(p.name for p in final.glob("seg_*")) == ["seg_0014_0028", "seg_0028_0040"] and all((p / "SEG_VERIFIED.json").is_file() for p in final.glob("seg_*")), a.lines[-1])
runs = [x for x in a.lines if x.startswith("PQ_RUN 06__amp3_3p0m__seg_0014_0028")]
case("the other run was seen: the first row stopped at a window, waited and went on", "PQ_YIELD" in text and len(runs) == 2 and '"range_complete": false' in runs[0] and '"range_complete": true' in runs[1], runs)
same = all((final / "seg_0014_0028" / k / "LEDGER.jsonl").read_bytes() == (ROOT / "whole/seg_0014_0028" / k / "LEDGER.jsonl").read_bytes() for k in ("n1", "n1b"))
case("the interrupted row has the ledger bytes of the row in one piece", same)
before = sorted(p.name for p in (ROOT / "run_a/logs").iterdir())
a = Host(conf("a"))
case("started again: nothing computed again", a.main(["rows", str(rowsf), sha(rowsf)]) == 0 and before == sorted(p.name for p in (ROOT / "run_a/logs").iterdir()))

# the claim table: fcntl and uname do not exist on Windows; the lock itself is exercised on 241 (rehearse_reserve_241.sh)
sys.modules["fcntl"] = types.SimpleNamespace(flock=lambda *a: None, LOCK_EX=1, LOCK_NB=2)
os.uname = lambda: types.SimpleNamespace(nodename="pc")
import reserve_06 as R
T = ROOT / "table"
(T / "claims").mkdir(parents=True)
shutil.copyfile(G / "share_s34/SHARE_TABLE.txt", T / "SHARE_TABLE.txt")
tab = sha(T / "SHARE_TABLE.txt")
allrows = R.rows_of(T / "SHARE_TABLE.txt")
for k, x in enumerate(allrows[:36]):
    (T / "claims" / x).write_text("139-%d 139 x\n" % k)
rc, o = R.main(T, tab, "take", "8", "4")
free06 = [x for x in allrows[36:] if x.startswith("06__")]
case("take 8: the last eight free rows of seed 06", rc == 0 and ["__".join(x) for x in o["rows"]] == free06[-8:] and len(list((T / "claims").iterdir())) == 44 and o["free_of_06_left"] == free06[:-8], [free06, o["rows"]])
case("a second take is refused, as are too many rows and another table digest", R.main(T, tab, "take", "1", "0")[0] == 3 and R.main(T, "0" * 64, "take", "1", "0")[0] == 3)
rc, o = R.main(T, tab, "give_back", free06[-1], free06[-2])
case("give back: two rows free again, the claim files kept aside", rc == 0 and len(list((T / "claims").iterdir())) == 42 and len(list((T / "claims_given_back").iterdir())) == 2 and R.main(T, tab, "show")[1]["free_of_06"][-2:] == free06[-2:])
case("a row of 139 cannot be given back", R.main(T, tab, "give_back", allrows[0])[0] == 3 and len(list((T / "claims").iterdir())) == 42)
(T / "claims" / free06[-1]).write_text("x")
case("too few free rows for the ones that must stay: refused", R.main(T, tab, "take", "8", "40")[0] == 3)
print("TEST_POS_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)))
sys.exit(0 if all(RES) else 1)
