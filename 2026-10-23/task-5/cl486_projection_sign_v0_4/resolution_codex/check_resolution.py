"""CL486 offline audit. Run with python -B; stdout only, no reader/driver imports."""
import hashlib
import json
import math
import platform
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
V4 = ROOT / "cl486_projection_sign_v0_4"
V3 = ROOT / "cl485_projection_sign_v0_3"
C474 = ROOT / "cl474_projection_sign_deletion_minade6"
WOMD = ROOT / "cl436_womd_reader_implementation/code/womdr"
CORE = C474 / "code/cl474_core.py"
RUN = C474 / "code/cl474_run.py"
C240 = ROOT / "cl240_placebo_truth_and_round2/code/cl240_core.py"
RESULT = C474 / "RESULTS_CL474.json"
CAND = V4 / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md"
OLD = V3 / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_3_CANDIDATE.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digests(doc):
    dispatch = V4 / "DISPATCH_CODEX_RESOLUTION_CHECK_v0_4.md"
    assert sha(dispatch) == "39c3641ed722665eefa2d5e68cc08dc78cf339df1ada0e9a9fa6c6cc488cb0d1"
    print("dispatch", sha(dispatch), "MATCH")
    print("reviewed candidate", sha(CAND))
    paths = [V3 / name / "REVIEW_PREFREEZE_v0_3.md" for name in ("review_codex", "review_fable52")]
    paths += [CORE, RUN, C474 / "code/report.py", C240,
              ROOT / "cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md",
              ROOT / "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
              RESULT]
    literals = re.findall(r"\b[0-9a-fA-F]{64}\b", doc)
    assert len(literals) == len(paths)
    for literal, path in zip(literals, paths):
        actual = sha(path)
        print(actual, path.relative_to(ROOT).as_posix(), "MATCH" if actual == literal else "FAIL")
        assert actual == literal
    prefix, = re.findall(r"`([0-9a-f]+)…`", doc)
    assert sha(OLD).startswith(prefix)
    print(sha(OLD), OLD.name, "prefix MATCH", prefix)


def citations(doc):
    # Include bare :ranges and comma continuations within a citation.
    files = {p.name: p for p in (CORE, RUN, WOMD / "seed_main.py", WOMD / "item12.py")}
    checks = {
        "11-16": ("np.argmin", "ade[row, top] =="),
        "19-38": ("gain6 =", "best != best[s0]", "unit(winner[s0] - y)", "np.einsum"),
        "138": ('int(wq[w]["L_w"])',),
        "70-79": ("np.sign(d[mask])", "np.sign(g[mask])"),
        "108-111": ("np.abs(d) > cut", "keep & switch"),
        "113-124": ("switch_rate=", "magnitude_motion=", "self.sign"),
        "28": ("1000.", "xy - xy[s0]", ".mean(axis=-1).mean(axis=-1)"),
        "129-130": ("len(pool) == 0", "raise RuntimeError"),
        "285-291": ("'truth': truth", "h.run(seed_ctx)"),
        "54-58": ("IN.Ledger", "ledger.load(w)"),
        "71-73": ("Y0[i] - E[i]", "C.donor_pools"),
        "89-91": ("len(pools[i])", "int(lex[w])", "rng.integers"),
    }
    seen = []
    for md_line, line in enumerate(doc.splitlines(), 1):
        for span in re.findall(r"`([^`]+)`", line):
            match = re.fullmatch(r"(?:(?:womdr/)?([\w.]+\.py))?:(\d+(?:-\d+)?(?:, \d+(?:-\d+)?)*)", span)
            if not match:
                continue
            if match[1]:
                path = files[match[1]]
            else:
                # Both abbreviated citations follow an explicit cl474_core reference.
                assert path == CORE
            lines = path.read_text(encoding="utf-8").splitlines()
            for spec in match[2].split(", "):
                ends = list(map(int, spec.split("-")))
                first, last = ends[0], ends[-1]
                excerpt = "\n".join(lines[first - 1:last])
                assert all(token in excerpt for token in checks[spec])
                print(f"v0.4:{md_line} -> {path.name}:{spec}  MATCH")
                for n in range(first, last + 1):
                    print(f"{n:3} | {lines[n-1]}")
                seen.append(spec)
    assert sorted(seen) == sorted(checks)


def bounds(doc):
    intervals = re.findall(r"\[(0\.\d+), (0\.\d+)\]", next(
        line for line in doc.splitlines() if "L lies in" in line))
    data = json.loads(RESULT.read_text(encoding="utf-8"), parse_float=F)
    assert len(intervals) == len(data["seeds"]) == 3
    for seed, interval in zip(sorted(data["seeds"]), intervals):
        sign = data["seeds"][seed]["metrics"]["min6"]["delete"]["sign"]["1"]
        for part in ("all", "switch"):
            cell = sign[part]
            n, hit, maj = cell["actions"], cell["action"]["hit"], cell["action"]["majority"]
            h, b = round(n * hit), round(n * maj)
            pairs = [F(h - p, n - p) for p in (b, n - b)]
            assert all(0 <= rate <= 1 for rate in pairs)
            print(seed, part, f"N={n} hit={float(hit)!r} majority={float(maj)!r} H={h} B={b}")
            print("  P -> loss_hits/losses -> L:", ", ".join(
                f"{p} -> {h-p}/{n-p} -> {float(rate):.12f}" for p, rate in zip((b, n-b), pairs)))
            if part == "all":
                lo, hi = map(F, interval)
                assert (10000*lo, 10000*hi) == (math.floor(10000*min(pairs)), math.ceil(10000*max(pairs)))
                assert all(lo <= x <= hi for x in pairs)
                print("  outward to 4 decimals and both contained: PASS", *interval)
    print("pooled magnitude-motion seed mean", float(data["seed_mean"]["min6"]["delete"]["magnitude_motion"]))


