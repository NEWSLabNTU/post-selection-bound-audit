"""PC test of the change on 241: zero_queue.py with the programs installed now stops at a window of check R as on 12-14 11:32; then the two new programs are put in place, STOP_ALL is renamed and
the same instance is started again in the same work folder. Real command lines and environment of zero_queue.py; synthetic inputs, stand-in model whose last zero batches are 2 mm off.
usage: python -B test_resume_pc_r2.py ROOT"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = HERE.parent.parent
PKG = E / "cl1138_gpu1/build_03/pkg_241"
sys.path[:0] = [str(E / "cl1123_zero"), str(PKG)]
import pc_world_r2 as W
import zero_queue as Q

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
for n in ("cert_check.py", "host_check.py", "zero32.py", "order_ledger.py", "zero_share.py", "k_tags.py"):
    (RT / "tools" / n).unlink()
with open(RT / "tools/zero_n2_s06.py", "a", newline="\n") as f:
    f.write('''

# ---- stand-in of the PC test
import hashlib as _h
from pc_world_r2 import Model as _M
_rt = Path(__file__).resolve().parent.parent
INPUT_SHA, SELECTION_SHA = (_h.sha256((_rt / "full_inputs" / n).read_bytes()).hexdigest() for n in ("INPUT.json", "SELECTION.json"))
_ident = {"seed": b.SEED, "mode": "real", "checkpoint_sha256": CKPT_SHA, "epoch": 40, "mtr_source_sha256": "m", "nms_source_sha256": "n", "anchors_sha256": "a", "run_config_sha256": RUN_SHA,
          "entry_sha256": "e", "matmul_precision": "medium", "torch": b.torch.__version__}
build_real = lambda runtime: (_M((_rt / "FAULT").read_text().strip()), _ident, None)
''')
home, table, out = ROOT / "pkg", ROOT / "run_s06", ROOT / "out"
for p in (home, table, out):
    p.mkdir()
SWAP = {b"a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390": sha(RT / "full_inputs/INPUT.json").encode(), b"808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87": sha(RT / "formal/LEDGER.jsonl").encode()}


def put(src, name):
    raw = src.read_bytes()
    for k, v in SWAP.items():
        raw = raw.replace(k, v)
    (home / name).write_bytes(raw)


for p in PKG.glob("*.py"):
    put(p, p.name)
for n in ("zero_share.py", "verify_zero_seg.py"):
    put(HERE.parent / "v2" / n, n)
shutil.copyfile(RT / "formal/LEDGER.jsonl", home / "formal_LEDGER_s06.jsonl")
rows = b"zero 06 0 14\nzero 06 14 28\nzero 06 28 40\n"
(table / "TABLE.txt").write_bytes(rows)
shutil.copyfile(PKG / "claim_row.py", table / "claim_row.py")
CARD = subprocess.run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True, text=True).stdout.split()[0]


def conf(work):
    (ROOT / work).mkdir(exist_ok=True)
    return dict(json.loads((PKG / "CONFIG_241.json").read_text()), home=str(home), work=str(ROOT / work), out_root=str(out), floor_bytes=1, need_order=1, need_zero=1, gpu_uuid=CARD, python=sys.executable, claim_cmd=[sys.executable, "-I", "-B", str(table / "claim_row.py")],
                table_sha=hashlib.sha256(rows).hexdigest(), runtime={"06": str(RT)}, order={"06": str(out / "s06_order")}, zero={"06": str(out / "s06_zero")}, poll_s=.2, retry_s=.2, gap_s=.01, sample_s=None)


class Host(Q.Queue):
    def __init__(self, host, c):
        super().__init__(host, c)
        self.lines = []

    def free_mib(self):
        return 20000

    def env(self, seed, extra):
        return {**{k: v for k, v in os.environ.items() if not k.upper().startswith(("PYTHON", "CUDA", "CURVE"))}, **super().env(seed, extra)}

    def log(self, *a):
        self.lines.append(" ".join(str(x) for x in a))
        print("  Q", self.lines[-1][:300], flush=True)


(RT / "FAULT").write_text("top1\n")
a = Host("241g1", conf("run_1b"))
rc = a.main()
part = out / "s06_zero/zero/writing_241g1/seg_0000_0014"
case("programs of 13:25: stop at the first window whose Top-1 differs in the last batch, STOP_ALL written, as on 241", rc == 4 and "ZERO_CHECK_FAILED" in a.lines[-2] + a.lines[-1] and (table / "STOP_ALL").is_file() and part.is_dir() and not (part / "n1/LEDGER.jsonl").exists(), a.lines[-2])
first = {p.relative_to(part).as_posix(): sha(p) for p in part.rglob("*") if p.is_file()}
for n in ("zero_share.py", "verify_zero_seg.py"):
    (home / n).rename(home / n.replace(".py", "_v1.py"))
    put(HERE / n, n)
a = Host("241g1", conf("run_1b"))
rc = a.main()
case("new programs, STOP_ALL still there: the started row is finished (its claim is its own), no further row is taken", rc == 0 and (out / "s06_zero/zero/seg_0000_0014/SEG_VERIFIED.json").is_file() and "ZQ_NO_ROW STOPPED" in "\n".join(a.lines), a.lines[-1])
done = out / "s06_zero/zero/seg_0000_0014"
kept = [k for k, v in first.items() if (done / k).is_file() and sha(done / k) == v]
v = json.loads((done / "SEG_VERIFIED.json").read_text())
case("the windows computed before the stop were kept and not computed again; all windows verified, R NOT_PASSED, Top-1 counted in each", sorted(kept) == sorted(first) and len(first) >= 4 and v["totals"]["V_windows"] == 14
     and v["R"]["windows_not_passed"] == v["totals"]["R_windows"] == 14 and v["R_registered"] == "NOT_PASSED" and v["start_receipts_without_host"] == 0 and v["R"]["windows_top1_differs_in_last_batch"] == 14 and len(v["hosts"]) == 1, [len(first), v["R"], v["hosts"]])
(table / "STOP_ALL").rename(table / "STOP_ALL_lifted")
a = Host("241g1", conf("run_1b"))
rc = a.main()
segs = sorted(p.name for p in (out / "s06_zero/zero").glob("seg_*"))
case("STOP_ALL renamed, started again: the other rows follow, nothing of the first row is done twice", rc == 0 and segs == ["seg_0000_0014", "seg_0014_0028", "seg_0028_0040"] and len(list((ROOT / "run_1b/logs").glob("06_seg_0000_0014_0?.log"))) == 2, a.lines[-1])
import importlib.util
spec = importlib.util.spec_from_file_location("sum_zero_r2", HERE / "sum_zero_r2.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
ok, t = S.table([S.load(out / "s06_zero/zero" / s) for s in segs])
case("the summary reads the three placed segments", not ok and t["windows"] == 40 and t["windows_once_each"] and t["R_registered"] == "NOT_PASSED", {k: t[k] for k in ("windows", "R_windows_not_passed", "by_last_batch_rows")})
# Top-1 still stops everything
for p in ("run_s06_b", "out_b"):
    (ROOT / p).mkdir()
(ROOT / "run_s06_b/TABLE.txt").write_bytes(rows)
shutil.copyfile(PKG / "claim_row.py", ROOT / "run_s06_b/claim_row.py")
(RT / "FAULT").write_text("top1_full\n")
c = conf("run_1c")
c.update(claim_cmd=[sys.executable, "-I", "-B", str(ROOT / "run_s06_b/claim_row.py")], order={"06": str(ROOT / "out_b/s06_order")}, zero={"06": str(ROOT / "out_b/s06_zero")})
a = Host("241g1", c)
rc = a.main()
case("new programs, another Top-1 in a full batch: the queue stops at the window and writes STOP_ALL", rc == 4 and "R Top-1" not in a.lines[0] and "ZERO_CHECK_FAILED" in "\n".join(a.lines) and (ROOT / "run_s06_b/STOP_ALL").is_file(), a.lines[-2])
print("TEST_RESUME_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)))
sys.exit(0 if all(RES) else 1)
