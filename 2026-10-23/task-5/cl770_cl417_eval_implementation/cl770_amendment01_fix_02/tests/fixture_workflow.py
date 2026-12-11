"""Generate independent, purely synthetic files for the repaired normal entry."""
import csv
import importlib.util
import json
from pathlib import Path

import numpy as np

from amendment01 import same_arm as S


ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("cl770_fixture_provider", ROOT / "synthetic/provider.py")
PROVIDER = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(PROVIDER)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    S.write_once(path, value)


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def candidate(root, arm, seed, suffix=""):
    return dict(arm=arm, seed=seed, epoch=100, native_run_id=f"synthetic_{arm}_{seed}{suffix}",
                checkpoint_sha256=None, cut_sha256=S.hashlib.sha256(("cut:" + arm).encode()).hexdigest(),
                recipe_sha256=S.hashlib.sha256(b"fixed-synthetic-recipe").hexdigest(), expected_windows=24,
                access_registry=str((root / "registry").resolve()),
                authorizations={purpose: S.hashlib.sha256(f"{arm}:{seed}:{suffix}:{purpose}".encode()).hexdigest()
                                for purpose in ("minimum_usability_gate", "scoring")})


def synthetic_arrays(runtime, count, distance):
    occupied, candidates = min(count, 14), max(count - 14, 0)
    data = {}
    shape = dict(obj_trajs=(21, 2), obj_trajs_mask=(21,), obj_trajs_pos=(21, 3), obj_trajs_last_pos=(3,))
    for field, tail in shape.items():
        dtype = bool if field == "obj_trajs_mask" else np.float32
        data["s0_" + field] = np.zeros((15,) + tail, dtype=dtype)
        data["cand_" + field] = np.zeros((candidates,) + tail, dtype=dtype)
    neighbours = []
    for slot in range(1, occupied + 1):
        value = .00006 + slot * .000001
        data["s0_obj_trajs"][slot, :, 0] = value
        neighbours.append(float(np.float32(value)))
    data["s0_obj_trajs"][0, :, 0] = distance - sum(neighbours)
    data["s0_obj_trajs_mask"][:occupied + 1] = True
    for index in range(candidates):
        data["cand_obj_trajs"][index, :, 0] = .00001 + .000001 * index
        data["cand_obj_trajs_mask"][index] = True
    data.update(w_map_polylines=np.zeros((2, 3, 2), dtype=np.float32),
                w_map_polylines_mask=np.ones((2, 3), dtype=bool),
                w_track_index_to_predict=np.asarray(0, dtype=np.int64))
    return data