def geometry():
    # Import the two verified arithmetic modules only. Inputs below are constructed here.
    sys.path[:0] = [str(CORE.parent), str(C240.parent)]
    import cl474_core as k
    assert Path(k.__file__).resolve() == CORE and Path(k.C.__file__).resolve() == C240
    rng = np.random.default_rng(486)
    b = rng.normal(size=(512, 30, 2))
    a = rng.normal(size=b.shape)
    b[::2, ::5] = 0
    norm = lambda x: np.linalg.norm(x, axis=-1)
    u = k.unit(b)
    grad = ((a-b)*u).sum(axis=-1)
    slack = norm(a) - norm(b) - grad
    d = 1000*(norm(b).mean(axis=1) - norm(a).mean(axis=1))
    g = -1000*grad.mean(axis=1)
    assert np.all(slack >= -1e-12) and np.allclose(slack[norm(b)==0], norm(a)[norm(b)==0])
    assert np.allclose(g-d, 1000*slack.mean(axis=1)) and np.all(d <= g+1e-10)
    assert np.all(g[d>0]>0) and np.all(d[g<0]<0)
    assert np.array_equal(g[d<0]<0, (g-d)[d<0]<-d[d<0])
    print("512 x 30 frames, zero baseline frames", int((norm(b)==0).sum()),
          "subgradient, rearrangement, mean, gap, sign implications: PASS")
    # Repeated planar frames; six identical modes per row.
    y = np.zeros((30, 2))
    traj = np.broadcast_to(np.array([[1.,0.], [0.,0.], [1.,1.]])[:,None,None,:], (3,6,30,2)).copy()
    _, fields = k.window_fields(traj, np.ones((3,6)), y, 0)
    d, delta, _, u = fields["min6"]
    g = k.project(delta, u)
    assert d[1]>1 and g[1]>0 and d[2]<-1 and g[2]==0
    print("own zero-loss example (D,g) mm:", list(zip(d[1:].tolist(),g[1:].tolist())),
          "L=0, TPR=1, FPR=0, J_own=1")
    b = np.repeat((2.**(np.arange(30)%10)/64)[:,None], 2, axis=1)
    a = b[np.random.default_rng(7).permutation(30)]
    traj = np.repeat(np.stack([b,a])[:,None],6,axis=1).astype(np.float32)
    _, fields = k.window_fields(traj, np.ones((2,6)), y, 0)
    for name in ("min6", "top1"):
        d, delta, _, u = fields[name]
        g = k.project(delta,u)
        print("0-mm permutation, exact D=g=0;", name, f"float64 D={d[1]:.17g} g={g[1]:.17g}",
              "gain-check miss" if d[1]>0 and g[1]<=0 else "runtime-specific rounding")


def rates():
    # Enumerate integer sign tables. Counts are per class; each donor sign
    # can be repeated 20 times per action with exactly these class rates.
    def tables():
        for n in range(1, 6):
            for pos in range(n+1):
                for zero in range(n-pos+1):
                    yield n, pos, zero, n-pos-zero
    total = 0
    for gains, pg, zg, ng in tables():
        for losses, pl, zl, nl in tables():
            q = F(gains,gains+losses)
            t, f, z = F(pg,gains), F(pl,losses), F(zl,losses)
            a = F(pg+nl,gains+losses)
            assert a == q*t + (1-q)*(1-f-z)
            c = q*F(pg+pl,gains+losses)+(1-q)*F(ng+nl,gains+losses)
            assert a-c == q*(1-q)*(2*(t-f)+F(zg,gains)-z)
            # Own counts use the identity on gains; losses are arbitrary.
            l = F(nl,losses)
            p = F(gains+nl,gains+losses)
            assert p == q+(1-q)*l and p*(gains+losses) == gains+l*losses
            assert 1-f == l+z
            total += 1
    print(total, "integer tables: donor A, A-c incl. zeros, own p, count check, J_own=L+Z_own_loss: PASS")
    assert [F(1,2)*(1+l) for l in (F(4,5), F(1,2))] == [F(9,10), F(3,4)]
    print("q=1/2: 4/5 -> 9/10; 1/2 -> 3/4")
    print("donors 20 zeros per gain, 20 negatives per loss, q=1/2: J=0, A=1/2, c=1/4")
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122,35,1])))
    empty_exceeds = sum((rng.integers(0,100,size=100,dtype=np.int64)==0).sum()>1 for _ in range(1000))
    print("one empty window of 100: bootstrap copies exceeding 1% =", empty_exceeds, "/1000")


if __name__ == "__main__":
    print("Python", platform.python_version(), "NumPy", np.__version__)
    document = CAND.read_text(encoding="utf-8")
    digests(document)
    citations(document)
    bounds(document)
    geometry()
    rates()
