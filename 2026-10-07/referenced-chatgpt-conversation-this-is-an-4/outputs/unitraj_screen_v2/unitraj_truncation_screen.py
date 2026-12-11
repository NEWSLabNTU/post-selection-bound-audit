#!/usr/bin/env python3
"""UniTraj-rule truncation screen on nuPlan development windows (CPU only, read-only).

What it measures
----------------
UniTraj (vita-epfl/UniTraj @ dea7c74, unitraj/datasets/base_dataset.py:get_agent_data)
keeps every track that has at least one valid frame in the past window
(past_len = 21 frames at 0.1 s, i.e. t0-2.0 s .. t0), of any object type, plus
the prediction target itself. It sorts them by distance to the target at the
current frame and keeps the closest `max_num_agents`, so the target occupies
one of the K slots.

With the target = ego (only_train_on_ego=True), a window is truncated for a
model with budget K when

    n_past_tracks + 1 > K

where n_past_tracks is the number of non-ego tracks seen in any of the 21
history frames. No distance radius is applied by UniTraj itself.

Which categories become tracks is decided by ScenarioNet's nuPlan converter
(metadriverse/scenarionet @ d4acdb5, scenarionet/converter/nuplan/type.py:
get_traffic_obj_type). It keeps vehicle, pedestrian, bicycle, traffic_cone and
barrier, drops czone_sign and generic_object, and applies no distance radius
(converter/nuplan/utils.py:extract_traffic). nuplan-devkit's
get_tracked_objects_for_lidarpc_token_from_db returns every lidar_box of the
frame with no confidence or range filter. UniTraj then keeps cones and
barriers as candidates (type 0) because get_agent_data does not filter by type.
Three variants are reported:
  * unitraj : vehicle, pedestrian, bicycle, traffic_cone, barrier  (primary)
  * dynamic : vehicle, bicycle, pedestrian                         (lower bracket)
  * all     : every category in the log                            (upper bracket)

Inputs
------
--anchors CSV with one row per window. Required columns (names configurable):
    recording : recording / log id used for grouping
    db        : path to the nuPlan .db file containing the window
    and either
    timestamp : anchor lidar_pc timestamp in microseconds, or
    token     : anchor lidar_pc token (hex string)
--sealed    REQUIRED text file, one sealed recording id per line (deny-list).
--allow     REQUIRED text file, one development recording id per line
            (allow-list). The script aborts if any anchor recording is sealed,
            is missing from the allow-list, or if the two lists overlap.
--channel   lidar channel used for history frames (default MergedPointCloud,
            the channel nuplan-devkit uses for lidar_pc).

Outputs
-------
<out>_windows.csv  per-window counts and truncation flags; status is
                   ok (all 21 history frames found), incomplete_history,
                   anchor_not_found or channel_not_found
<out>_status.csv   window counts per status (failure denominators)
<out>_summary.csv  per model and variant, computed on status=ok windows only:
                   window-level ratio, recording-equal ratio, recordings with
                   >=1 truncated window
"""
import argparse
import csv
import sqlite3
import sys
from collections import defaultdict

MODELS = [
    # (name, max_num_agents) from unitraj/configs/method/*.yaml @ dea7c74
    ("AutoBot", 15),
    ("MAE(pretrain)", 15),
    ("Wayformer", 32),
    ("MTR", 64),
    ("Forecast-MAE", 100),
    ("EMP", 100),
]
DYNAMIC = {"vehicle", "bicycle", "pedestrian"}
UNITRAJ = DYNAMIC | {"traffic_cone", "barrier"}
PAST_FRAMES = 21
STEP_US = 100_000
TOL_US = 30_000
DEFAULT_CHANNEL = "MergedPointCloud"  # nuplan-devkit nuplan_db_utils.py: SensorDataSource('lidar_pc','lidar','lidar_token','MergedPointCloud')


