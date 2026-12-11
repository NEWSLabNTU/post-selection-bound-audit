"""Write a synthetic action table, CL173 inputs, and two single-cell controls."""

import csv
import json
from decimal import Decimal

import numpy as np

from verify_bindings import ROOT, require, sha


FIXTURE = ROOT / "fixture"
CACHE = FIXTURE / "cache"
FEATURES = FIXTURE / "features"
ACTIONS = FIXTURE / "actions.csv"
WINDOWS = FIXTURE / "windows.csv"
STORE = FIXTURE / "store.npz"
D_SHIFT = FIXTURE / "actions_metrics_d_shift.csv"
BAD_DELETION = FIXTURE / "actions_convert_bad_deletion.csv"
TARGET = "syn_02_boundary"
SHIFT_MM = Decimal("0.000001")
K = 14
SYSTEM = 20261007


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write_json(path, payload):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(payload, stream, sort_keys=True, indent=2, allow_nan=False)
        stream.write("\n")


def json_bytes(value):
    return np.frombuffer(json.dumps(value, sort_keys=True).encode("utf-8"), dtype=np.uint8)


def save_array(path, values):
    with path.open("xb") as stream:
        np.save(stream, values, allow_pickle=False)


def action(wid, baseline, kind, slot=0, candidate="", gain=0.0, deletion=0.0, switched=False):
    top1 = baseline - gain
    switch_part = 0.0625 if switched else 0.0
    return dict(window_id=wid, a_type=kind, o_slot=slot, o_id=f"syn_o{slot}" if slot else "",
                i_id=candidate, J_top1_mm=top1, minADE_mm=top1 - 0.25, top1_mode=int(switched),
                D_mm=gain, G_del_mm=deletion, G_fill_mm=gain - deletion if kind == 2 else 0.0,
                T6_residual_mm=0.0, R_geom_mm=gain - switch_part, R_switch_mm=switch_part,
                mode_switch=switched)


