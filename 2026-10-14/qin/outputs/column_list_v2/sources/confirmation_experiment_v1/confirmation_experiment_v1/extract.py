"""Reuse the audited native pool extractor, then lock a new recording panel."""
import importlib
from pathlib import Path
import sys

from .data import (digest_json, order_key, read_json, recording_id, sha256,
                   signed, stage_lock, verified, write_json)


def native_runtime(project):
    """Import exactly the user's project; never recreate tensor features here."""
    project = Path(project).resolve()
    if not (project / "diagnostics" / "extract.py").is_file():
        raise ValueError("Missing audited diagnostics.extract in project: " + str(project))
    sys.path.insert(0, str(project))
    extraction = importlib.import_module("diagnostics.extract")
    helpers = importlib.import_module("diagnostics.scene_selection")
    original = importlib.import_module("Wayformer.wf_dataset")
    scenario_helpers = importlib.import_module("utils.common_utils")
    for module in (extraction, helpers, original, scenario_helpers):
        file = Path(module.__file__).resolve()
        if project not in file.parents:
            raise ValueError("Wrong source project already imported: " + str(file))
    if int(original.config.NUM_AGENTS) != 19:
        raise ValueError("Native pipeline must retain original NUM_AGENTS=19 (ego+18)")
    config = original.config
    if (int(config.NUM_PAST_POSES), int(config.NUM_FUTURE_POSES),
            float(config.PAST_TIME_HORIZON), float(config.FUTURE_TIME_HORIZON)) != (20, 30, 2., 3.):
        raise ValueError("Native history/future sampling contract changed from 20/2s and 30/3s")
    source_files = {
        str(Path(module.__file__).relative_to(project)): sha256(module.__file__)
        for module in (extraction, helpers, original, scenario_helpers)
    }
    return dict(extract_scenario=extraction.extract_scenario,
                filter_kwargs=helpers.manifest_filter_kwargs,
                scenario_map=scenario_helpers.get_scenario_map(), source_sha256=source_files,
                past_time_horizon=float(config.PAST_TIME_HORIZON),
                future_time_horizon=float(config.FUTURE_TIME_HORIZON))


def native_scenario(candidate, plan, args, runtime):
    """Same SDK mapping, offset and subsample as diagnostics.__main__.scenarios."""
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_builder import NuPlanScenarioBuilder
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioMapping
    from nuplan.planning.scenario_builder.scenario_filter import ScenarioFilter
    from nuplan.planning.utils.multithreading.worker_parallel import SingleMachineParallelExecutor
    builder = NuPlanScenarioBuilder(
        data_root=plan["data_root"], map_root=args.map_root, sensor_root=None,
        db_files=[candidate["database"]], map_version=getattr(args, "map_version", "nuplan-maps-v1.0"),
        scenario_mapping=ScenarioMapping(scenario_map=runtime["scenario_map"], subsample_ratio_override=.5))
    kwargs = runtime["filter_kwargs"]([candidate])
    # A multiple-tag anchor has a deterministic metadata-only first tag.
    kwargs["scenario_types"] = [candidate["scenario_type"]]
    rows = builder.get_scenarios(ScenarioFilter(**kwargs),
                                 SingleMachineParallelExecutor(use_process_pool=False))
    rows = [row for row in rows if str(row.token) == candidate["scenario_token"]]
    if len(rows) > 1:
        raise ValueError("Native builder returned ambiguous duplicate scenario anchors")
    return rows[0] if rows else None


def check_database(candidate, state):
    path = Path(candidate["database"])
    before = path.stat()
    if (before.st_size, before.st_mtime_ns) != (candidate["database_bytes"], candidate["database_mtime_ns"]):
        raise ValueError("Database changed after outcome-blind metadata plan: " + str(path))
    key = str(path)
    if key not in state["database_checks"]:
        print("Fingerprinting selected database:", path.name, flush=True)
        state["database_checks"][key] = dict(bytes=before.st_size, mtime_ns=before.st_mtime_ns,
                                             sha256=sha256(path))
        after = path.stat()
        if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise ValueError("Database changed during fingerprinting")


def _accepted_row(candidate, metadata, pool, anchor):
    if metadata["timestamp_us"] != anchor:
        raise ValueError("Native pool timestamp differs from independently read scenario iteration anchor")
    return dict(scene_id=candidate["scene_id"], scenario_token=candidate["scenario_token"],
                iteration=0, timestamp_us=int(anchor), logfile=candidate["logfile"], group=candidate["group"],
                location=candidate["location"], scenario_type=candidate["scenario_type"],
                seed_timestamp_us=candidate["seed_timestamp_us"],
                seed_minus_iteration_anchor_us=candidate["seed_timestamp_us"] - int(anchor),
                N=int(metadata["N"]), K=int(metadata["K"]), pool_sha256=sha256(pool),
                metadata_sha256=sha256(pool.with_suffix(".json")), database=candidate["database"])


