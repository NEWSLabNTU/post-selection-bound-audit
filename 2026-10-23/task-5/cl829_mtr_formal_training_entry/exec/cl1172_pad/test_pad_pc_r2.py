"""PC test of pad_tail.py on the synthetic world of cl1123_zero/pc_world.py. usage: python -B test_pad_pc.py ROOT     (child: run RT FAULT OUT)
The stand-in model moves every trajectory by 2e-5 m in a batch of another size than 128; fault "neighbour" adds a number that depends on the next row of the batch."""
import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cl1123_zero"))
import pc_world as W

if sys.argv[1] == "run":
    rt, fault, dst = Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    sys.path.insert(0, str(rt.parent / "tree/tools"))
    _, b, z, ident = W.patch("noise_reg", rt, "none")
    if fault == "neighbour":
        class M(W.Model):
            def forward(self, agents, window, meta):
                p = super().forward(agents, window, meta)
                t = agents["obj_trajs_pos"][:, :, :, :2].sum(axis=(1, 2, 3))
                p["traj"] = p["traj"] + (W.np.roll(t, 1) % 7)[:, None, None, None].astype(W.np.float32)
                return p
        z.build_real = lambda runtime: (M(), ident, None)
    os.environ.update(LOOK_RUNTIME=str(rt), LOOK_STEP="400", LOOK_OUT=dst)
    sys.argv = sys.argv[:1]
    runpy.run_path(str(HERE / "pad_tail.py"), run_name="__main__")
    sys.exit(0)
ROOT = Path(sys.argv[1]).resolve()
ROOT.mkdir(parents=True)
W.build(ROOT)
RES = []


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).replace("\n", " ")[-400:], flush=True)


def go(fault):
    dst = ROOT / (fault + ".txt")
    e = dict(os.environ, **W.AMP)
    e["PYTHONPATH"] = str(ROOT / "tree/tools")
    r = subprocess.run([sys.executable, "-B", __file__, "run", str(ROOT / "rt"), fault, str(dst)], capture_output=True, text=True, env=e)
    rows = [(x.split(" ", 1)[0], json.loads(x.split(" ", 1)[1])) for x in dst.read_text().splitlines()] if dst.is_file() else []
    return r, rows


r, rows = go("none")
of = lambda k: [d for q, d in rows if q == k]
case("runs to its end", r.returncode == 0 and rows and rows[-1][0] == "PAD_END", r.stderr if r.returncode else rows[-1])
case("ZERO: 128 rows equal to the reference where the first formal batch has 128 rows, not where it is smaller", of("ZERO") and all((d["equal_rows_of_128"] == 128) == (d["first_formal_batch"] == 128) for d in of("ZERO")) and {d["first_formal_batch"] == 128 for d in of("ZERO")} == {True, False}, of("ZERO")[0])
case("POS and LIST: at 128 rows a row depends on itself alone, the stored last batch differs by 2e-5 m rounded to the float32 step (6.1e-5 m above 512 m)", of("POS") and of("LIST") and all(d["a_equals_b"] == d["a_equals_c"] == d["rows"] and d["stored_equals_a"] == 0 and 1e-5 < d["stored_against_a"]["six_m"] < 7e-5 for d in of("POS") + of("LIST")), of("POS")[0])
case("four arms per window with a last batch", len(of("POS")) == 4 * sum(d["last_batch"] > 0 for d in of("ZERO")))
case("FULL: reversed order gives the same rows", of("FULL") and all(d["equal_rows_of_128"] == 128 for d in of("FULL")))
t = of("COUNT")[0]
items = json.loads((ROOT / "rt/full_inputs/INPUT.json").read_text())["windows"]
n = [31 * len(i["meta"]["cand_ids"]) for i in items]
case("COUNT equals a count made here", t["n1_rows"] == sum(n) and t["n1_last_rows"] == sum(x % 128 for x in n) and t["n1_last_batches"] == sum(x % 128 > 0 for x in n), t)
r, rows = go("neighbour")
case("a model whose rows see their neighbour is found by POS, LIST and FULL", r.returncode == 0 and all(d["a_equals_b"] < d["rows"] for d in of("POS")) and any(d["a_equals_b"] < d["rows"] for d in of("LIST")) and all(d["equal_rows_of_128"] < 128 for d in of("FULL")), r.stderr[-300:] if r.returncode else of("POS")[0])
print("TEST_PAD_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)))
sys.exit(0 if all(RES) else 1)