def history_frames(cur, anchor_ts, channel):
    """Pick, for each 0.1 s grid time, the nearest lidar_pc of `channel` within TOL_US."""
    lo = anchor_ts - (PAST_FRAMES - 1) * STEP_US - TOL_US
    hi = anchor_ts + TOL_US
    rows = cur.execute(
        """SELECT lp.token, lp.timestamp
           FROM lidar_pc lp JOIN lidar l ON l.token = lp.lidar_token
           WHERE l.channel = ? AND lp.timestamp BETWEEN ? AND ?
           ORDER BY lp.timestamp""",
        (channel, lo, hi),
    ).fetchall()
    picked = []
    missing = 0
    for k in range(PAST_FRAMES):
        t = anchor_ts - (PAST_FRAMES - 1 - k) * STEP_US
        best = None
        for tok, ts in rows:
            d = abs(ts - t)
            if d <= TOL_US and (best is None or d < best[0]):
                best = (d, tok)
        if best is None:
            missing += 1
        else:
            picked.append(best[1])
    return picked, missing


def count_tracks(cur, frame_tokens):
    if not frame_tokens:
        return 0, 0, 0
    q = ",".join("?" * len(frame_tokens))
    rows = cur.execute(
        f"""SELECT DISTINCT lb.track_token, c.name
            FROM lidar_box lb
            JOIN track t ON t.token = lb.track_token
            JOIN category c ON c.token = t.category_token
            WHERE lb.lidar_pc_token IN ({q})""",
        frame_tokens,
    ).fetchall()
    n_all = len({r[0] for r in rows})
    n_dyn = len({r[0] for r in rows if r[1] in DYNAMIC})
    n_uni = len({r[0] for r in rows if r[1] in UNITRAJ})
    return n_dyn, n_uni, n_all


def to_blob(token):
    if isinstance(token, (bytes, bytearray)):
        return bytes(token)
    return bytes.fromhex(token)


