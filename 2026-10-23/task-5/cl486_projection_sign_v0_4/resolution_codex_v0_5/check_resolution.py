"""Offline review of CL486 v0.5. Run with python -B. Standard output only."""
import hashlib
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V = ROOT / "cl486_projection_sign_v0_4"
C = ROOT / "cl474_projection_sign_deletion_minade6"
CORE = C / "code/cl474_core.py"
RUN = C / "code/cl474_run.py"
K = ROOT / "cl240_placebo_truth_and_round2/code/cl240_core.py"
W = ROOT / "cl436_womd_reader_implementation/code/womdr"
SPEC = ROOT / "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
BASE = ROOT / "cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py"
HELD = ROOT / "cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md"
WAY = ROOT / "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
RESULT = C / "RESULTS_CL474.json"
DISPATCH = V / "DISPATCH_CODEX_RESOLUTION_CHECK_v0_5.md"
CAND = V / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_5_CANDIDATE.md"
OLD = V / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md"
LAST = V / "resolution_codex/RESOLUTION_CHECK_v0_4.md"
CODEX = V / "round36_codex/RESPONSE_ROUND36.md"
FABLE = V / "round36_fable52/RESPONSE_ROUND36.md"


def require(ok, item):
    if not ok:
        raise SystemExit("MISMATCH: " + str(item))


