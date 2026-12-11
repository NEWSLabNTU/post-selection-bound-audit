"""Generate all evaluation inputs locally. No real data paths enter a fixture."""
import csv
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import pickle

import h5py
import numpy as np

from amendment01.common import digest, load, object_digest, write_once
from amendment01.native_inputs import MODE, PROJECT, registration_form
from amendment01.native_provider import BINDING_SHA, SCORE_HOME
from amendment01.release import AMENDMENT, CONFIRMATION, DISPATCH
from amendment01.same_arm import ArmIdentity
from amendment01.workflow import now
from fixtures.model_forward import ForwardFixture

ARMS = ("M_X", "M_Y")


def save_bytes(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)


def csv_rows(path, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def npz(path, **members):
    with path.open("xb") as stream:
        np.savez(stream, **members)


def layout():
    rows = []
    for block in ("X", "Y", "other"):
        for day in range(6):
            vehicle = f"fixture_{block}_{day % 2}"
            date = f"2026-01-{day + 1:02d}"
            for j in range(3 if block == "X" and day == 0 else 1):
                recording = f"rec_{block}_{day:02d}_{1 if j == 2 else 0}"
                anchor = 50000000 + j * 100000
                rows.append(dict(block=block, day=day, vehicle=vehicle, date=date, recording_id=recording,
                                 vehicle_day=f"{date}_{vehicle}", anchor_us=anchor,
                                 window_id=f"{recording}|{anchor}|ego", count=(0, 3, 14, 15, 16, 3)[day]))
    return sorted(rows, key=lambda row: row["window_id"].encode("utf-8"))


def make_arrays(item, arm, seed):
    count = item["count"]
    occ, remainder = min(14, count), max(count - 14, 0)
    arrays = {}
    shapes = {"obj_trajs": (21, 2), "obj_trajs_mask": (21,), "obj_trajs_pos": (21, 3), "obj_trajs_last_pos": (3,)}
    for name, tail in shapes.items():
        dtype = bool if name == "obj_trajs_mask" else np.float32
        arrays["s0_" + name] = np.zeros((15, *tail), dtype=dtype)
        arrays["cand_" + name] = np.zeros((remainder, *tail), dtype=dtype)
    arrays["s0_obj_trajs_mask"][:occ + 1] = True
    arrays["cand_obj_trajs_mask"][:] = True
    arrays["s0_obj_trajs"][0, :, 0] = .125 * np.arange(-20, 1)
    for slot in range(1, occ + 1):
        arrays["s0_obj_trajs"][slot, :, 0] = (40 + slot + item["day"]) * .000001
    for slot in range(remainder):
        arrays["cand_obj_trajs"][slot, :, 0] = (6 + slot) * .000001
    sign = {"X": 1, "Y": -1, "other": 0}[item["block"]]
    delta = sign * (.002 + item["day"] * .00002 + (seed == 20261008) * .0001) if arm == "M_X" else 0.0
    maps = np.zeros((2, 3, 2), dtype=np.float32)
    maps[0, 0, 0] = .03 + delta + item["day"] * .0001
    arrays.update(w_map_polylines=maps, w_map_polylines_mask=np.ones((2, 3), dtype=bool),
                  w_map_polylines_center=np.zeros((2, 3), dtype=np.float32),
                  w_track_index_to_predict=np.asarray(0, dtype=np.int64),
                  w_center_objects_world=np.zeros(10, dtype=np.float32), w_map_center=np.zeros(2, dtype=np.float32))
    return arrays


def features(runtime, target, layout_rows, fault=None):
    target.mkdir()
    ev, idx_rows, indices = [], [], []
    offset = 0
    for item in layout_rows:
        c = max(item["count"] - 14, 0)
        widx = len(idx_rows) if c else -1
        ev.append(dict(window_id=item["window_id"], widx=widx, L_w=c))
        if c:
            idx_rows.append(dict(window_id=item["window_id"], widx=widx, L_w=c, n_rows=14*c, row_offset=offset))
            indices.extend((widx, slot, k, 0) for slot in range(1, 15) for k in range(c))
            offset += 14*c
    csv_rows(target / "eval_windows.csv", ev)
    csv_rows(target / "windows_index.csv", idx_rows)
    for name, array in (("index_oi.npy", np.asarray(indices, dtype=np.int64).reshape(-1, 4)),
                        ("x_oi.npy", np.zeros((offset, 1))), ("x_o.npy", np.zeros((14*len(idx_rows), 1)))):
        with (target / name).open("xb") as stream:
            np.save(stream, array, allow_pickle=False)
    binds = {name: {"sha256": digest(target / name)} for name in runtime.converter_common.BINDING_FILES}
    if fault == "convert":
        binds["x_oi.npy"]["sha256"] = "0" * 64
    write_once(target / "MANIFEST.json", binds)


def make_arm(runtime, root, target, arm, seed, rows, fault=None, *, historical=False, external=None):
    target.mkdir(parents=True)
    paths = {role: target / name for role, name in (
        ("cache", "cache"), ("ledger", "ledger"), ("features", "features"), ("scene_root", "scenes"),
        ("metadata", "metadata.json"), ("window_list", "windows.csv"), ("matched", "matched.csv"),
        ("scene_manifest", "manifest.json"), ("truth", "labels.h5"), ("checkpoint", "epoch100.json"),
        ("minimum_usability_gate", "joint_f3.json"), ("scoring", "scoring.json"), ("t1_book", "t1.npz"))}
    checkpoint = paths["checkpoint"]
    run_id = f"local_{target.name}_{seed}"
    write_once(checkpoint, dict(schema="generated-forward-fixture-v1", native_run_id=run_id, epoch=100))
    candidate = dict(arm=arm, seed=seed, epoch=100, native_run_id=run_id, checkpoint_sha256=digest(checkpoint),
                     cut_sha256=object_digest(["generated_cut", arm]), recipe_sha256=object_digest("generated_recipe"),
                     access_registry=str(root / "registry"), authorizations={}, expected_windows=len(rows))
    paths["cache"].mkdir()
    (paths["cache"] / "w").mkdir()
    paths["scene_root"].mkdir()
    manifest, raw_rows, cache_index, metadata, t1_book, targets = [], [], [], {}, {}, {}
    pin_overrides = {}
    # History table is separate from the first- and second-pair H5 fixtures.
    h5 = h5py.File(paths["truth"], "x") if not historical else None
    try:
        for i, row in enumerate(rows):
            wid = row["window_id"]
            key = runtime.common.shard_key(wid)
            row_fault = fault if i == 0 else None
            scene_name = f"s{i:02d}.pkl"
            scenario = f"fixture_scenario_{i}"
            scene_path = paths["scene_root"] / scene_name
            group = "ego_" + key
            valid = np.ones(81, dtype=bool)
            if row_fault == "future":
                valid[24] = False
            sdc = "wrong_ego" if row_fault == "ego" else "ego"
            scene = {"metadata": {"ts": np.arange(81, dtype=np.float64)*.1, "sdc_id": sdc},
                     "tracks": {sdc: {"type": "VEHICLE", "state": {"valid": valid, "position": np.zeros((81, 3))}}}}
            scene_bytes = pickle.dumps(scene, protocol=4)
            expected_scene = hashlib.sha256(scene_bytes).hexdigest()
            if row_fault == "alias":
                scene_path.symlink_to(external)
                pin_overrides[scene_path.relative_to(root).as_posix()] = expected_scene
            else:
                save_bytes(scene_path, scene_bytes + (b"X" if row_fault == "scene_digest" else b""))
            if row_fault == "scene_digest":
                pin_overrides[scene_path.relative_to(root).as_posix()] = expected_scene
            timestamps = object_digest([wid, "model timestamps synthetic"])
            manifest.append(dict(recording_id=row["recording_id"], actual_anchor_timestamp_us=row["anchor_us"],
                                 scenario_id=scenario, path=scene_name, sha256=expected_scene))
            raw_rows.append(dict(recording_id=row["recording_id"], actual_anchor_timestamp_us=row["anchor_us"] + (1 if row_fault == "anchor" else 0),
                                 model_timestamps_sha256=timestamps, vehicle_day=row["vehicle_day"]))
            arrays = make_arrays(row, arm, seed)
            count = row["count"]
            occ = min(14, count)
            item = dict(window_id=wid, recording_id=row["recording_id"], anchor_us=row["anchor_us"], vehicle_day=row["vehicle_day"],
                        model_timestamps_sha256=timestamps, status="cached", scenario_id=scenario, scene_sha256=expected_scene,
                        sdc_id="ego", h5_group=group, N_w=count,
                        slot_ids=["ego"] + [f"slot-{k}" for k in range(1, occ+1)] + [None]*(14-occ),
                        cand_ids=[f"cand-{k}" for k in range(max(0, count-14))])
            metadata[wid] = item
            meta_path, array_path = paths["cache"] / "w" / (key + ".json"), paths["cache"] / "w" / (key + ".npz")
            write_once(meta_path, item)
            npz(array_path, **arrays)
            cache_index.append(dict(window_id=wid, status="cached", meta_file=meta_path.relative_to(paths["cache"]).as_posix(),
                                    meta_sha256=digest(meta_path), npz_file=array_path.relative_to(paths["cache"]).as_posix(),
                                    npz_sha256=digest(array_path)))
            for name in runtime.common.T1_FIELDS:
                src = ("s0_" if name in runtime.common.AGENT_FIELDS else "w_") + name
                t1_book[key + "_" + name] = np.array(arrays[src], copy=True)
            gt = np.zeros((60, 4), dtype=np.float64)
            if fault == "threshold_fail":
                gt[:, 0] = .125 * np.arange(1, 61)
            mask = np.ones(60, dtype=np.bool_)
            if row_fault in {"future", "mask_mismatch"}:
                mask[3] = False
            targets[wid] = (gt, mask)
            if h5 is not None:
                if row_fault == "h5_external":
                    h5[group] = h5py.ExternalLink(str(external), "/unadmitted_fixture_group")
                else:
                    g = h5.create_group(group)
                    g.create_dataset("center_gt_trajs", data=gt)
                    if row_fault != "missing_field":
                        g.create_dataset("center_gt_trajs_mask", data=mask)
    finally:
        if h5 is not None:
            h5.close()
    write_once(paths["metadata"], metadata)
    write_once(paths["scene_manifest"], {"scenes": manifest})
    csv_rows(paths["window_list"], raw_rows)
    matched = {row["recording_id"]: row["vehicle_day"] for row in rows if fault != "one_day" or row["vehicle_day"] == rows[0]["vehicle_day"]}
    csv_rows(paths["matched"], [dict(recording_id=rec, vehicle_day=day) for rec, day in sorted(matched.items())])
    write_once(paths["cache"] / "HEADER.json", dict(split="synthetic" if historical else "dev",
               scene_manifest_sha256=digest(paths["scene_manifest"]), window_list_sha256=digest(paths["window_list"])))
    save_bytes(paths["cache"] / "WINDOWS.jsonl", b"".join((json.dumps(row, sort_keys=True) + "\n").encode() for row in cache_index))
    npz(paths["t1_book"], **t1_book)
    adapter = ForwardFixture(candidate, checkpoint)
    adapter.identity = dict(run_id=run_id, checkpoint_sha256=digest(checkpoint), epoch_completed=100,
                            backend="generated_cpu_forward")
    runtime.ledger.run_ledger(str(paths["cache"]), str(paths["ledger"]), adapter, batch_size=128, log=lambda _: None)
    # Native ledger headers bind model identity. These two new-arm fields are wrapper metadata.
    ledger_header = paths["ledger"] / "HEADER.json"
    old_header = load(ledger_header)
    ledger_header.write_text(json.dumps(dict(old_header, arm=arm, seed=seed), sort_keys=True) + "\n", encoding="utf-8")
    features(runtime, paths["features"], rows, fault)
    bound_a1 = runtime.common.sha256_json([[row["recording_id"], row["actual_anchor_timestamp_us"], row["model_timestamps_sha256"]]
                                          for row in raw_rows if row["recording_id"] in matched])
    return candidate, paths, metadata, bound_a1, pin_overrides, targets


def historical_inputs(runtime, root, rows):
    out = root / "inputs/historical"
    _, sources, metadata, _, _, targets = make_arm(runtime, root, out / "fixture", "M_X", 20261007, rows, historical=True)
    truth = runtime.scoring.DictTruth("synthetic", targets)
    score = out / "score"
    dir_scorer = str(runtime.root / SCORE_HOME)
    runtime.scoring.score_ledger(str(sources["ledger"]), str(sources["cache"]), truth, dir_scorer, str(score))
    es = runtime.scoring.load_ego_scorer(dir_scorer)
    store = out / "store.npz"
    runtime.store.save(str(store), runtime.store.collect(es, str(sources["ledger"]), truth, runtime.ledger,
                       runtime.common.SCORE_FRAMES, log=None), {"split": "synthetic", "purpose": "scoring"})
    windows, actions = score / "windows.csv", score / "actions.csv"
    entries, official = [], []
    for seed in (20261006, 20261007, 20261008):
        directory = out / f"slice_{seed}"
        arrays, info = runtime.converter.build_slice(seed, str(actions), str(windows), str(store),
                             str(sources["cache"]), str(sources["features"]))
        runtime.converter.write_slice(str(directory), seed, "synthetic", arrays, {}, str(sources["features"]), info)
        expected = {k: digest(path) for k, path in (("windows", windows), ("actions", actions),
                    ("slice_header", directory / "HEADER.json"), ("features", sources["features"] / "MANIFEST.json"))}
        entries.append(dict(system=seed, windows=str(windows), actions=str(actions), slice=str(directory),
                            features=str(sources["features"]), metadata=metadata, expected_sources=expected))
        official.append(runtime.metrics.same_arm_extract(windows, actions, metadata))
    return entries, official


def build(runtime, root, scenario, sentinel):
    root.mkdir()
    base = root / "inputs"
    impl = {path.name: digest(path) for path in (PROJECT / "amendment01").glob("*.py")}
    impl_sha = object_digest(impl)
    all_pins = {}

    def rel(path):
        return path.relative_to(root).as_posix()

    def add(path, content):
        write_once(path, content)
        all_pins[rel(path)] = digest(path)
        return {"path": rel(path), "sha256": all_pins[rel(path)]}

    rows = layout()
    history, official = historical_inputs(runtime, root, rows)
    if scenario == "missing_b3":
        history = history[:-1]
    history_pin = add(base / "history.json", history)
    authority = {row["window_id"]: dict(recording=row["recording_id"], vehicle_day=row["vehicle_day"], block=row["block"]) for row in rows}
    roster = {row["vehicle_day"]: row["block"] for row in rows}
    identity = {row["vehicle_day"]: dict(vehicle=row["vehicle"], date=row["date"]) for row in rows}
    data = {name: add(base / (name + ".json"), value) for name, value in (
        ("authority", authority), ("roster", roster), ("identity_fields", identity), ("official_systems", official),
        ("known_city_days", sorted(day for day, block in roster.items() if block != "Y" or day[8:10] < "05")),
        ("exclusion_hits", dict(tight=list(authority)[:1], wide=list(authority)[:2])))}
    protected = {ref["path"]: ref["sha256"] for ref in (
        add(base / "p6_originals/academic_identity.json", {"fictional": True, "identity": "original"}),
        add(base / "p6_originals/manifest.json", {"fixture": "independent P6 baseline"}))}
    p6 = add(base / "p6.json", protected)
    assets = {"20261007": {}, "20261008": {}}
    overrides = {}
    scenarios = {"pass", "repeat_fail", "no_support", "mixed"}
    first_fault = {"first_fail": "threshold_fail", "scene_digest": "scene_digest", "ego": "ego",
                   "anchor": "anchor", "future": "future", "mask_mismatch": "mask_mismatch", "alias": "alias",
                   "missing_field": "missing_field", "h5_external": "h5_external", "convert": "convert"}.get(scenario)
    for seed, heading in ((20261007, "first"), (20261008, "second")):
        if seed == 20261008 and scenario not in scenarios:
            continue
        for arm in ARMS:
            fault = first_fault if seed == 20261007 and arm == "M_X" else None
            if seed == 20261008:
                fault = {("repeat_fail", "M_Y"): "threshold_fail", ("no_support", "M_Y"): "one_day",
                         ("mixed", "M_X"): "threshold_fail", ("mixed", "M_Y"): "mask_mismatch"}.get((scenario, arm))
            candidate, paths, _, a1, mismatch, _ = make_arm(runtime, root, base / (heading + "_" + arm),
                         arm, seed, rows, fault, external=sentinel)
            assets[str(seed)][arm] = (candidate, paths, a1)
            overrides.update(mismatch)
    all_pins.update({rel(path): digest(path) for path in sorted(base.rglob("*")) if path.is_file() and not path.is_symlink()})
    all_pins.update(overrides)
    from amendment01.native_provider import source_pins

    class Pins:
        def path_pin(self, path):
            return all_pins[rel(path)]

    for roles in assets.values():
        for arm, (candidate, files, a1) in roles.items():
            for purpose in ("minimum_usability_gate", "scoring"):
                registration = registration_form(root, candidate, purpose, sources=source_pins(Pins(), files),
                                    implementation=impl_sha, source_binding=BINDING_SHA, a1_identities=a1)
                if purpose == "minimum_usability_gate" and arm == "M_X" and candidate["seed"] == 20261007:
                    if scenario == "wrong_purpose":
                        registration["purpose"] = "scoring"
                    if scenario == "wrong_arm":
                        registration["identity"]["arm"] = "M_Y"
                candidate["authorizations"][purpose] = add(files[purpose], registration)["sha256"]
    candidates = {seed: {arm: value[0] for arm, value in pairs.items()} for seed, pairs in assets.items()}
    selections = {arm: dict(value, checkpoint_sha256=None) for arm, value in candidates["20261008"].items()}
    if not selections:
        selections = {arm: dict(candidates["20261007"][arm], seed=20261008, native_run_id=f"local_second_{arm}_20261008",
                               checkpoint_sha256=None, authorizations={}) for arm in ARMS}
    descriptor = {seed: {arm: {name: rel(path) for name, path in value[1].items()} for arm, value in pairs.items()}
                  for seed, pairs in assets.items()}
    if scenario == "outside":
        descriptor["20261007"]["M_X"]["truth"] = str(sentinel)
    frozen = add(base / "arm_files.json", descriptor)
    first = add(base / "first_candidates.json", candidates["20261007"])
    second = add(base / "second_candidates.json", candidates["20261008"]) if candidates["20261008"] else None
    plan = add(base / "plan.json", dict(first=candidates["20261007"], second=selections, recovery_policy={"allow_resume": False}))
    observation = add(base / "second_observation.json", dict(schema="cl417-synthetic-run-observation-v1",
         runs={arm: dict(native_run_id=selected["native_run_id"], seed=20261008, epoch_completed=0, state="waiting")
               for arm, selected in selections.items()}))
    provider = {"path": "amendment01/native_provider.py", "sha256": impl["native_provider.py"]}
    fixture = {"path": "fixtures/model_forward.py", "sha256": digest(PROJECT / "fixtures/model_forward.py")}
    preaccess = add(base / "preaccess.json", dict(schema="cl417-preaccess-v1", created_at=now(),
                 first_candidates_sha256=object_digest(candidates["20261007"]), plan_sha256=plan["sha256"],
                 implementation_sha256=impl_sha, data_sha256=object_digest({key: ref["sha256"] for key, ref in data.items()}),
                 provider_sha256=provider["sha256"], model_fixture_sha256=fixture["sha256"], source_binding_sha256=BINDING_SHA))
    inv = add(base / "inventory.json", all_pins)
    request = dict(root=str(root), mode=MODE, implementation_files=impl, workspace=str(PROJECT / "upstream"), provider=provider,
                   model_fixture=fixture, inventory=inv, data=data, plan=plan, preaccess=preaccess, p6_baseline=p6,
                   first_candidates=first, second_candidates=second, arm_files=frozen, historical_entries=history_pin,
                   registry=str(root / "registry"), second_observation=observation,
                   profile=dict(amendment_sha256=AMENDMENT, confirmation_sha256=CONFIRMATION, dispatch_sha256=DISPATCH, s3=True))
    if scenario == "wrong_code":
        request["implementation_files"] = dict(impl, **{"native_provider.py": "0" * 64})
    if scenario == "new_registry":
        request["registry"] = str(root / "other_registry")
    if scenario == "live_mode":
        request["mode"] = "live"
    if scenario == "p6_differs":
        (base / "p6_originals/academic_identity.json").write_text('{"fictional":true,"identity":"changed"}\n', encoding="utf-8")
    return request