def generate():
    (CACHE / "meta").mkdir(parents=True)
    FEATURES.mkdir()
    cases = [
        ("syn_01_structural_k", "syn_day_a", "syn_rec_a1", 14, 10.125, {14: 0.75}, {}),
        (TARGET, "syn_day_a", "syn_rec_a2", 15, 10.625, {14: 0.625}, {(1, 0): 1.25, (14, 0): 0.125}),
        ("syn_03_tied", "syn_day_a", "syn_rec_a2", 16, 11.375, {1: 0.375, 14: 0.375}, {(1, 0): 1.625, (6, 1): 1.625}),
        ("syn_04_all_negative", "syn_day_b", "syn_rec_b1", 17, 12.1875, {}, {}),
        ("syn_05_mixed_last", "syn_day_b", "syn_rec_b2", 18, 13.0625, {1: 2.125, 14: 0.25}, {(4, 1): 0.625, (14, 3): 3.0625}),
        ("syn_06_structural_below", "syn_day_b", "syn_rec_b2", 3, 14.3125, {1: 0.125}, {}),
    ]
    windows, actions, eval_rows, feature_windows, feature_rows, cache_rows = [], [], [], [], [], []
    offsets = [0]
    for wid, day, recording, n, baseline, del_override, rep_override in cases:
        occupied, length = min(n, K), max(n - K, 0)
        candidates = [f"syn_i{i}" for i in range(length)]
        slots = ["syn_ego"] + [f"syn_o{o}" for o in range(1, occupied + 1)] + [None] * (K - occupied)
        meta = dict(window_id=wid, vehicle_day=day, recording_id=recording, N_w=n,
                    L_w=length, slot_ids=slots, cand_ids=candidates)
        meta_file = CACHE / "meta" / f"{wid}.json"
        write_json(meta_file, meta)
        cache_rows.append(dict(window_id=wid, meta_file=meta_file.relative_to(CACHE).as_posix(), meta_sha256=sha(meta_file)))

        deletions = {o: del_override.get(o, -0.25 - o / 64) for o in range(1, occupied + 1)}
        block = [action(wid, baseline, 0)]
        block.extend(action(wid, baseline, 1, o, gain=d, deletion=d) for o, d in deletions.items())
        rep_start = len(block)
        widx = -1
        if length:
            widx = len(feature_windows)
            feature_windows.append(dict(window_id=wid, widx=widx, L_w=length,
                                        n_rows=K * length, row_offset=len(feature_rows)))
            for o, d in deletions.items():
                for i, candidate in enumerate(candidates):
                    gain = rep_override.get((o, i), -0.5 - o / 64 - i / 128)
                    switched = wid == "syn_03_tied" and (o, i) == (1, 0)
                    block.append(action(wid, baseline, 2, o, candidate, gain, d, switched))
                    feature_rows.append((widx, o, i, widx * K + o - 1))
        swaps = [row["D_mm"] for row in block[rep_start:]]
        best_swap = rep_start + swaps.index(max(swaps)) if swaps else -1
        windows.append(dict(window_id=wid, vehicle_day=day, recording_id=recording, N_w=n, L_w=length,
                            scorable=True, J_S0_mm=baseline, minADE_S0_mm=baseline - 0.25,
                            H_w_mm=max([0.0, *swaps]), best_swap=best_swap, m0=0, T6_max_abs_mm=0.0))
        eval_rows.append(dict(window_id=wid, widx=widx, L_w=length))
        actions.extend(block)
        offsets.append(len(actions))

    write_csv(ACTIONS, actions)
    write_csv(WINDOWS, windows)
    write_json(CACHE / "HEADER.json", dict(split="synthetic", n_windows=len(windows)))
    with (CACHE / "WINDOWS.jsonl").open("x", encoding="utf-8", newline="\n") as stream:
        for row in cache_rows:
            stream.write(json.dumps(row, sort_keys=True) + "\n")
    write_csv(FEATURES / "eval_windows.csv", eval_rows)
    write_csv(FEATURES / "windows_index.csv", feature_windows)
    save_array(FEATURES / "index_oi.npy", np.array(feature_rows, dtype=np.int64))
    save_array(FEATURES / "x_oi.npy", np.zeros((len(feature_rows), 1), dtype=np.float32))
    save_array(FEATURES / "x_o.npy", np.zeros((K * len(feature_windows), 1), dtype=np.float32))
    feature_names = ("eval_windows.csv", "windows_index.csv", "index_oi.npy", "x_oi.npy", "x_o.npy")
    write_json(FEATURES / "MANIFEST.json", {name: {"sha256": sha(FEATURES / name)} for name in feature_names})
    header = dict(format="cl169_action_metrics_v1", split="synthetic", purpose="scoring",
                  n_windows=len(windows), n_actions=len(actions))
    with STORE.open("xb") as stream:
        np.savez(stream, header_json=json_bytes(header), window_ids_json=json_bytes([w["window_id"] for w in windows]),
                 offsets=np.array(offsets, dtype=np.int64), top1_ade=np.array([a["J_top1_mm"] for a in actions]),
                 min_ade=np.array([a["minADE_mm"] for a in actions]),
                 pw_ade=np.array([a["J_top1_mm"] + 0.375 for a in actions]),
                 top1_mode=np.array([a["top1_mode"] for a in actions], dtype=np.int8))

    write_control(D_SHIFT, 2, "D_mm", SHIFT_MM)
    write_control(BAD_DELETION, 1, "G_del_mm", Decimal("0.125"))
    print(f"FIXTURE windows={len(windows)} actions={len(actions)} replacement_rows={len(feature_rows)}")
    for window, start, stop in zip(windows, offsets, offsets[1:]):
        block = actions[start:stop]
        swaps = [row for row in block if row["a_type"] == 2]
        dels = [row["D_mm"] for row in block if row["a_type"] == 1]
        max_swaps = [] if not swaps else [r for r in swaps if r["D_mm"] == max(a["D_mm"] for a in swaps)]
        print(f"WINDOW {window['window_id']} day={window['vehicle_day']} rec={window['recording_id']} "
              f"N={window['N_w']} L={window['L_w']} actions={len(block)} "
              f"gain_range={[min(r['D_mm'] for r in block[1:]), max(r['D_mm'] for r in block[1:])]} "
              f"swap_max={[(r['o_slot'], r['i_id'], r['D_mm']) for r in max_swaps]} del_max={max(dels)}")


def write_control(path, kind, field, shift):
    original = read_csv(ACTIONS)
    rows = [dict(row) for row in original]
    indices = [i for i, row in enumerate(rows) if (row["window_id"], row["a_type"], row["o_slot"]) == (TARGET, str(kind), "1")]
    require(len(indices) == 1, f"nonunique negative control row for {path.name}")
    index = indices[0]
    before = rows[index][field]
    rows[index][field] = str(Decimal(before) + shift)
    write_csv(path, rows)
    actual = read_csv(path)
    require(len(actual) == len(original), f"row count changed in {path.name}")
    changes = [(i, f) for i, (a, b) in enumerate(zip(original, actual)) for f in a if a[f] != b[f]]
    require(changes == [(index, field)] and Decimal(actual[index][field]) - Decimal(before) == shift,
            f"unexpected changes in {path.name}")
    print(f"CONTROL {path.name} data_index={index} window={TARGET} field={field} "
          f"before={before} after={actual[index][field]} exact_delta_mm={shift}")