def digest(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    print(path.relative_to(ROOT).as_posix(), "expected", expected, "actual", actual)
    require(actual.startswith(expected) and len(expected) in (8, 64), path)


def hashes():
    digest(DISPATCH, "1356a64e1d8ca2f06f2f3bf0e025c3a66ebb55636d0a59a593215d5a94ce017f")
    request = DISPATCH.read_text("utf-8")
    targets = re.findall(r"`(cl486_[^`]+)` — `([a-f0-9]{64})`", request)
    require(len(targets) == 7, "dispatch inventory")
    for name, expected in targets:
        digest(ROOT / name.replace(chr(92), "/"), expected)
    doc = CAND.read_text("utf-8")
    files = [LAST, CODEX, FABLE, CORE, RUN, C / "code/report.py", K, SPEC, HELD, WAY, RESULT]
    values = re.findall(r"\b[0-9a-f]{64}\b", doc)
    require(len(values) == len(files), "candidate SHA inventory")
    for path, value in zip(files, values):
        digest(path, value)
    prefix, = re.findall(r"`([a-f0-9]+)…`", doc)
    digest(OLD, prefix)
    print("PASS dispatch + 7 inputs; candidate 11 full digests + 1 prefix")
    return doc


def excerpt(path, first, last, tokens=()):
    lines = path.read_text("utf-8").splitlines()
    require(1 <= first <= last <= len(lines), (path, first, last))
    print(f"{path.relative_to(ROOT).as_posix()}:{first}-{last}")
    for n in range(first, last + 1):
        print(f"{n:3} | {lines[n - 1]}")
    selected = "\n".join(lines[first - 1:last])
    require(all(token in selected for token in tokens), (path, first, tokens))


def citations(doc):
    files = {p.name: p for p in (CORE, RUN, W / "seed_main.py", W / "item12.py")}
    expected = [(CORE, 11, 16), (CORE, 19, 38), (RUN, 138, 138), (CORE, 70, 79),
                (CORE, 108, 111), (CORE, 113, 124), (CORE, 28, 28), (RUN, 129, 130),
                (W / "seed_main.py", 285, 291), (W / "item12.py", 54, 58),
                (W / "item12.py", 71, 73), (W / "item12.py", 89, 91)]
    seen = []
    for n, line in enumerate(doc.splitlines(), 1):
        for name, spans in re.findall(r"`(?:(?:womdr/)?([\w.]+\.py))?:([0-9, -]+)`", line):
            path = files[name] if name else CORE
            for span in spans.split(", "):
                bounds = list(map(int, span.split("-")))
                print(f"candidate line {n}")
                excerpt(path, bounds[0], bounds[-1])
                seen.append((path, bounds[0], bounds[-1]))
    require(seen == expected, "candidate code citations")
    print("PASS 12 candidate code spans; prose locators and additional evidence follow")
    excerpt(SPEC, 59, 59, ("exactly two", "wherever", "With one", "With zero"))
    excerpt(SPEC, 169, 169, ("007", "finite upper 95% limit <0", "upper=0"))
    excerpt(HELD, 27, 27)
    excerpt(W / "items18.py", 224, 230, ("math.isfinite(ci[1])", "ci[1] < 0"))
    excerpt(W / "joint_main.py", 207, 212, ("passers =",))
    excerpt(W / "readings.py", 89, 97, ("LIT_TWO_OF_THREE", "no pool"))
    excerpt(W / "readings.py", 105, 112, ("npass >= 2 and not small", "archived"))
    excerpt(W / "common.py", 42, 42)
    excerpt(SPEC, 439, 439, ("distinct supporting",))
    excerpt(BASE, 664, 668, ("obj_trajs_full[obj_idx, current_time_index]",))
    excerpt(BASE, 585, 598, ("transform_trajs_to_center_coords", "center_objects[:, 6]", "center_gt_trajs ="))
    excerpt(BASE, 676, 698, ("-= center_xyz", "rotate_points_along_z", "angle=-center_heading"))
    excerpt(SPEC, 52, 52, ("common anchor-heading coordinates",))
    excerpt(K, 3, 4, ("output frame of the predictor",))
    excerpt(RUN, 139, 145, ("directions[", "np.einsum", "mtk,rtk->mr"))


def enclosure(exact, printed, digits):
    lo, hi = min(exact), max(exact)
    scale = 10 ** digits
    bounds = tuple(map(F, printed))
    snapped = (F(math.floor(scale * lo), scale), F(math.ceil(scale * hi), scale))
    require(bounds == snapped and bounds[0] <= lo <= hi <= bounds[1], (exact, printed))
    print(f"  exact [{lo}, {hi}] ~ [{float(lo):.12f}, {float(hi):.12f}]")
    print(f"  PASS outward at {digits} decimals and contains both: {printed}")


def development(doc):
    def intervals(label):
        line, = [ln for ln in doc.splitlines() if label in ln]
        pairs = re.findall(r"\[(0\.\d+), (0\.\d+)\]", line)
        require(len(pairs) == 3, label)
        return pairs

    l_bounds = intervals("L lies in")
    j_bounds = intervals("the donor positive-rate difference J (section 3.2)")
    seeds = json.loads(RESULT.read_text("utf-8"), parse_float=F)["seeds"]
    require(sorted(seeds) == ["20261006", "20261007", "20261008"], "seed IDs")
    for i, seed in enumerate(sorted(seeds)):
        groups = seeds[seed]["metrics"]["min6"]["delete"]["sign"]["1"]
        for split in ("all", "switch"):
            cell = groups[split]
            n, rates = cell["actions"], cell["action"]
            h, b = (round(n * rates[key]) for key in ("hit", "majority"))
            loss_rates = [F(h - p, n - p) for p in (b, n - b)]
            require(all(0 <= rate <= 1 for rate in loss_rates), (seed, split))
            print(seed, split, f"N={n} H={h} B={b} P={b} or {n-b}", "candidate L", *map(str, loss_rates))
            if split == "all":
                enclosure(loss_rates, l_bounds[i], 4)
        rates = groups["all"]["action"]
        n = groups["all"]["actions"]
        # Q5 as stated, using the exact stored decimal representations.
        # Also check the discrete count reconstruction at 20 draws/action.
        majority = rates["majority"]
        agreement = rates["donor"]
        print(seed, "stored M, A", majority, agreement)
        for mode, M, A in (("Q5 stored decimals", majority, agreement),
                           ("Q5 count reconstruction", F(round(n*majority), n),
                            F(round(20*n*agreement), 20*n))):
            m = 1 - M
            require(0 < m <= M < 1 and 0 <= A <= 1, (M, A))
            x_lo, x_hi = max(0, A-m), min(M, A)
            limits = [x/M + (A-x)/m - 1 for x in (x_hi, x_lo)]
            print(" ", mode, "x_min", x_lo, "x_max", x_hi)
            enclosure(limits, j_bounds[i], 3)


def triples(total):
    for pos in range(total + 1):
        for zero in range(total + 1 - pos):
            yield (pos, zero, total - pos - zero)


def identities():
    # One supported gain, two supported losses with 20 draws per action.
    n_gain, n_loss = 20, 40
    gain_tables = list(triples(n_gain))
    loss_tables = list(triples(n_loss))
    q = F(n_gain, n_gain + n_loss)
    # Pair every gain composition with all pure loss classes and mixed loss
    # compositions. Every cell has a direct draw-count interpretation.
    count = 0
    for gains, losses in itertools.product(gain_tables, loss_tables[::23] + [(0, n_loss, 0), (n_loss, 0, 0)]):
        gain = [F(x, n_gain) for x in gains]
        loss = [F(x, n_loss) for x in losses]
        delta = [g-l for g, l in zip(gain, loss)]
        tv = sum(map(abs, delta)) / 2
        agreement = F(gains[0] + losses[2], n_gain + n_loss)
        require(agreement == q*gain[0] + (1-q)*(1-loss[0]-loss[1]), (gains, losses, "A"))
        require(sum(delta) == 0 and tv == max(map(abs, delta)), (gains, losses, "TV"))
        best = sum(max(g, l) for g, l in zip(gain, loss)) / 2
        require(best == (1+tv)/2 and best-F(1, 2) == tv/2, (gains, losses, "BA"))
        count += 1
    print("PASS direct matches vs A; half-L1 vs max; optimal BA vs (1+TV)/2:", count, "table pairs")
    own = list(triples(10))
    for pos, zero, neg in own:
        require(1-F(pos, 10) == F(neg, 10)+F(zero, 10), ("J_own", pos, zero, neg))
    print("PASS J_own direct (all gains positive) vs L_supported + Z_own,loss:", len(own), "loss tables")
    print("Gain (+,0,-)=(11,0,9)/20; loss=(9,0,11)/20: TV=0.10, BA=0.55, BA-0.50=0.05")


def near_zero_example():
    # Only the two digest-checked arithmetic modules; all arrays synthetic.
    sys.path[:0] = [str(CORE.parent), str(K.parent)]
    import numpy as np
    import cl474_core as core
    require(Path(core.__file__).resolve() == CORE and Path(core.C.__file__).resolve() == K, "arithmetic imports")
    b = np.repeat((2.**(np.arange(30) % 10)/64)[:, None], 2, axis=1)
    a = b[np.random.default_rng(7).permutation(30)]
    traj = np.repeat(np.stack([b, a])[:, None], 6, axis=1).astype(np.float32)
    _, fields = core.window_fields(traj, np.ones((2, 6)), np.zeros((30, 2)), 0)
    print("Synthetic frame permutation; exact D=g=0; NumPy", np.__version__)
    for mode in ("min6", "top1"):
        d, delta, _, u = fields[mode]
        print(mode, "observed D, g (mm)", d[1], core.project(delta, u)[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    require(sys.dont_write_bytecode, "run with python -B")
    print("Python", sys.version.split()[0], os.name)
    candidate = hashes()
    citations(candidate)
    development(candidate)
    identities()
    near_zero_example()
    print("End of offline checks.")
