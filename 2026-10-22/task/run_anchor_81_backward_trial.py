#!/usr/bin/env python3
import argparse, hashlib, json, os, pathlib, pickle, shutil, sys, time, traceback

LIMIT = 5_000_000_000
FLOOR = 4_000_000_000_000

def canon(x): return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def digest(x): return hashlib.sha256(canon(x)).hexdigest()

def stable_manifest(m):
    return {k: v for k, v in m.items() if k not in ("selection_sha256", "generated_server_utc", "elapsed_s")}

def selected(m):
    rows = []
    for rec in m["recordings"]:
        for field in ("overlap_selection", "stress_selection"):
            if rec[field] is not None:
                rows.append({"recording_id": rec["recording_id"], "split": rec["split"], **rec[field]})
    return rows

def fsync_dir(p):
    fd = os.open(str(p), os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try: os.fsync(fd)
    finally: os.close(fd)

def atomic_bytes(path, data):
    tmp = path.with_name("." + path.name + ".next.tmp")
    if tmp.exists(): raise RuntimeError(f"residual temp exists: {tmp}")
    with open(tmp, "xb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path); fsync_dir(path.parent)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", type=pathlib.Path, required=True)
    ap.add_argument("--dbroot", type=pathlib.Path, required=True)
    ap.add_argument("--map-root", type=pathlib.Path, required=True)
    ap.add_argument("--output", type=pathlib.Path, required=True)
    ap.add_argument("--mode", choices=("smoke", "full"), required=True)
    args = ap.parse_args()
    m = json.loads(args.manifest.read_text("utf-8"))
    if digest(stable_manifest(m)) != m["selection_sha256"]: raise RuntimeError("manifest selection hash mismatch")
    todo = selected(m)
    if args.mode == "smoke": todo = todo[:2]
    if not todo: raise RuntimeError("empty selection")
    args.output.mkdir(parents=False, exist_ok=True)
    if args.output.resolve().parent != args.output.parent.resolve(): raise RuntimeError("output path resolution mismatch")
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
    from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
    from anchor_backward_velocity_adapter import convert_nuplan_scenario
    from metadrive.scenario import ScenarioDescription as SD
    run = {"schema":"anchor-81-trial-result-v0.1", "mode":args.mode, "selection_sha256":m["selection_sha256"], "started_server_utc":time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()), "results":[]}
    used = sum(p.stat().st_size for p in args.output.glob("*.pkl"))
    for ordinal, row in enumerate(todo):
        ident = f"{row['recording_id']}__{row['slot']}__{row['actual_anchor_timestamp_us']}"
        dest = args.output / (ident + ".pkl")
        if dest.exists(): raise RuntimeError(f"refuse overwrite: {dest}")
        result = {"ordinal":ordinal, "identity":ident, "recording_id":row["recording_id"], "slot":row["slot"], "labels":row["labels"], "status":"STARTED", "started_server_utc":time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
        run["results"].append(result)
        try:
            db = (args.dbroot / row["member_path"]).resolve()
            if args.dbroot.resolve() not in db.parents: raise RuntimeError("DB path escape")
            # NuPlan's SQL window is timestamp based. Use the registered actual endpoint plus a 1 us
            # inclusion guard; do not assume the 161 native rows span exactly 8.000000 seconds.
            duration = (int(row["end_timestamp_us"]) - int(row["start_timestamp_us"]) + 1) / 1e6
            info = ScenarioExtractionInfo(scenario_name="anchor_81_trial", scenario_duration=duration, extraction_offset=0.0, subsample_ratio=0.5)
            # The installed builder uses the extracted maps package version here; the DB log's
            # map_version column is a source-map identifier, not the package manifest filename.
            s = NuPlanScenario(str(args.dbroot), str(db), row["start_token"], int(row["start_timestamp_us"]), "anchor_81_trial", str(args.map_root), "nuplan-maps-v1.0", row["map_version"], info, get_pacifica_parameters())
            n = s.get_number_of_iterations(); times = [int(s.get_time_point(i).time_us) for i in range(n)]; tokens = list(s._lidarpc_tokens)
            checks = {"iteration_count":n, "times_sha256":digest(times), "tokens_sha256":digest(tokens), "frame20_timestamp_us":times[20] if n>20 else None, "frame20_token":tokens[20] if n>20 else None, "gap_min_us":min((b-a for a,b in zip(times,times[1:])),default=None), "gap_max_us":max((b-a for a,b in zip(times,times[1:])),default=None)}
            if n != 81: raise RuntimeError(f"expected 81 iterations, got {n}")
            if checks["times_sha256"] != row["expected_timestamps_sha256"]: raise RuntimeError("timestamp sequence mismatch")
            if checks["tokens_sha256"] != row["expected_tokens_sha256"]: raise RuntimeError("token sequence mismatch")
            if times[20] != row["actual_anchor_timestamp_us"] or tokens[20].lower() != row["actual_anchor_token"].lower(): raise RuntimeError("frame20 is not registered anchor")
            if any(2 * abs((b-a) - 100000) > 100000 for a,b in zip(times,times[1:])): raise RuntimeError("output gap exceeds registered native tolerance")
            scenario = convert_nuplan_scenario(s, "v1.1")
            SD.update_summaries(scenario)
            if int(scenario["length"]) != 81: raise RuntimeError("converter output length mismatch")
            payload = pickle.dumps(scenario, protocol=pickle.HIGHEST_PROTOCOL)
            free = shutil.disk_usage(args.output).free
            if used + len(payload) > LIMIT: raise RuntimeError("5GB logical trial cap")
            if free - len(payload) < FLOOR: raise RuntimeError("4TB free-space floor")
            atomic_bytes(dest, payload); used += len(payload)
            result.update(status="PUBLISHED", output=str(dest), logical_bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest(), checks=checks, track_count=len(scenario.get("tracks",{})), map_feature_count=len(scenario.get("map_features",{})))
        except Exception as e:
            result.update(status="FAILED", error=repr(e), traceback=traceback.format_exc())
        result["ended_server_utc"] = time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
        atomic_bytes(args.output / "trial_result.json", json.dumps(run,indent=2,sort_keys=True).encode()+b"\n")
    run["ended_server_utc"] = time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
    run["published"] = sum(x["status"]=="PUBLISHED" for x in run["results"]); run["failed"] = sum(x["status"]=="FAILED" for x in run["results"]); run["logical_bytes"] = sum(x.get("logical_bytes",0) for x in run["results"])
    atomic_bytes(args.output / "trial_result.json", json.dumps(run,indent=2,sort_keys=True).encode()+b"\n")
    print(json.dumps({k:run[k] for k in ("mode","published","failed","logical_bytes","selection_sha256")}))
    return 0 if run["failed"] == 0 else 2

if __name__ == "__main__": sys.exit(main())