def extract_pools(args):
    plan_path, output = Path(args.plan).resolve(), Path(args.output).resolve()
    plan = verified(plan_path)
    if plan.get("protocol") != "independent_recording_transfer_confirmation_v1":
        raise ValueError("Unexpected candidate-plan protocol")
    runtime = native_runtime(args.project)
    state_path = output / "extraction_audit.json"
    with stage_lock(output):
        if state_path.exists():
            state = verified(state_path)
            if (state["plan_signature"] != plan["signature"] or
                    state["source_sha256"] != runtime["source_sha256"] or
                    state["map_root"] != str(Path(args.map_root).resolve()) or
                    state["map_version"] != getattr(args, "map_version", "nuplan-maps-v1.0")):
                raise ValueError("Native source/map/plan changed; preserving existing extraction")
            state.pop("signature", None)
            if state["status"] == "complete":
                print("Native extraction already complete; no pools re-extracted.", flush=True)
                return state
        else:
            state = dict(schema=1, plan_signature=plan["signature"], source_sha256=runtime["source_sha256"],
                         map_root=str(Path(args.map_root).resolve()),
                         map_version=getattr(args, "map_version", "nuplan-maps-v1.0"),
                         database_checks={}, attempts=[], accepted=[], status="in_progress",
                         model_inference_performed=False)
        accepted_groups = {row["group"] for row in state["accepted"]}
        if any(group in plan["excluded_recordings"] for group in accepted_groups):
            raise ValueError("Mini/observed recording appeared in extraction")
        # Immutable recorded decisions prevent later replacement of accepted scenes.
        decided = {row["scene_id"] for row in state["attempts"] if row["status"] != "technical_error"}
        from ._engine.common import load_pool
        for row in state["accepted"]:
            path = output / (row["scene_id"] + ".npz")
            load_pool(path)
            if sha256(path) != row["pool_sha256"] or sha256(path.with_suffix(".json")) != row["metadata_sha256"]:
                raise ValueError("Accepted pool changed: " + row["scene_id"])
        write_json(state_path, signed(state))
        for group in plan["groups"]:
            if len(state["accepted"]) == plan["requested_size"]:
                break
            if group["group"] in accepted_groups:
                continue
            for candidate in group["candidates"]:
                if candidate["scene_id"] in decided:
                    continue
                sid = candidate["scene_id"]
                attempt = dict(scene_id=sid, group=candidate["group"], scenario_type=candidate["scenario_type"])
                try:
                    check_database(candidate, state)
                    scenario = native_scenario(candidate, plan, args, runtime)
                    if scenario is None:
                        attempt["status"] = "builder_not_returned"
                        state["attempts"].append(attempt)
                        write_json(state_path, signed(state))
                        continue
                    anchor = int(scenario.get_time_point(0).time_us)
                    start, end = candidate["database_timestamp_range_us"]
                    required_start = anchor - int(runtime["past_time_horizon"] * 1e6)
                    required_end = anchor + int(runtime["future_time_horizon"] * 1e6)
                    if required_start < start or required_end > end:
                        attempt.update(status="history_future_outside_database_bounds",
                                       anchor_timestamp_us=anchor, required_interval_us=[required_start, required_end],
                                       database_interval_us=[start, end])
                        state["attempts"].append(attempt)
                        write_json(state_path, signed(state))
                        continue
                    if recording_id(candidate["logfile"]) != candidate["group"]:
                        raise ValueError("Candidate parent grouping differs from logfile")
                    # Native tensor extractor may write NPZ before JSON; keep both
                    # private until its entire baseline/token/hash contract passes.
                    staging = output / "pending" / sid
                    pool = staging / (sid + ".npz")
                    if pool.exists() or pool.with_suffix(".json").exists():
                        if pool.exists() and pool.with_suffix(".json").exists():
                            arrays, metadata = load_pool(pool)
                        else:
                            raise ValueError("Partial native pool exists; inspect pending directory before resuming: " + sid)
                    else:
                        runtime["extract_scenario"](scenario, staging, 0)
                        arrays, metadata = load_pool(pool)
                    if metadata["timestamp_us"] != anchor:
                        raise ValueError("Pool anchor mismatch")
                    if metadata["N"] <= 18:
                        attempt.update(status="no_full_r1_shell_N_le_K", N=metadata["N"])
                        state["attempts"].append(attempt)
                        write_json(state_path, signed(state))
                        continue
                    row = _accepted_row(candidate, metadata, pool, anchor)
                    destination = output / pool.name
                    for source, target in ((pool, destination), (pool.with_suffix(".json"), destination.with_suffix(".json"))):
                        if target.exists():
                            if sha256(source) != sha256(target):
                                raise FileExistsError("Untracked extracted pool differs: " + str(target))
                        else:
                            # Copy staging, then atomic promotion; source is retained
                            # so interrupted two-file promotions can resume safely.
                            import shutil
                            temporary = target.with_suffix(target.suffix + ".copying")
                            shutil.copyfile(source, temporary)
                            temporary.replace(target)
                    row.update(pool_sha256=sha256(destination), metadata_sha256=sha256(destination.with_suffix(".json")))
                    state["accepted"].append(row)
                    accepted_groups.add(candidate["group"])
                    attempt.update(status="accepted", N=metadata["N"])
                    state["attempts"].append(attempt)
                    write_json(state_path, signed(state))
                    print("Accepted %d/%d: %s | parent %s | N=%d" % (
                        len(state["accepted"]), plan["requested_size"], sid, candidate["group"], metadata["N"]), flush=True)
                    break
                except Exception as exc:
                    attempt.update(status="technical_error", error=type(exc).__name__ + ": " + str(exc))
                    state["attempts"].append(attempt)
                    state.update(status="stopped_technical_error", blocking_scene=sid)
                    write_json(state_path, signed(state))
                    raise
        if len(state["accepted"]) != plan["requested_size"]:
            state["status"] = "insufficient_native_eligible_recordings"
            write_json(state_path, signed(state))
            raise ValueError("Only %d native-eligible independent recordings, need %d; inspect extraction_audit.json; no inference allowed" % (len(state["accepted"]), plan["requested_size"]))
        state["status"] = "complete"
        write_json(state_path, signed(state))
    print("Native eligibility extraction complete. No model inference performed.", flush=True)
    return state


