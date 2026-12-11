"""Score frozen CL799 ledgers in bounded partitions with CL131, then apply registered D5."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
import hashlib
from io import BytesIO
import multiprocessing
from pathlib import Path
import re
import shutil
from zipfile import ZipFile

import numpy as np

import cl826_bound as B


REGISTERED = {
    "metrics.py": "98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4",
    "d5.py": "acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268",
    "d5_reports.py": "d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907",
    "verify_cl826_p6.py": "dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4",
}
LABELS = ("center_gt_trajs", "center_gt_trajs_mask")
CONTRAST_NAMES = ("e_X", "e_Y", "e", "delta")
SHARED = None


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def validate_arm(path, arm, cache_index, windows, common):
    expected_header, expected_index, checkpoint = B.ARMS[arm]
    header = B.read_json(path / "HEADER.json")
    model = header["model"]
    B.need(model["checkpoint_sha256"] == checkpoint, f"{arm} checkpoint differs")
    B.pin(path / "HEADER.json", expected_header)
    B.pin(path / "LEDGER.jsonl", expected_index)
    B.need((header["split"], header["cache_header_sha256"], header["tools_sha256"], header["store"], header["batch_size"])
           == ("train", B.CACHE_SEMANTIC, B.TOOLS, "full", 128), f"{arm} header semantics differ")
    rows = list(common.read_jsonl(str(path / "LEDGER.jsonl")))
    B.need(len(rows) == len(windows) and {r["window_id"] for r in rows} == set(windows), f"{arm} coverage differs")
    counts = {block: 0 for block in B.COVERAGE}
    for row in rows:
        wid = row["window_id"]
        B.need(row["file"] == f"w/{common.shard_key(wid)}.npz" and
               row["cache_npz_sha256"] == cache_index[wid]["npz_sha256"] and
               (path / row["file"]).is_file() and not (path / row["file"]).is_symlink(), f"{arm} shard binding: {wid}")
        counts[windows[wid]["block"]] += row["n_actions"]
    B.need(counts == B.ACTIONS, f"{arm} indexed actions differ")
    B.log("P1_BOUND_ARM", arm=arm, header_sha256=expected_header, index_sha256=expected_index,
          checkpoint_sha256=checkpoint, windows=len(rows), actions=counts)
    return {row["window_id"]: row for row in rows}


def bind(args, CB, common):
    windows, roster = B.roster_from(args.source / "windows.csv")
    cache = args.source / "cache"
    _, cache_index = B.bind_cache(cache, CB, common, windows)
    arms = {arm: args.source / arm / "ledger" for arm in (B.LEFT, B.RIGHT)}
    indices = {arm: validate_arm(path, arm, cache_index, windows, common) for arm, path in arms.items()}
    metadata = {}
    for wid, row in cache_index.items():
        meta, _ = CB.load_window(str(cache), dict(row, npz_file=None))
        B.need(meta["window_id"] == wid and meta["status"] == "cached" and
               all(str(meta[k]) == windows[wid][k] for k in ("vehicle_day", "recording_id")) and
               str(meta["anchor_us"]) == windows[wid]["actual_anchor_timestamp_us"],
               f"cache metadata differs: {wid}")
        metadata[wid] = meta
    return windows, roster, cache, cache_index, metadata, arms, indices


def target_table(incoming, expected_targets, expected_receipt, expected_history, metadata):
    from cl131.common import T1_FIELDS

    proof_path = incoming / "targets.pass.json"
    proof = B.read_json(proof_path)
    B.pin(proof_path, expected_receipt)
    history = incoming / "history.pass.json"
    B.pin(history, expected_history)
    checked = B.read_json(history)
    B.need(proof["status"] == "P2_PASS" and checked["status"] == "P2_HISTORY_PASS" and checked["same_open_handle"] and
           proof["history_sha256"] == expected_history and proof["route_sha256"] == checked["route_sha256"] == B.ROUTE_SHA and
           proof["cache_header_sha256"] == B.CACHE_HEADER and
           proof["cache_index_sha256"] == checked["cache_index_sha256"] == B.CACHE_INDEX and proof["window_sha256"] == B.WINDOWS and
           proof["windows"] == checked["windows"] == len(metadata) and tuple(proof["fields"]) == LABELS and
           checked["route_path"] == B.TPATH and tuple(checked["fields"]) == T1_FIELDS and
           len(checked["source_file_identities"]) == 18 and checked["t1_cells"] == len(metadata) * len(T1_FIELDS),
           "target handoff provenance differs")
    source_ids = sorted(metadata)
    B.need(len(proof["entries"]) == len(source_ids), "handoff window count differs")
    path = incoming / "training_targets.zip"
    B.need(proof["file"] == path.name and path.stat().st_size == proof["bytes"] and proof["sha256"] == expected_targets,
           "target handoff file identity differs")
    B.pin(path, expected_targets)
    table = {}
    with ZipFile(path, "r") as archive:
        B.need(archive.namelist() == [f"{i:05d}.npz" for i in range(len(source_ids))], "target archive members differ")
        for i, (wid, row) in enumerate(zip(source_ids, proof["entries"])):
            filename = f"{i:05d}.npz"
            B.need((row["window_id"], row["h5_group"], row["filename"]) == (wid, metadata[wid]["h5_group"], filename),
                   f"target handoff window/group differs: {wid}")
            data = archive.read(filename)
            B.need(hashlib.sha256(data).hexdigest() == row["sha256"], f"target window bytes differ: {wid}")
            with np.load(BytesIO(data), allow_pickle=False) as values:
                B.need(set(values.files) == {"gt", "mask"}, "target arrays differ")
                table[wid] = (values["gt"], values["mask"])
    B.log("P2_HANDOFF_PASS", windows=len(table), route_sha256=B.ROUTE_SHA, target_sha256=expected_targets,
          receipt_sha256=expected_receipt, history_sha256=expected_history)
    return table


def subset_ledger(source, view, rows, common):
    view.mkdir()
    shutil.copyfile(source / "HEADER.json", view / "HEADER.json")
    (view / "w").symlink_to((source / "w").resolve(strict=True), target_is_directory=True)
    with (view / "LEDGER.jsonl").open("x", encoding="utf-8", newline="\n") as stream:
        for row in rows:
            stream.write(common.canonical_json(row) + "\n")


def score_part(item):
    scoring, cache, truth, scorer_dir = SHARED
    arm, part, view, dest, count = item
    answer = scoring.score_ledger(str(view), str(cache), truth, str(scorer_dir), str(dest))
    B.need(answer["windows"] == count, f"partial scoring coverage differs: {arm}/{part}")
    B.log("SCORE_PART_DONE", arm=arm, part=part, observed_windows=answer["windows"], expected_windows=count,
          scorable=answer["scorable"])
    return arm, part, dest


def merge_actions(paths, destination):
    lead = paths[0]
    with lead.open("rb") as stream:
        header = stream.readline()
    with destination.open("xb") as output:
        output.write(header)
        for path in paths:
            with path.open("rb") as stream:
                B.need(stream.readline() == header, f"action CSV schema differs: {path}")
                shutil.copyfileobj(stream, output, length=1024 * 1024)


def summarize(windows, scorer_module, split):
    scored = [row for row in windows if row["scorable"] == "True"]
    aggregate = {}
    if scored:
        rows = [{**row, "identity": row["window_id"], "vehicle_id": row["vehicle_day"], "date": row["vehicle_day"]}
                for row in scored]
        for key in ("J_S0_mm", "H_w_mm", "minADE_S0_mm"):
            values = scorer_module.aggregate(rows, key)
            aggregate[key] = {field: values[field] for field in ("total", "n_days", "n_recordings", "n_windows")}
        aggregate["share_L0"] = float(np.mean([row["zero_extension"] == "True" for row in scored]))
    return dict(split=split, windows=len(windows), scorable=len(scored), aggregate=aggregate,
                T6_max_abs_mm=max((float(row["T6_max_abs_mm"]) for row in scored), default=0.0))


def merge_arm(parts, destination, sorted_ids, scorer_module, split="train"):
    destination.mkdir()
    part_rows = [row for part in parts for row in read_csv(part / "windows.csv")]
    B.need([r["window_id"] for r in part_rows] == sorted_ids, f"merged windows differ: {destination}")
    fields = sorted(set().union(*(r.keys() for r in part_rows)))
    with (destination / "windows.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(part_rows)
    paths = [part / "actions.csv" for part in parts if (part / "actions.csv").is_file()]
    B.need(bool(paths), f"action output missing: {destination}")
    merge_actions(paths, destination / "actions.csv")
    summary = summarize(part_rows, scorer_module, split)
    B.save_json(destination / "SUMMARY.json", summary)
    B.log("SCORE_ARM_COMPLETE", arm=destination.name, windows=summary["windows"], scorable=summary["scorable"],
          t6_max_abs_mm=summary["T6_max_abs_mm"])
    return summary


def report_arms(out, windows, roster, metadata, summaries, indices, expected_actions):
    import d5
    import d5_reports
    import metrics
    from verify_cl826_p6 import r5_verdict

    extracted = {}
    for arm in (B.LEFT, B.RIGHT):
        root = out / arm
        values = metrics.same_arm_extract(root / "windows.csv", root / "actions.csv", metadata)
        B.need(set(values) == set(windows) and sum(r["J"] is not None for r in values.values()) == summaries[arm]["scorable"],
               f"extracted coverage differs: {arm}")
        action_count = {block: 0 for block in B.COVERAGE}
        for wid, row in values.items():
            if row["J"] is not None:
                action_count[windows[wid]["block"]] += indices[arm][wid]["n_actions"]
        # The CL799 qualifying mask supplies the same valid first 30 frames.
        B.need(action_count == expected_actions, f"required action support differs: {arm}")
        B.save_json(out / f"{arm}_per_window.json", values)
        extracted[arm] = values
        B.log("P3_PASS", arm=arm, windows=len(values), actions=action_count)
    identities = {}
    for day in roster:
        match = re.fullmatch(r"([0-9]{4}[.][0-9]{2}[.][0-9]{2})_(veh-[0-9]+)", day)
        B.need(match is not None, f"vehicle/day form differs from window list: {day}")
        identities[day] = dict(date=match[1], vehicle=match[2])
    result = {}
    for name in ("J", "H", "Hdel"):
        tables, coverage = d5.daily_tables(extracted[B.LEFT], extracted[B.RIGHT], roster, name)
        intervals = {key: d5.band(tables, d5.CONTRASTS[key]) for key in CONTRAST_NAMES}
        B.save_json(out / f"{name}_daily_tables.json", dict(zip(d5.BLOCKS, tables)))
        result[name] = dict(coverage=coverage, contrasts={**intervals, "c": "NA", "c_minus_delta": "NA"},
                            omit_one=d5_reports.omit_one(tables, roster, identities))
    j = result["J"]["contrasts"]
    verdict, checks = r5_verdict(j)
    e = j["e"]
    width = (e["upper"] - e["lower"]) / 2 if e["usable"] else None
    answer = dict(status=verdict, checks=checks, w_train_mm=width, delta_mm=d5.DELTA_MM,
                  metrics=result, summary=summaries)
    B.save_json(out / "READOUT.json", answer)
    raw = [out / "READOUT.json"]
    raw.extend(out / f"{metric}_daily_tables.json" for metric in ("J", "H", "Hdel"))
    for arm in (B.LEFT, B.RIGHT):
        raw.append(out / f"{arm}_per_window.json")
        raw.extend(out / arm / name for name in ("actions.csv", "windows.csv", "SUMMARY.json"))
    B.save_json(out / "OUTPUTS.json", {p.relative_to(out).as_posix(): dict(bytes=p.stat().st_size, sha256=B.digest(p)) for p in raw})
    B.log("CL826_READOUT", status=verdict, checks=checks, e=e, e_X=j["e_X"]["point"], e_Y=j["e_Y"]["point"],
          coverage=result["J"]["coverage"], w_train_mm=width, delta_mm=d5.DELTA_MM,
          readout_sha256=B.digest(out / "READOUT.json"), outputs_sha256=B.digest(out / "OUTPUTS.json"))


def production(args, CB, common, scoring, bound):
    global SHARED
    windows, roster, cache, _, metadata, arms, indices = bound
    package_dir = Path(__file__).resolve().parent
    table = target_table(args.incoming, args.targets_sha256, args.receipt_sha256, args.history_sha256, metadata)
    truth = scoring.DictTruth("train", table)
    scorer_module = scoring.load_ego_scorer(str(package_dir / "scorer"))
    out = args.output
    out.mkdir()
    views, partitions = out / "ledger_views", out / "score_parts"
    views.mkdir()
    partitions.mkdir()
    sorted_ids = sorted(windows, key=lambda wid: wid.encode("utf-8"))
    items = []
    for start in range(0, len(sorted_ids), args.partition_size):
        part = f"{start // args.partition_size:04d}"
        window_ids = sorted_ids[start:start + args.partition_size]
        for arm in (B.LEFT, B.RIGHT):
            view = views / f"{arm}_{part}"
            path = partitions / f"{arm}_{part}"
            subset_ledger(arms[arm], view, [indices[arm][wid] for wid in window_ids], common)
            items.append((arm, part, view, path, len(window_ids)))
    SHARED = scoring, cache, truth, package_dir / "scorer"
    B.log("SCORE_START", windows=len(windows), parts=len(items), workers=args.workers, partition_size=args.partition_size)
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
        parts = list(pool.map(score_part, items))
    summaries = {}
    for arm in (B.LEFT, B.RIGHT):
        own = [path for model, _, path in parts if arm == model]
        summaries[arm] = merge_arm(own, out / arm, sorted_ids, scorer_module)
    report_arms(out, windows, roster, metadata, summaries, indices, B.ACTIONS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("preflight", "score"))
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--incoming", type=Path)
    parser.add_argument("--targets-sha256")
    parser.add_argument("--receipt-sha256")
    parser.add_argument("--history-sha256")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--partition-size", type=int, default=128)
    args = parser.parse_args()
    code = Path(__file__).resolve().parent
    for filename, want in REGISTERED.items():
        B.pin(code / filename, want)
    CB, common, _, scoring = B.import_cl131(args.package)
    bound = bind(args, CB, common)
    if args.mode == "preflight":
        _, _, _, cache_index, _, arms, _ = bound
        try:
            validate_arm(arms[B.RIGHT], B.LEFT, cache_index, bound[0], common)
        except ValueError as exc:
            B.need(str(exc) == "M_X checkpoint differs", f"wrong refusal: {exc}")
            B.log("P1_SWAPPED_REFUSED", expected="M_X checkpoint differs", observed=str(exc))
        else:
            raise ValueError("swapped headers accepted")
        scoring.load_ego_scorer(str(code / "scorer"))
        B.log("P1_PREFLIGHT_PASS", windows=len(bound[0]), arms=2)
    else:
        B.need(all((args.output, args.incoming, args.targets_sha256, args.receipt_sha256, args.history_sha256)),
               "scoring arguments missing")
        production(args, CB, common, scoring, bound)


if __name__ == "__main__":
    main()
