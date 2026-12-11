import csv
from datetime import datetime, timezone, timedelta
import hashlib
import json
from pathlib import Path
import shlex
import sys

import numpy as np
from cl131 import ledger as L
import cl240_core as C
import cl240_run as R
import cl474_core as K
from preflight import config, DEPLOY, PARAM


def save(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2) + "\n")


def stamp():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


def anchor(ref, wids, observed, sysno, dry):
    with ref.open(newline="") as f:
        rows = list(csv.DictReader(f))
    refs = {r["window_id"]: r for r in rows}
    if len(rows) != len(refs) or set(refs) != set(wids):
        raise RuntimeError("anchor window set differs")
    eligible = {w for w, r in refs.items() if int(r["L_w"]) >= 1}
    if set(observed) != eligible or (not dry and len(eligible) != PARAM["anchor_n"]):
        raise RuntimeError("anchor replacement window set differs")
    out = dict(all_windows=len(wids), eligible=len(eligible), window_set_equal=True)
    for i, name in enumerate(("pearson", "spearman")):
        maximum = 0.
        nas = 0
        values = []
        for w in wids:
            old = refs[w]["pt1_" + name]
            new = observed.get(w, (None, None))[i]
            if (old == "") != (new is None):
                raise RuntimeError("anchor NA mask differs: " + name)
            if new is not None:
                maximum = max(maximum, abs(new - float(old)))
                values.append(new)
            else:
                nas += 1
        dist = C.quantiles(values)
        actual = [round(dist[key], 4) for key in PARAM["anchor_stats"]]
        if not dry:
            print("anchor", sysno, name, "max_abs_diff", maximum, "eligible", len(eligible), flush=True)
        if maximum > PARAM["tolerance"]:
            raise RuntimeError("anchor per-window tolerance exceeded: " + name)
        if not dry and name == "spearman" and actual != PARAM[name][sysno-1]:
            raise RuntimeError("Spearman summary differs from REPORT_CL240 lines 207-213: %r vs %r" %
                               (actual, PARAM[name][sysno-1]))
        out[name] = dict(max_abs_diff=maximum, na_all=nas, na_eligible=len(eligible)-len(values),
                         na_mask_equal=True, summary=dict(zip(PARAM["anchor_stats"], actual)))
    return out


def get_truth(cfg, s, wids, rows, dry, audit):
    truth = None
    if not dry:
        from cl131.scoring import H5Truth
        audit.update(start=stamp(), seed=s["system"], task="CL474", command=shlex.join([sys.executable,"-B","-u",*sys.argv]))
        save("access_%s.json" % s["system"], audit)
        truth = H5Truth("dev", cfg["h5"], cfg["cache"], "scoring", json.loads(Path(s["unlock"]).read_text()))
    ys, baselines, modes, j0 = [], [], [], []
    digest = hashlib.sha256()
    observed = {}
    try:
        for k, w in enumerate(wids):
            a, side = L.load_shard(s["ledger"], rows[w])
            assert side["window_id"] == w
            kind = a["a_type"]
            s0, = np.flatnonzero(kind == C.A_S0)
            Y, top = C.top1_xy(a["traj"], a["probs"])
            if dry:
                tt = np.arange(1, 31)[:, None] / 30
                y = np.round(Y[s0], 1) + tt * np.array([.4 + .01 * (k % 7), -.3])
            else:
                gt, mask = truth.get(w)
                assert len(mask) >= 30 and np.asarray(mask)[:30].astype(bool).all()
                y = np.asarray(gt[:30, :2], dtype=np.float64)
            assert y.shape == (30, 2) and np.isfinite(y).all()
            digest.update(np.ascontiguousarray(y).tobytes())
            j0.append(float(C.ade_mm(Y[s0], y)))
            # Same reconstruction used by CL240's second pass. Verify exactness on real coordinates.
            score_y = Y[s0] - (Y[s0] - y)
            if not dry and not np.array_equal(y, score_y):
                # Keep actual truth for CL474. The rowwise anchor tests its numerical equivalence.
                score_y = y
            ys.append(score_y)
            baselines.append(a["traj"][s0, :, :30, :2].astype(np.float64))
            modes.append(top[s0])
            rep = kind == C.A_REP
            if rep.any():
                d = C.gains(Y, s0, score_y)[rep]
                g = K.project(Y[rep] - Y[s0], K.unit(Y[s0] - score_y))
                observed[w] = K.correlations(d, g)
            if (k+1) % 500 == 0:
                print("anchor pass", s["system"], k+1, flush=True)
    finally:
        if truth is not None:
            truth.f.close()
    return np.array(ys), np.array(baselines), np.array(modes), np.array(j0), observed, digest.hexdigest()


