"""Compare original flat CL131 output with the partitioned CL826 path on a synthetic fixture."""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

import numpy as np

import cl826_bound as B
import cl826_capture_targets as C
import cl826_score_train as S


def fixture(root, common):
    cache = root / "cache"
    cache.mkdir()
    B.save_json(cache / "HEADER.json", {"split": "synthetic"})
    windows, roster, metadata = {}, {}, {}
    for block in ("X", "Y"):
        for day in range(1, 7):
            identifier = f"2026.01.{day:02d}_veh-{1 if block == 'X' else 2}"
            wid = f"{identifier}|ego"
            roster[identifier] = block
            windows[wid] = dict(block=block)
            metadata[wid] = dict(window_id=wid, vehicle_day=identifier, h5_group=f"fixture_{block}_{day}",
                                 recording_id=identifier, N_w=0, slot_ids=["ego"] + [None] * 14, cand_ids=[])
    ids = sorted(windows)
    with (cache / "WINDOWS.jsonl").open("x", encoding="utf-8") as stream:
        for i, wid in enumerate(ids):
            path = cache / f"{i}.json"
            B.save_json(path, metadata[wid])
            stream.write(common.canonical_json(dict(window_id=wid, meta_file=path.name, meta_sha256=B.digest(path))) + "\n")
    arms, indices = {}, {}
    for arm, higher_block in ((B.LEFT, "X"), (B.RIGHT, "Y")):
        ledger = root / f"{arm}_ledger"
        (ledger / "w").mkdir(parents=True)
        B.save_json(ledger / "HEADER.json", {"split": "synthetic"})
        arms[arm], rows = ledger, {}
        with (ledger / "LEDGER.jsonl").open("x", encoding="utf-8") as index:
            for i, wid in enumerate(ids):
                entry = metadata[wid]
                b = windows[wid]["block"]
                distance = 0.1 + (0.015 + 0.001 * i if b == higher_block else 0)
                traj = np.zeros((1, 6, 60, 5), dtype=np.float32)
                traj[:, :, :, 0] = distance
                file = ledger / "w" / f"{i}.npz"
                side = dict(window_id=wid, slot_ids=entry["slot_ids"], cand_ids=[])
                np.savez(file, traj=traj, probs=np.ones((1, 6), dtype=np.float32) / 6, top1=np.array([0]),
                         a_type=np.array([0]), o_slot=np.array([-1]), i_index=np.array([-1]),
                         side_json=np.frombuffer(json.dumps(side).encode(), dtype=np.uint8))
                row = dict(window_id=wid, file=file.relative_to(ledger).as_posix(), sha256=B.digest(file), n_actions=1)
                rows[wid] = row
                index.write(common.canonical_json(row) + "\n")
        indices[arm] = rows
    return windows, roster, metadata, ids, cache, arms, indices