def make_arm(runtime, root, arm_candidate, case):
    root.mkdir(parents=True)
    cache, ledger, features = (root / name for name in ("cache", "ledger", "features"))
    for directory in (cache, ledger, ledger / "w", features):
        directory.mkdir()
    checkpoint = root / "checkpoint.json"
    write(checkpoint, dict(seed=arm_candidate["seed"], run_id=arm_candidate["native_run_id"], epoch_completed=100,
                           synthetic_model="sum-valid-neighbour-values-v1"))
    arm_candidate["checkpoint_sha256"] = S.digest(checkpoint)
    meta, cache_rows, ledger_rows, targets = {}, [], [], {}
    eval_rows, index_rows, indices = [], [], []
    offset = 0
    adapter = PROVIDER.SyntheticAdapter()
    for block in ("X", "Y", "other"):
        for day_index in range(8):
            count = (0, 3, 14, 15, 16)[day_index % 5]
            occupied, candidates = min(count, 14), max(count - 14, 0)
            vehicle = f"veh_{block}_{day_index % 2}"
            date = f"2026-01-{day_index + 1:02d}"
            day = date + "_" + vehicle
            recording = f"synthetic_record_{block}_{day_index:02d}"
            anchor = 1000000 + day_index * 100000
            wid = f"{recording}|{anchor}|ego"
            slots = ["ego"] + [f"slot-{j}" for j in range(1, occupied + 1)] + [None] * (14 - occupied)
            cand_ids = [f"candidate-{j}" for j in range(candidates)]
            effect = 0.0
            if case == "append" and arm_candidate["arm"] == "M_X":
                effect = (.002 + day_index * .00001 + (arm_candidate["seed"] - 20261007) * .0001) * \
                         (1 if block == "X" else -1 if block == "Y" else .1)
            elif case == "no_append_band" and arm_candidate["arm"] == "M_X":
                effect = .00005 * (day_index - 3.5)
            distance = .030 + day_index * .0001 + effect
            arrays = synthetic_arrays(runtime, count, distance)
            relative_arrays = f"arrays_{block}_{day_index}.npz"
            with (cache / relative_arrays).open("xb") as out:
                np.savez(out, **arrays)
            item = dict(window_id=wid, vehicle_day=day, recording_id=recording, N_w=count, slot_ids=slots,
                        cand_ids=cand_ids, status="cached", vehicle=vehicle, date=date,
                        model_timestamps_sha256=S.hashlib.sha256(f"timestamps:{wid}".encode()).hexdigest(),
                        synthetic_arrays=relative_arrays)
            meta[wid] = item
            meta_path = cache / f"meta_{block}_{day_index}.json"
            write(meta_path, item)
            cache_rows.append(dict(window_id=wid, meta_file=meta_path.name, meta_sha256=S.digest(meta_path)))
            predictions, side = runtime.ledger.run_window(adapter, item, arrays, 128)
            shard = ledger / "w" / f"{block}_{day_index}.npz"
            with shard.open("xb") as stream:
                np.savez(stream, **predictions, side_json=np.frombuffer(S.canonical(side).encode(), dtype=np.uint8))
            ledger_rows.append(dict(window_id=wid, file="w/" + shard.name, sha256=S.digest(shard),
                                    n_actions=len(predictions["a_type"])))
            targets[wid] = dict(gt=np.zeros((60, 4)).tolist(), mask=np.ones(60, dtype=bool).tolist())
    # The native converter consumes exact UTF-8 window order.
    for wid, item in sorted(meta.items(), key=lambda pair: pair[0].encode("utf-8")):
        candidates = max(item["N_w"] - 14, 0)
        widx = len(index_rows) if candidates else -1
        eval_rows.append(dict(window_id=wid, widx=widx, L_w=candidates))
        if candidates:
            index_rows.append(dict(window_id=wid, widx=widx, L_w=candidates, n_rows=14 * candidates, row_offset=offset))
            indices.extend((widx, slot, index, 0) for slot in range(1, 15) for index in range(candidates))
            offset += 14 * candidates
    with (cache / "WINDOWS.jsonl").open("x", encoding="utf-8") as out:
        for row in sorted(cache_rows, key=lambda row: row["window_id"]):
            out.write(S.canonical(row) + "\n")
    with (ledger / "LEDGER.jsonl").open("x", encoding="utf-8") as out:
        for row in sorted(ledger_rows, key=lambda row: row["window_id"]):
            out.write(S.canonical(row) + "\n")
    write(cache / "HEADER.json", dict(split="synthetic"))
    write(ledger / "HEADER.json", dict(split="synthetic", arm=arm_candidate["arm"], seed=arm_candidate["seed"],
        model=dict(run_id=arm_candidate["native_run_id"], checkpoint_sha256=arm_candidate["checkpoint_sha256"], epoch_completed=100)))
    write_csv(features / "eval_windows.csv", eval_rows)
    write_csv(features / "windows_index.csv", index_rows)
    for name, values in (("index_oi.npy", np.asarray(indices, dtype=np.int64).reshape(-1, 4)),
                         ("x_oi.npy", np.zeros((offset, 1))), ("x_o.npy", np.zeros((14 * len(index_rows), 1)))):
        with (features / name).open("xb") as stream:
            np.save(stream, values, allow_pickle=False)
    write(features / "MANIFEST.json", {name: dict(sha256=S.digest(features / name))
                                       for name in runtime.converter_common.BINDING_FILES})
    write(root / "metadata.json", meta)
    write(root / "truth.json", dict(candidate=arm_candidate, windows=targets))
    return dict(ledger=ledger, cache=cache, features=features, metadata=root / "metadata.json",
                truth=root / "truth.json", checkpoint=checkpoint)


