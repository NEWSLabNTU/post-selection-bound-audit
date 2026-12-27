"""PC test: the queue of 241 with the installed programs, started by zero_queue.py itself with its own arguments and environment (no wrapper in between, unlike
cl1123_zero/test_queue_pc.py, whose wrapper cut the arguments before the import and so hid the fault of 12-14 07:21). Inputs and model are synthetic: the stand-in is
appended to the seed module zero_n2_s06.py, the two digests of real files in the programs are replaced by those of the synthetic files; nothing else is changed.
  1 installed cert_check.py: stops as on 241   2 the new cert_check.py put in its place, same work folder, started again: goes on from the stop to the end
usage: python -B test_real_argv_pc.py ROOT"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
E, PKG = HERE.parent.parent, HERE.parent / "build_03/pkg_241"
sys.path[:0] = [str(E / "cl1123_zero"), str(PKG)]
import pc_world as W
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
for n in ("cert_check.py", "host_check.py", "zero32.py", "order_ledger.py", "zero_share.py", "k_tags.py"):   # in production these lie in the package folder alone
    (RT / "tools" / n).unlink()
with open(RT / "tools/zero_n2_s06.py", "a", newline="\n") as f:
    f.write('''

# ---- stand-in of the PC test
import hashlib as _h
from pc_world import Model as _M
_rt = Path(__file__).resolve().parent.parent
INPUT_SHA, SELECTION_SHA = (_h.sha256((_rt / "full_inputs" / n).read_bytes()).hexdigest() for n in ("INPUT.json", "SELECTION.json"))
_ident = {"seed": b.SEED, "mode": "real", "checkpoint_sha256": CKPT_SHA, "epoch": 40, "mtr_source_sha256": "m", "nms_source_sha256": "n", "anchors_sha256": "a", "run_config_sha256": RUN_SHA,
          "entry_sha256": "e", "matmul_precision": "medium", "torch": b.torch.__version__}
build_real = lambda runtime: (_M("none"), _ident, None)
''')
h = json.loads((RT / "formal/HEADER.json").read_text())
(RT / "ref_cert/MAIN_CERT_HEADER.json").write_text(json.dumps(dict(h, packing="certificate", batch_size=1)))
home, work, out = ROOT / "pkg", ROOT / "run_s06", ROOT / "out"
for p in (home, work, out):
    p.mkdir()
SWAP = {b"a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390": sha(RT / "full_inputs/INPUT.json").encode(), b"808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87": sha(RT / "formal/LEDGER.jsonl").encode()}
swapped = {}
for p in PKG.glob("*.py"):
    raw = p.read_bytes()
    swapped[p.name] = sum(raw.count(k) for k in SWAP)
    for k, v in SWAP.items():
        raw = raw.replace(k, v)
    (home / p.name).write_bytes(raw)
print("DIGESTS_REPLACED", {k: v for k, v in swapped.items() if v})
(home / "formal_HEADER_s06.json").write_text(json.dumps(h))
shutil.copyfile(RT / "FIELDS.json", home / "FORMAL_SHARD_FIELDS.json")
shutil.copyfile(RT / "formal/LEDGER.jsonl", home / "formal_LEDGER_s06.jsonl")
table = b"order 06\nzero 06 0 14\nzero 06 14 28\nzero 06 28 40\n"
(work / "TABLE.txt").write_bytes(table)
shutil.copyfile(PKG / "claim_row.py", work / "claim_row.py")
card = subprocess.run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True, text=True).stdout.split()[0]
C = json.loads((PKG / "CONFIG_241.json").read_text())
C.update(home=str(home), work=str(work), out_root=str(out), floor_bytes=1, need_order=1, need_zero=1, gpu_uuid=card, python=sys.executable, claim_cmd=[sys.executable, "-I", "-B", str(work / "claim_row.py")],
         table_sha=hashlib.sha256(table).hexdigest(), runtime={"06": str(RT)}, ref_cert={"06": str(RT / "ref_cert")}, order={"06": str(out / "s06_order")}, ordercert={"06": str(out / "s06_ordercert")},
         zero={"06": str(out / "s06_zero")}, poll_s=0.2, retry_s=0.2, gap_s=0.01, sample_s=None)


class Host(Q.Queue):   # the card reading alone is replaced: the PC test needs no card
    def __init__(self, c):
        super().__init__("241", c)
        self.lines = []

    def free_mib(self):
        return 20000

    def env(self, seed, extra):   # Windows only: nvidia-smi gives nothing without the system's own variables; those of the queue stay as they are
        return {**{k: v for k, v in os.environ.items() if not k.upper().startswith(("PYTHON", "CUDA", "CURVE"))}, **super().env(seed, extra)}

    def log(self, *a):
        self.lines.append(" ".join(str(x) for x in a))
        print("  Q", self.lines[-1][:260], flush=True)


assert sha(home / "cert_check.py") == sha(HERE / "cert_check_v1.py")
a = Host(C)
rc = a.main()
text = "\n".join(a.lines)
formal = out / "s06_order/ledger"
case("installed version: the queue stops where 241 stopped, with the same words, after the formal order ledger", rc == 4 and "ZQ_STOP 06_cert32 ended with 3 without a result: NOISE_REFUSED unknown seed" in text and
     "ZQ_STEP_END 06_order_formal rc 0" in text and not list((out / "s06_ordercert").iterdir()), a.lines[-2])
case("the formal order ledger is complete and verified at that point", (formal / "ORDER_VERIFIED.json").is_file() and (formal / "READBACK.json").is_file())
keep = {p.relative_to(formal).as_posix(): sha(p) for p in formal.rglob("*") if p.is_file()}
(home / "cert_check.py").rename(home / "cert_check_v1_099ad915.py")
shutil.copyfile(HERE / "cert_check.py", home / "cert_check.py")
q = Host(C)
rc = q.main()
text, logs = "\n".join(q.lines), sorted(p.name for p in (work / "logs").iterdir())
twin = out / "s06_ordercert/ledger"
case("new version, started again in the same work folder: ends with 0, all four rows done", rc == 0 and len(list((work / "state").glob("*.done"))) == 4 and "ZQ_DONE" in text, q.lines[-1])
case("the formal order ledger was neither computed again nor changed", keep == {p.relative_to(formal).as_posix(): sha(p) for p in formal.rglob("*") if p.is_file()} and [x for x in logs if "order_formal" in x] == ["06_order_formal_01.log"], logs)
r = json.loads((out / "s06_ordercert/cert32_241_01/CERT32_RESULT.json").read_text())
case("the check of single actions: 32 windows equal, both negative controls found, receipt accepted", r["summary"]["all_windows_bitwise_equal"] and r["summary"]["controls_failed_as_required"] and r["summary"]["windows"] == 32 and
     json.loads((out / "s06_ordercert/HOST_CHECK_certificate_241.json").read_text())["pass"], r["summary"])
case("certificate twin computed, read back and verified by the program's own command line", (twin / "ORDERCERT_VERIFIED.json").is_file() and "ZQ_VERIFIED 06_verify_ordercert ORDERCERT_VERIFIED" in text)
segs = sorted(p.name for p in (out / "s06_zero/zero").glob("seg_*"))
case("three zero segments computed, verified by the program's own command line and placed", segs == ["seg_0000_0014", "seg_0014_0028", "seg_0028_0040"] and all((out / "s06_zero/zero" / s / "SEG_VERIFIED.json").is_file() for s in segs), segs)
# a real difference must still stop the twin: one bit of one reference action
ref = RT / "ref_cert"
import io
import numpy as np
picks = json.loads((ref / "CERT_WINDOWS_32.json").read_text())
f = ref / picks["windows"][17]["file"]
with np.load(io.BytesIO(f.read_bytes())) as x:
    d = {k: x[k] for k in x.files}
d["probs"][-1].view(np.uint32)[9] ^= 1
buf = io.BytesIO()
np.savez(buf, **d)
f.write_bytes(buf.getvalue())
picks["windows"][17]["sha256"] = hashlib.sha256(buf.getvalue()).hexdigest()
(ref / "CERT_WINDOWS_32.json").write_text(json.dumps(picks))
D = dict(C, ordercert={"06": str(ROOT / "out_bit")}, work=str(ROOT / "run_bit"))
(ROOT / "out_bit").mkdir()
(ROOT / "run_bit").mkdir()
t = Host(D)
try:
    t.host_check("06", "certificate", ROOT / "out_bit")
    case("one bit of one action differs: the twin is not opened", False, "no stop")
except Q.Stop as exc:
    case("one bit of one action differs: the twin is not opened", "H-2 seed 06" in str(exc) and not (ROOT / "out_bit/ledger").exists(), exc)
print("TEST_REAL_ARGV_PC", sum(RES), "of", len(RES), "ALL_PASS" if all(RES) else "FAIL")
sys.exit(0 if all(RES) else 1)