def read_id_list(path):
    with open(path) as f:
        return {line.strip() for line in f if line.strip()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--anchors", required=True)
    ap.add_argument("--out", required=True, help="output prefix")
    ap.add_argument("--sealed", required=True, help="sealed recording ids, one per line (deny-list)")
    ap.add_argument("--allow", required=True, help="development recording ids, one per line (allow-list)")
    ap.add_argument("--channel", default=DEFAULT_CHANNEL, help="lidar channel for history frames")
    ap.add_argument("--recording-col", default="recording")
    ap.add_argument("--db-col", default="db")
    ap.add_argument("--timestamp-col", default="timestamp")
    ap.add_argument("--token-col", default="token")
    ap.add_argument("--hex-tokens", action="store_true",
                    help="lidar_pc tokens in the DB are BLOBs and the CSV gives hex strings (nuPlan default)")
    args = ap.parse_args()

    with open(args.anchors, newline="") as f:
        anchors = list(csv.DictReader(f))
    if not anchors:
        sys.exit("no anchors")

    sealed = read_id_list(args.sealed)
    allow = read_id_list(args.allow)
    if not sealed or not allow:
        sys.exit("abort: sealed list and allow list must both be non-empty")
    if sealed & allow:
        sys.exit(f"abort: {len(sealed & allow)} ids appear in both the sealed list and the allow list")
    recs = {a[args.recording_col] for a in anchors}
    hit = sorted(recs & sealed)
    if hit:
        sys.exit(f"abort: {len(hit)} sealed recordings in anchor file, e.g. {hit[:3]}")
    outside = sorted(recs - allow)
    if outside:
        sys.exit(f"abort: {len(outside)} anchor recordings are not in the allow list, e.g. {outside[:3]}")

    use_ts = args.timestamp_col in anchors[0] and anchors[0][args.timestamp_col] != ""
    by_db = defaultdict(list)
    for i, a in enumerate(anchors):
        by_db[a[args.db_col]].append((i, a))

    out_rows = [None] * len(anchors)
    for db, items in by_db.items():
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        cur = con.cursor()
        try:
            channels = [r[0] for r in cur.execute("SELECT DISTINCT channel FROM lidar").fetchall()]
        except sqlite3.Error:
            channels = []
        if args.channel not in channels:
            for i, a in items:
                out_rows[i] = {"recording": a[args.recording_col], "db": db,
                               "status": "channel_not_found", "lidar_channels_in_db": "|".join(map(str, channels))}
            con.close()
            continue
        for i, a in items:
            base = {"recording": a[args.recording_col], "db": db, "lidar_channel": args.channel}
            if use_ts:
                ts = int(float(a[args.timestamp_col]))
            else:
                tok = a[args.token_col]
                key = to_blob(tok) if args.hex_tokens else tok
                r = cur.execute("SELECT timestamp FROM lidar_pc WHERE token = ?", (key,)).fetchone()
                if r is None:
                    out_rows[i] = {**base, "status": "anchor_not_found"}
                    continue
                ts = r[0]
            frames, missing = history_frames(cur, ts, args.channel)
            n_dyn, n_uni, n_all = count_tracks(cur, frames)
            row = {**base, "anchor_ts": ts,
                   "frames_found": len(frames), "frames_missing": missing,
                   "n_past_dynamic": n_dyn, "n_past_unitraj": n_uni, "n_past_all": n_all,
                   "status": "ok" if missing == 0 else "incomplete_history"}
            for name, k in MODELS:
                row[f"trunc_unitraj_{name}"] = int(n_uni + 1 > k)
                row[f"trunc_dynamic_{name}"] = int(n_dyn + 1 > k)
                row[f"trunc_all_{name}"] = int(n_all + 1 > k)
            out_rows[i] = row
        con.close()

    fields = sorted({k for r in out_rows for k in r}, key=lambda x: (not x[0].isalpha(), x))
    with open(f"{args.out}_windows.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out_rows)

    status_counts = defaultdict(int)
    for r in out_rows:
        status_counts[r["status"]] += 1
    with open(f"{args.out}_status.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["status", "windows"])
        w.writerow(["total", len(out_rows)])
        for k in sorted(status_counts):
            w.writerow([k, status_counts[k]])

    # Main summary uses only windows with a complete 21-frame history.
    ok = [r for r in out_rows if r["status"] == "ok"]
    summary = []
    for variant in ("unitraj", "dynamic", "all"):
        for name, k in MODELS:
            col = f"trunc_{variant}_{name}"
            per_rec = defaultdict(list)
            for r in ok:
                per_rec[r["recording"]].append(r[col])
            rec_ratios = [sum(v) / len(v) for v in per_rec.values()]
            summary.append({
                "variant": variant, "model": name, "K": k,
                "windows_total": len(out_rows),
                "windows_complete": len(ok),
                "window_trunc_ratio": round(sum(r[col] for r in ok) / len(ok), 4) if ok else "",
                "recordings": len(per_rec),
                "recording_equal_trunc_ratio": round(sum(rec_ratios) / len(rec_ratios), 4) if rec_ratios else "",
                "recordings_with_any_trunc": sum(1 for v in per_rec.values() if any(v)),
            })
    with open(f"{args.out}_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys()))
        w.writeheader()
        w.writerows(summary)

    print("status: " + ", ".join(f"{k}={v}" for k, v in sorted(status_counts.items())) + f" (total={len(out_rows)})")
    print(f"main summary uses {len(ok)} complete windows; wrote {args.out}_windows.csv, _status.csv, _summary.csv")
    for s in summary:
        print(f"{s['variant']:8s} {s['model']:14s} K={s['K']:3d} "
              f"window={s['window_trunc_ratio']} rec_equal={s['recording_equal_trunc_ratio']} "
              f"rec_any={s['recordings_with_any_trunc']}/{s['recordings']}")


if __name__ == "__main__":
    main()
