"""PC rehearsal of s08_run.py with the real programs of the rows (zero_queue.py, zero32.py, host_check.py, zero_share.py, verify_zero_seg.py) on the synthetic world of pc_world.py:
stand-in model, seed 06 in the place of seed 08, segments of a few windows.   usage: python -B test_s08_run_pc.py NEW_FOLDER"""
import hashlib
import json
import shutil
import sys
import threading
import time
from pathlib import Path

H = Path(__file__).resolve().parent
E = H.parent.parent
sys.path[:0] = [str(H), str(E / "cl1123_zero")]
import pc_world as W
import s08_run as M

ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
RES = []
W.build(ROOT, 40)
RT = ROOT / "rt"
IN_SHA = hashlib.sha256((RT / "full_inputs/INPUT.json").read_bytes()).hexdigest()
CODE = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in list((ROOT / "tree/tools").glob("*.py")) + list((ROOT / "tree" / W.WORK).glob("*.py"))}
RUN = "import json, os, subprocess, sys\nf = json.load(open(%r)).get(%r, 'none')\nos.environ['PYTHONPATH'] = %r\nsys.exit(subprocess.call([sys.executable, '-B', %r, 'call', %r, f, %r] + sys.argv[1:]))\n"
VERIFY = ("import sys\nfrom pathlib import Path\nsys.path.insert(0, %r)\nimport verify_zero_seg as Z\na = sys.argv[1:]\ntry:\n    print('OK', Z.verify(Path(a[0]), Path(a[1]), a[2], Path(a[3]), Z.sha_file(a[3]), {k: v for k, v in %r.items() if k in Z.EXPECT_CODE}, %r))\n"
          "except Z.Bad as e:\n    print('VERIFY_FAILED', e)\n    sys.exit(3)\n") % (str(W.HERE), CODE, IN_SHA)
ROWS = ["zero 06 0 14", "zero 06 14 28", "zero 06 28 40"]


class Host(M.Q.Queue):
    lines = []

    def free_mib(self):
        return 20000

    def log(self, *a):
        Host.lines.append(" ".join(str(x) for x in a))


def run(name, doc, fault="none", late=False, limit=60):
    """doc: what is put into ROWS_S08.json (None: no file comes); late: only after the run said that it waits for rows"""
    d = ROOT / name
    home, work, out = d / "pkg", d / "run_s08", d / "out"
    for p in (home, work, out):
        p.mkdir(parents=True)
    (home / "FAULTS.json").write_text(json.dumps({"zero32": fault}))
    for p in ("zero32", "host_check", "zero_share"):
        (home / (p + ".py")).write_text(RUN % (str(home / "FAULTS.json"), p, str(ROOT / "tree/tools"), str(ROOT / "tree/tools/pc_world.py"), p, str(RT)))
    (home / "verify_zero_seg.py").write_text(VERIFY)
    shutil.copyfile(RT / "formal/LEDGER.jsonl", home / "formal_LEDGER_s06.jsonl")
    shutil.copyfile(W.HERE / "claim_row.py", work / "claim_row.py")
    c = {"home": str(home), "work": str(work), "share_log": None, "out_root": str(out), "floor_bytes": 1, "need_order": 1, "need_zero": 1, "gpu_uuid": "GPU-A", "user": "x", "dense_pattern": None, "zero_check": True,
         "claim_cmd": [sys.executable, "-I", "-B", str(work / "claim_row.py")], "python": sys.executable, "runtime": {"06": str(RT)}, "order": {"06": str(out / "s08_check")}, "zero": {"06": str(out / "s08_zero")},
         "move_seed": "06", "move_rows": ROWS, "rows_file": str(d / "ROWS_S08.json"), "rows_limit_s": limit, "poll_s": 0.2, "retry_s": 0.2, "gap_s": 0.01, "table_sha": "x"}
    Host.lines = []
    put = lambda: doc is not None and (d / "ROWS_S08.json").write_bytes(doc if isinstance(doc, bytes) else json.dumps(doc).encode())
    def later():
        while late and not any(x.startswith("S08_WAITS_FOR_ROWS") for x in Host.lines):
            time.sleep(.2)
        put()
    t = threading.Thread(target=later)
    t.start()
    rc = M.main(c, Host)
    t.join()
    return rc, list(Host.lines), sorted(p.name for p in out.glob("s08_zero/zero/seg_*"))


def case(name, ok, lines):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", " / ".join(lines[-2:])[-420:], flush=True)


doc = lambda rows: {"rows": rows, "claims": {r: "241-s08-1 241 2026-12-14T15:00:00+0800" for r in rows}}
word = lambda lines, w: next((k for k, x in enumerate(lines) if x.startswith(w)), None)
rc, lines, segs = run("two", doc(ROWS[1:]), late=True)
made = ROOT / "two/out/s08_zero/zero"
case("check passes, then it waits, two reserved rows come: these two are computed and verified, the third row is not", rc == 0 and segs == ["seg_0014_0028", "seg_0028_0040"] and all((made / s / "SEG_VERIFIED.json").is_file() for s in segs)
     and word(lines, "ZQ_STEP 06_zero32") < word(lines, "S08_CHECK_PASS") < word(lines, "S08_WAITS_FOR_ROWS") < word(lines, "S08_ROWS ") < word(lines, "ZQ_STEP 06_seg_0014_0028_hostcheck") < word(lines, "ZQ_STEP 06_seg_0014_0028 ")
     and sum(x.startswith("ZQ_STEP 06_zero32") for x in lines) == 1, lines)
rc, lines, segs = run("bit", doc(ROWS), fault="one_bit")
case("one bit of one action differs in the 32-window check: the run ends before it looks at any row list, nothing is computed", rc == 4 and not segs and word(lines, "S08_ROWS") is None and word(lines, "ZQ_CLAIMED") is None and "S08_CHECK_NOT_PASSED" in lines[-1], lines)
rc, lines, segs = run("none", doc([]))
case("a row list without a row (another host had them all): nothing is started, exit 0", rc == 0 and not segs and "S08_NO_ROWS" in lines[-1] and word(lines, "ZQ_CLAIMED") is None, lines)
rc, lines, segs = run("never", None, limit=1)
case("no row list until the limit: nothing is started, exit 5", rc == 5 and not segs and "S08_ROWS_LIMIT" in lines[-1], lines)
for name, d in (("foreign", doc(["zero 07 0 750"])), ("twice", doc([ROWS[0], ROWS[0]])), ("other_owner", {"rows": [ROWS[0]], "claims": {ROWS[0]: "133-5 133 2026-12-14T15:00:00+0800"}}), ("no_claim", {"rows": [ROWS[0]], "claims": {}}), ("half", b'{"rows": [')):
    rc, lines, segs = run("bad_" + name, d)
    case("row list refused (%s): nothing is started, exit 3" % name, rc == 3 and not segs and "S08_ROWS_REFUSED" in lines[-1] and word(lines, "ZQ_CLAIMED") is None, lines)
print("TEST_S08_RUN_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