def analyze(cfg, s, dry, audit):
    rows = L._ledger_rows(s["ledger"])
    stride = cfg["dryrun"]["stride"] if dry else 1
    wids = sorted(rows)[::stride]
    wq = R.read_wq(s["wq"])
    ys, base, modes, j0, observed, digest = get_truth(cfg, s, wids, rows, dry, audit)
    refdir = DEPLOY / "dry_out" if dry else DEPLOY.parent / "real/out"
    checks = anchor(refdir / ("PER_WINDOW_s%d.csv" % s["system"]), wids, observed, s["no"], dry)
    best = K.best_mode(C.ade_mm(base, ys[:, None]), modes)
    n = np.arange(len(ys))
    directions = dict(top1=K.unit(base[n, modes] - ys), min6=K.unit(base[n, best] - ys))
    tiers = [C.speed_tier(wq[w]["v0_mps"]) for w in wids]
    days = [wq[w]["vehicle_day"] for w in wids]
    pools = C.donor_pools(tiers, days, j0, wids)
    groups = {name: {part: K.Group() for part in ("replace", "delete", "legal_delete")} for name in ("top1","min6","fixed6")}
    donor_hash = hashlib.sha256()
    for k, w in enumerate(wids):
        pool = pools[k]
        if len(pool) == 0:
            raise RuntimeError("empty CL240 donor pool")
        draws = pool[C.stream(s["no"], k).integers(0, len(pool), size=C.R_DONOR)]
        donor_hash.update(draws.astype("<i8").tobytes())
        a, side = L.load_shard(s["ledger"], rows[w])
        kind = a["a_type"]
        s0, = np.flatnonzero(kind == C.A_S0)
        motion, fields = K.window_fields(a["traj"], a["probs"], ys[k], s0)
        masks = {"replace": kind == C.A_REP, "delete": kind == C.A_DEL}
        if int(wq[w]["L_w"]) >= 1:
            masks["legal_delete"] = masks["delete"]
        for name, (d, delta, switched, direction) in fields.items():
            donors = directions["top1" if name == "top1" else "min6"][draws]
            g = K.project(delta, direction)
            alt = -1000. * np.einsum("mtk,rtk->mr", delta, donors) / C.SCORE_FRAMES
            for part, mask in masks.items():
                groups[name][part].add(d[mask], g[mask], motion[mask], switched[mask], alt[mask])
        if (k+1) % 500 == 0:
            print("metrics pass", s["system"], k+1, flush=True)
    results = {name: {part: group.finish() for part, group in by_part.items()} for name, by_part in groups.items()}
    return dict(anchor=checks, donor_sha256=donor_hash.hexdigest(), truth_sha256=digest, metrics=results)


def main():
    mode = sys.argv[1]
    assert mode in ("dry", "real")
    dry = mode == "dry"
    cfg = config(dry)
    for s in cfg["seeds"]:
        audit = {}
        rc = 1
        try:
            print(mode, "start", s["system"], stamp(), flush=True)
            result = analyze(cfg, s, dry, audit)
            if not dry:
                save("seed_%s.json" % s["system"], result)
            rc = 0
            print(mode, "complete", s["system"], stamp(), flush=True)
        finally:
            if audit:
                audit.update(end=stamp(), rc=rc)
                save("access_%s.json" % s["system"], audit)


if __name__ == "__main__":
    main()