def make_case(runtime, root, case="append", second="available"):
    root = Path(root).resolve()
    root.mkdir(parents=True, exist_ok=True)
    if case not in {"append", "no_append", "no_append_band"} or second not in {"available", "waiting", "unavailable", "interrupted"}:
        raise ValueError("unknown fixture scenario")
    first = {arm: candidate(root, arm, 20261007) for arm in ("M_X", "M_Y")}
    selections = {arm: candidate(root, arm, 20261008) for arm in ("M_X", "M_Y")}
    actual_second = {arm: dict(value, authorizations=dict(value["authorizations"])) for arm, value in selections.items()} \
                    if second == "available" else {}
    arm_files = {"20261007": {}, "20261008": {}}
    for arm, value in first.items():
        arm_files["20261007"][arm] = make_arm(runtime, root / "inputs" / f"first_{arm}", value, case)
    for arm, value in actual_second.items():
        arm_files["20261008"][arm] = make_arm(runtime, root / "inputs" / f"second_{arm}", value, case)
    meta = S.load(arm_files["20261007"]["M_X"]["metadata"])
    authority = {wid: dict(recording=item["recording_id"], vehicle_day=item["vehicle_day"],
                            block=item["recording_id"].split("_")[2]) for wid, item in meta.items()}
    roster = {row["vehicle_day"]: row["block"] for row in authority.values()}
    identities = {item["vehicle_day"]: dict(vehicle=item["vehicle"], date=item["date"]) for item in meta.values()}
    # Baseline generation is a separate synthetic environment task and native run;
    # no first/second CL417 source is scored during fixture preparation.
    historical_candidate = candidate(root, "M_X", 20261007, "_historical_environment")
    historical_files = make_arm(runtime, root / "inputs/historical_environment", historical_candidate, "no_append")
    identity = S.ArmIdentity(**{key: historical_candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
    registry = S.AccessLedger(root / "fixture_baseline_registry")
    claim = registry.claim(identity, "a" * 64)
    score = root / "saved_historical_score"
    S.score_and_store(runtime, identity, claim, historical_files["ledger"], historical_files["cache"], "synthetic-provider",
                      lambda: PROVIDER.truth(historical_candidate, historical_files, "scoring"), score,
                      synthetic_scorer=PROVIDER.SCORER, synthetic_scorer_identity=S.digest(ROOT / "synthetic/provider.py"))
    historical_entries = []
    for seed in (20261006, 20261007, 20261008):
        arrays, info = runtime.converter.build_slice(seed, str(score / "score/actions.csv"), str(score / "score/windows.csv"),
            str(score / "store.npz"), str(historical_files["cache"]), str(historical_files["features"]))
        output = root / f"saved_historical_slice_{seed}"
        runtime.converter.write_slice(str(output), seed, "synthetic", arrays, {}, str(historical_files["features"]), info)
        entry = dict(system=seed, actions=str(score / "score/actions.csv"), windows=str(score / "score/windows.csv"),
                     slice=str(output), features=str(historical_files["features"]), metadata=S.load(historical_files["metadata"]))
        sources = dict(windows=Path(entry["windows"]), actions=Path(entry["actions"]),
                       slice_header=output / "HEADER.json", features=historical_files["features"] / "MANIFEST.json")
        entry["expected_sources"] = {name: S.digest(path) for name, path in sources.items()}
        historical_entries.append(entry)
    observed = runtime.metrics.same_arm_extract(score / "score/windows.csv", score / "score/actions.csv", S.load(historical_files["metadata"]))
    official = [dict(observed) for _ in range(3)]
    known_city = [day for day, block in roster.items() if block == "X" or int(day[8:10]) <= 5]
    data_values = dict(authority=authority, roster=roster, identity_fields=identities, known_city_days=known_city,
                       exclusion_hits=dict(tight=[next(iter(authority))], wide=list(authority)[:2]), official_systems=official)
    data = {}
    for name, value in data_values.items():
        path = root / "inputs" / (name + ".json")
        write(path, value)
        data[name] = path.relative_to(root).as_posix()
    event_path = root / "inputs/second_observation.json"
    state = "finished" if second == "available" else "waiting" if second == "waiting" else "interrupted"
    write(event_path, dict(schema="cl417-synthetic-run-observation-v1", kind=state, source="synthetic-fixed-run-observation", runs={arm: dict(
        native_run_id=value["native_run_id"], seed=20261008, epoch_completed=100 if state == "finished" else 0 if state == "waiting" else 50,
        state=state) for arm, value in selections.items()}))
    relative_files = {seed: {arm: {key: path.relative_to(root).as_posix() for key, path in files.items()}
                                   for arm, files in arms.items()} for seed, arms in arm_files.items()}
    return dict(first=first, second=actual_second, second_selection=selections, arm_files=relative_files, data=data,
                historical_entries=historical_entries, second_observation=event_path.relative_to(root).as_posix())