def freeze_panel(args):
    plan, pools, output = verified(args.plan), Path(args.pools).resolve(), Path(args.output)
    state = verified(pools / "extraction_audit.json")
    if state["plan_signature"] != plan["signature"] or state["status"] != "complete":
        raise ValueError("Native extraction is not complete for this immutable plan")
    entries = state["accepted"]
    if len(entries) != plan["requested_size"] or len({e["group"] for e in entries}) != len(entries):
        raise ValueError("Expected exactly one selected scene per requested new parent recording")
    if any(e["group"] in plan["excluded_recordings"] for e in entries):
        raise ValueError("Panel overlaps a mini/previously observed recording")
    from ._engine.common import load_pool, validate_panel
    for row in entries:
        path = pools / (row["scene_id"] + ".npz")
        _, metadata = load_pool(path)
        if (sha256(path), sha256(path.with_suffix(".json"))) != (row["pool_sha256"], row["metadata_sha256"]):
            raise ValueError("Extracted pool changed before panel freeze")
        if metadata["N"] <= 18 or metadata["timestamp_us"] != row["timestamp_us"]:
            raise ValueError("Native eligibility/anchor mismatch")
    model_seed = int(getattr(args, "model_seed", 20260930))
    if model_seed != plan["model_seed"]:
        raise ValueError("Model seed differs from the fixed historical pilot runtime")
    panel = signed(dict(schema=1, protocol="oracle_transfer_r1_v1", size=len(entries),
                        confirmation_protocol="independent_recording_transfer_confirmation_v1",
                        model_inference_performed=False,
                        seed=model_seed, selection_seed=plan["selection_seed"], decision_epsilon_m=1e-5,
                        selection_rule=plan["selection_rule"], grouping="full timestamp-and-vehicle recording",
                        available_recording_groups=len(plan["groups"]), selected_recording_groups=len(entries),
                        total_r1_swaps=sum(e["K"] * (e["N"] - e["K"]) for e in entries),
                        pools_root=str(pools), candidate_plan_signature=plan["signature"],
                        extraction_audit_sha256=sha256(pools / "extraction_audit.json"),
                        selected_database_sha256={e["database"]: state["database_checks"][e["database"]]["sha256"] for e in entries},
                        excluded_recordings=plan["excluded_recordings"], entries=entries,
                        no_model_outcomes_used_for_selection=True))
    output.mkdir(parents=True, exist_ok=True)
    path = output / "panel.json"
    if path.exists():
        old = verified(path)
        if old["signature"] != panel["signature"]:
            raise FileExistsError("Preserving a different frozen panel")
        return validate_panel(path, pools)
    write_json(path, panel)
    write_json(output / "scene_ids.json", [e["scene_id"] for e in entries])
    validate_panel(path, pools)
    print("Frozen panel:", path, flush=True)
    print("New scenes / independent parents:", len(entries), "/", len(entries), flush=True)
    print("Full r=1 swaps per frozen model:", panel["total_r1_swaps"], flush=True)
    return panel