def transport(root, ids, metadata):
    from cl131.common import T1_FIELDS

    packet = root / "incoming"
    packet.mkdir()
    entries = []
    gt = np.zeros((60, 4), dtype=np.float32)
    mask = np.ones(60, dtype=bool)
    with ZipFile(packet / "training_targets.zip", "x", compression=ZIP_DEFLATED) as archive:
        for index, wid in enumerate(ids):
            name = f"{index:05d}.npz"
            with archive.open(name, "w") as stream:
                digest = C.handoff_entry(stream, (gt, mask))
            entries.append(dict(window_id=wid, h5_group=metadata[wid]["h5_group"], filename=name, sha256=digest))
    B.save_json(packet / "history.pass.json", dict(status="P2_HISTORY_PASS", same_open_handle=True, route_sha256=B.ROUTE_SHA,
                route_path=B.TPATH,
                cache_index_sha256=B.CACHE_INDEX, windows=len(ids), source_file_identities={str(i): [] for i in range(18)},
                fields=T1_FIELDS, t1_cells=len(ids) * len(T1_FIELDS)))
    history = B.digest(packet / "history.pass.json")
    path = packet / "training_targets.zip"
    digest = B.digest(path)
    proof = dict(status="P2_PASS", route_sha256=B.ROUTE_SHA, history_sha256=history, cache_header_sha256=B.CACHE_HEADER,
                 cache_index_sha256=B.CACHE_INDEX, window_sha256=B.WINDOWS, windows=len(ids), fields=list(S.LABELS),
                 file=path.name, bytes=path.stat().st_size, sha256=digest, entries=entries)
    B.save_json(packet / "targets.pass.json", proof)
    receipt = B.digest(packet / "targets.pass.json")
    true_table = S.target_table(packet, digest, receipt, history, metadata)
    modified = {**metadata, ids[0]: dict(metadata[ids[0]], h5_group=metadata[ids[1]]["h5_group"])}
    try:
        S.target_table(packet, digest, receipt, history, modified)
    except ValueError as exc:
        B.need("target handoff window/group differs:" in str(exc), f"wrong target refusal: {exc}")
        B.log("P2_HANDOFF_NEGATIVE", expected="mismatched cache alias refused", observed=str(exc))
    else:
        raise ValueError("wrong target alias passed")
    return true_table


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--package", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    root = args.output
    root.mkdir()
    _, common, _, scoring = B.import_cl131(args.package)
    windows, roster, metadata, ids, cache, arms, indices = fixture(root, common)
    truth = scoring.DictTruth("synthetic", transport(root, ids, metadata))
    scorer = Path(__file__).resolve().parent / "scorer"
    es = scoring.load_ego_scorer(str(scorer))
    result = root / "merged"
    result.mkdir()
    summaries = {}
    for arm in (B.LEFT, B.RIGHT):
        full = root / f"{arm}_full"
        scoring.score_ledger(str(arms[arm]), str(cache), truth, str(scorer), str(full))
        parts = []
        for start in range(0, len(ids), 3):
            view = root / f"{arm}_{start}_view"
            part = root / f"{arm}_{start}_score"
            S.subset_ledger(arms[arm], view, [indices[arm][wid] for wid in ids[start:start + 3]], common)
            scoring.score_ledger(str(view), str(cache), truth, str(scorer), str(part))
            parts.append(part)
        merged = result / arm
        summaries[arm] = S.merge_arm(parts, merged, ids, es, split="synthetic")
        equal = {file: B.digest(full / file) == B.digest(merged / file) for file in ("actions.csv", "windows.csv")}
        equal["SUMMARY.json_values"] = B.read_json(full / "SUMMARY.json") == B.read_json(merged / "SUMMARY.json")
        B.need(all(equal.values()), f"partition output differs: {arm} {equal}")
        B.log("P3_PARTITION_EQUIVALENCE", arm=arm, observed=equal, expected=True)
    S.report_arms(result, windows, roster, metadata, summaries, indices, {"X": 6, "Y": 6})
    outcome = B.read_json(result / "READOUT.json")
    B.need(outcome["status"] == "PASS" and outcome["metrics"]["J"]["coverage"]["X"]["valid_days"] == 6 and
           outcome["metrics"]["J"]["coverage"]["Y"]["valid_days"] == 6, "synthetic readout differs")
    import d5
    import metrics
    from verify_cl826_p6 import r5_verdict

    original = result / B.LEFT / "actions.csv"
    broken = root / "missing_first_action.csv"
    lines = original.read_bytes().splitlines(keepends=True)
    with broken.open("xb") as stream:
        stream.write(b"".join(lines[:1] + lines[2:]))
    try:
        metrics.same_arm_extract(result / B.LEFT / "windows.csv", broken, metadata)
    except ValueError as exc:
        B.need("first action is not S0" in str(exc), f"wrong action refusal: {exc}")
        B.log("P3_MISSING_ACTION_REFUSED", expected="first action is not S0", observed=str(exc))
    else:
        raise ValueError("missing action passed")
    left, right = (B.read_json(result / f"{arm}_per_window.json") for arm in (B.LEFT, B.RIGHT))
    right[ids[0]]["vehicle_day"] = "unpaired_day"
    try:
        d5.daily_tables(left, right, roster, "J")
    except ValueError as exc:
        B.need(str(exc) == "paired window identity changed", f"wrong daily identity refusal: {exc}")
        B.log("P4_WRONG_DAY_REFUSED", expected="paired window identity changed", observed=str(exc))
    else:
        raise ValueError("wrong day passed")
    contr = outcome["metrics"]["J"]["contrasts"]
    contr["e"]["lower"] = 0.0
    failed, conditions = r5_verdict(contr)
    B.need(failed == "FAIL" and conditions == dict(band_usable=True, band_lower_positive=False, e_X_positive=True,
                                                  e_Y_positive=True), "zero lower endpoint accepted")
    B.log("P5_ZERO_ENDPOINT_REFUSED", expected="FAIL", observed=failed, checks=conditions)
    B.log("CL826_SCORE_SYNTHETIC_PASS", windows=len(ids), arm_count=2)


if __name__ == "__main__":
    main()
