"""Audit existing assets/caches and raw log inventory, without predictor forward."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import faulthandler
from pathlib import Path
import os
import subprocess
import sys
import time

from . import __version__
from .caches import inspect_cache, inspect_vae_array
from .common import canonical_hash, file_record, read_json, sha, write_csv, write_json
from .databases import classify, discover, inspect, merge_token_map


def existing_caches(config):
    print("Locating existing caches in configured project folders...", flush=True)
    paths = {Path(x).expanduser().resolve() for x in config["cache_paths"]}
    # Restrict discovery to conventional cache folders. Never call the native
    # loader, which can replace or regenerate caches when reuse fails.
    for root in config["project_roots"]:
        for sub in ("config", "temp_config", "processed_data"):
            folder = Path(root) / sub
            if folder.is_dir():
                print("Cache folder:", folder, flush=True)
                paths.update(x.resolve() for x in folder.rglob("ex_list_nuplan_*.pkl"))
    return sorted(paths)


def read_manifest(path):
    result = file_record(path)
    if not result["exists"]:
        result["status"] = "missing"
        return result
    try:
        m = read_json(path)
        unsigned = {k: v for k, v in m.items() if k not in {"signature", "adapter"}}
        if canonical_hash(unsigned) != m.get("signature"):
            raise ValueError("Pilot manifest signature does not match its recorded provenance")
        result.update(status="verified", model=m.get("model"),
                      checkpoint_sha256=m.get("checkpoint_sha256"),
                      vae_sha256=m.get("vae_sha256"), z_stats_sha256=m.get("z_stats_sha256"),
                      code_sha256=m.get("code_sha256", {}), adapter=m.get("adapter", {}))
    except Exception as exc:
        result.update(status="invalid", error=type(exc).__name__ + ": " + str(exc))
    return result


def inspect_assets(config, config_path, out, inspect_headers=True):
    records, manifests = [], []
    for path in config["pilot_manifests"]:
        manifests.append(read_manifest(path))
    for spec in config["models"]:
        print("Asset audit starting:", spec["id"], "| hashing checkpoint and source records", flush=True)
        result = {"id": spec["id"], "kind": spec["kind"],
                  "user_reported_training_scope": spec.get("user_reported_training_scope", "unknown"),
                  "historical_sample_manifest": "not_recovered",
                  "checkpoint": file_record(spec["checkpoint"])}
        for field in ("vae_weights", "z_stats_source_file"):
            if spec.get(field):
                result[field] = file_record(spec[field])
        result["z_stats_override"] = file_record(spec["z_stats"]) if spec.get("z_stats") else None
        expected = spec.get("previously_observed_checkpoint_sha256")
        result["matches_prior_checkpoint_fingerprint"] = (
            result["checkpoint"].get("sha256") == expected if expected else None)
        relevant = [m for m in manifests if m["status"] == "verified" and
                    isinstance(m.get("model"), dict) and m["model"].get("id") == spec["id"]]
        comparisons = []
        for manifest in relevant:
            comparison = {"manifest": manifest["path"],
                          "checkpoint_equal": manifest["checkpoint_sha256"] == result["checkpoint"].get("sha256"),
                          "explicit_z_stats_equal": manifest["z_stats_sha256"] == (
                              result["z_stats_override"].get("sha256") if result["z_stats_override"] else None),
                          "source_file_comparisons": []}
            if spec.get("vae_weights"):
                comparison["vae_equal"] = manifest["vae_sha256"] == result["vae_weights"].get("sha256")
            # Historical worker source paths are relative to the native project.
            for name, digest in manifest["code_sha256"].items():
                path = Path(name) if Path(name).is_absolute() else Path(spec["project_root"]) / name.replace("\\", "/")
                f = file_record(path)
                comparison["source_file_comparisons"].append({"path": str(path), "expected_sha256": digest,
                                                               "actual_sha256": f.get("sha256"),
                                                               "matches": f.get("sha256") == digest})
            comparisons.append(comparison)
        result["pilot_identity_comparisons"] = comparisons
        root = Path(spec["project_root"])
        source_files = [root / name for name in ("train_wf.py", "train_VAE.py", "eval.py",
                                                "Wayformer/wf_dataset.py", "Wayformer/utils.py",
                                                "Wayformer/wayformer.py", "Wayformer/wayformer_config.py")]
        run_folder = Path(spec["checkpoint"]).parent.parent
        source_files += [run_folder / "hparams.yaml"]
        source_files += sorted(run_folder.glob("events.out.tfevents.*"))
        source_files += sorted(run_folder.glob("*.log"))
        source_files += sorted((root / "pth").glob("*loss*.csv"))
        result["current_source_and_training_record_inventory"] = [
            file_record(p) for p in source_files if p.is_file()]
        evidence_files = []
        folders = {root, run_folder, Path(spec["checkpoint"]).parent, root / "pth", root / "traj_data"}
        for folder in folders:
            for name in ("training_manifest.json", "train_manifest.json", "data_manifest.json",
                         "split_manifest.json", "provenance.json", "training_source.json"):
                path = folder / name
                if path.is_file():
                    item = file_record(path)
                    item["status"] = "found_requires_historical_binding_review"
                    if item["bytes"] <= 1024 * 1024:
                        try:
                            item["contents"] = read_json(path)
                        except Exception as exc:
                            item["error"] = type(exc).__name__ + ": " + str(exc)
                    evidence_files.append(item)
        result["possible_training_manifest_files"] = sorted(evidence_files, key=lambda x: x["path"])
        hparams = run_folder / "hparams.yaml"
        if hparams.is_file():
            result["adjacent_hparams_text"] = hparams.read_text(encoding="utf-8", errors="replace")
        result["header"] = {"status": "not_requested"}
        if inspect_headers and result["checkpoint"]["exists"]:
            print("CPU checkpoint header:", spec["id"], flush=True)
            destination = out / (spec["id"] + "_header.json")
            env = dict(os.environ, CUDA_VISIBLE_DEVICES="", PYTHONDONTWRITEBYTECODE="1")
            try:
                proc = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("assets_worker.py")),
                                       "--spec", str(config_path.resolve()), "--model", spec["id"],
                                       "--output", str(destination.resolve())],
                                      env=env, capture_output=True, text=True, timeout=120)
                result["header"] = read_json(destination) if destination.is_file() else {
                    "status": "worker_failed", "error": proc.stderr[-2500:]}
                result["header_worker_exit_code"] = proc.returncode
            except subprocess.TimeoutExpired:
                result["header"] = {"status": "worker_timeout", "timeout_seconds": 120}
            if sha(spec["checkpoint"]) != result["checkpoint"]["sha256"]:
                raise ValueError("Checkpoint changed during audit: " + spec["checkpoint"])
        elif not result["checkpoint"]["exists"]:
            result["header"] = {"status": "checkpoint_missing"}
        for field in ("vae_weights", "z_stats_source_file"):
            if field in result and result[field]["exists"] and sha(result[field]["path"]) != result[field]["sha256"]:
                raise ValueError("Input asset changed during audit: " + result[field]["path"])
        if result["z_stats_override"] and result["z_stats_override"]["exists"] and sha(
                result["z_stats_override"]["path"]) != result["z_stats_override"]["sha256"]:
            raise ValueError("Explicit z_stats asset changed during audit")
        records.append(result)
        print("Asset audit:", spec["id"], "| header:", result["header"]["status"], flush=True)
    return records, manifests


def known_evidence(prior):
    old = set(prior["old_diagnostic_recordings"])
    mini = set(prior["inspected_mini_recordings"])
    mapping = dict(prior["observed_token_recordings"])
    groups = set(prior["observed_cache_recordings"])
    return old, mini, mapping, groups


def run(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config", default=str(Path(__file__).with_name("audit_config.json")))
    p.add_argument("--data-root", action="append", help="Additional database directory; repeatable, adds to configured roots")
    p.add_argument("--output", default="diagnostic_confirmation_audit_v1")
    p.add_argument("--max-depth", type=int, default=7)
    p.add_argument("--metadata-only", action="store_true", help="Skip isolated CPU checkpoint header/tensor inspection")
    p.add_argument("--trace-after", type=int, default=60,
                   help="Print a non-terminating stack trace after this many seconds; 0 disables it")
    args = p.parse_args(argv)
    start = time.monotonic()
    print("Read-only audit v%s starting; no model/Dataset construction, no GPU forward." % __version__, flush=True)
    if args.trace_after < 0:
        raise ValueError("trace-after must be nonnegative")
    if args.trace_after:
        faulthandler.enable()
        faulthandler.dump_traceback_later(args.trace_after, repeat=True)
    config_path = Path(args.config).resolve()
    config = read_json(config_path)
    prior_path = Path(__file__).with_name("prior_evidence.json")
    prior = read_json(prior_path)
    if {m["id"] for m in config["models"]} != {"skillformer_v3", "skillformer_v2", "direct_wayformer"}:
        raise ValueError("The confirmation requires exactly the three existing model identities")
    if len(config["models"]) != 3:
        raise ValueError("Duplicate model identities")
    if not 0 <= args.max_depth <= 20:
        raise ValueError("max-depth must be between 0 and 20")
    out = Path(args.output).resolve()
    input_roots = [Path(x).expanduser().resolve() for x in config["project_roots"]]
    data_roots = [Path(x).expanduser().resolve() for x in config["data_roots"] + (args.data_root or [])]
    if out.exists():
        raise ValueError("Output already exists; choose a new directory: " + str(out))
    # Allow a new child folder in the project; reject replacing a project/data root.
    if out in input_roots or any(out == x or out in x.parents for x in data_roots):
        raise ValueError("Output must not contain/replace a raw database root")
    out.mkdir(parents=True)
    old, mini, known_tokens, observed_groups = known_evidence(prior)
    print("Known exclusion evidence loaded; locating/reading caches.", flush=True)
    prior_records = prior.get("previously_audited_caches", [])
    caches = [inspect_cache(path, prior_records, progress=lambda message: print(message, flush=True))
              for path in existing_caches(config)]
    wanted = {r["scenario_token"] for c in caches for r in c["rows"]}
    print("Cache inventory complete; discovering raw databases.", flush=True)
    db_paths, root_reports = discover(data_roots, args.max_depth)
    inventory, live_mapping = [], {}
    for index, path in enumerate(db_paths, 1):
        print("DB scan starting:", index, "/", len(db_paths), "|", path.name, flush=True)
        item, found = inspect(path, wanted, config["original_scenario_types"])
        merge_token_map(live_mapping, found)
        inventory.append(item)
        if index == 1 or index % 25 == 0 or index == len(db_paths):
            print("DB inventory:", index, "/", len(db_paths), "|", path.name, flush=True)
    for item in inventory:
        if item["status"] == "read":
            path = Path(item["path"])
            if any(Path(r).resolve() == path or Path(r).resolve() in path.parents
                   for r in config.get("known_mini_roots", [])):
                mini.add(item["recording"])
    # Live DB grouping must agree with earlier observed mappings; a cache row
    # with a shifted anchor still maps by scenario seed to its parent recording.
    for key, row in live_mapping.items():
        if key in known_tokens and known_tokens[key] != row["recording"]:
            raise ValueError("Live/prior recording identity differs for token " + key)
        known_tokens[key] = row["recording"]
    for c in caches:
        unresolved, groups = [], set()
        for row in c["rows"]:
            group = known_tokens.get(row["scenario_token"])
            row["recording"] = group
            if group is None:
                unresolved.append(row["scenario_token"])
            else:
                groups.add(group)
        c.update(recordings=sorted(groups), unresolved_tokens=sorted(set(unresolved)))
        observed_groups.update(groups)
    assets, manifests = inspect_assets(config, config_path, out, not args.metadata_only)
    arrays = []
    for path in config["vae_trajectory_arrays"]:
        print("VAE trajectory array:", path, flush=True)
        item = inspect_vae_array(path, caches)
        item["user_reported_training_scope"] = config.get("user_reported_vae_training_scope", "unknown")
        arrays.append(item)
    classification = classify(inventory, old, observed_groups, mini)
    candidates = [r for r in classification if r["candidate"]]
    failures = []
    failures.extend("Invalid pilot manifest: " + m["path"] for m in manifests if m["status"] == "invalid")
    failures.extend("DB discovery error: " + error for r in root_reports for error in r["walk_errors"])
    failures.extend("DB discovery depth limit reached: " + str(len(r["depth_pruned_directories"]))
                    for r in root_reports if r["depth_pruned_directories"])
    failures.extend("VAE trajectory array " + a["path"] + ": " + a["status"]
                    for a in arrays if a["status"] != "read")
    failures.extend("Cache " + c["path"] + ": " + c["status"] for c in caches if c["status"] != "read")
    failures.extend("DB " + d["path"] + ": " + d.get("error", d["status"])
                    for d in inventory if d["status"] != "read")
    failures.extend("Checkpoint " + a["id"] + ": " + a["header"]["status"]
                    for a in assets if a["header"]["status"] != "read")
    failures.extend("Checkpoint changed: " + a["id"] for a in assets
                    if a["matches_prior_checkpoint_fingerprint"] is False)
    for a in assets:
        failures.extend("Input asset missing: " + a[field]["path"] for field in ("vae_weights", "z_stats_source_file")
                        if field in a and not a[field]["exists"])
        if not a["pilot_identity_comparisons"]:
            failures.append("Pilot manifest not recovered for " + a["id"])
        for m in a["pilot_identity_comparisons"]:
            if not m["checkpoint_equal"] or m.get("vae_equal") is False or not m["explicit_z_stats_equal"]:
                failures.append("Pilot asset identity mismatch: " + a["id"])
            failures.extend("Pilot source mismatch: " + f["path"]
                            for f in m["source_file_comparisons"] if not f["matches"])
    unresolved = sorted({t for c in caches for t in c["unresolved_tokens"]})
    if unresolved:
        failures.append("Unresolved current cache tokens: " + str(len(unresolved)))
    readable_groups = {x["recording"] for x in inventory if x["status"] == "read"}
    summary = {"status": "inventory_only_no_new_panel_or_inference", "tool_version": __version__,
               "models": [x["id"] for x in assets], "database_files_found": len(db_paths),
               "readable_database_files": sum(x["status"] == "read" for x in inventory),
               "recordings_found": len(readable_groups), "old_diagnostic_scenes": 265,
               "old_diagnostic_recordings_excluded": len(old),
               "known_mini_recordings_conservatively_excluded": len(mini),
               "observed_cache_recordings_excluded": len(observed_groups),
               "candidate_new_recordings": len(candidates),
               "candidate_logs_beyond_inspected_mini": sorted(readable_groups - mini),
               "full_dataset_release_verified": False,
               "local_db_listing_completeness": "bounded_configured_roots_only",
               "current_cache_files": len(caches), "unresolved_current_cache_tokens": len(unresolved),
               "historical_checkpoint_and_vae_training_manifests": "unknown",
               "user_reported_training_scopes": {
                   **{a["id"]: a["user_reported_training_scope"] for a in assets},
                   "vae": config.get("user_reported_vae_training_scope", "unknown")},
               "certified_training_unseen_recordings": None,
               "inspection_issues": failures,
               "full_confirmation_ready": False,
               "next_stage": "new_log_original_builder_availability" if candidates else "locate_or_acquire_non_mini_logs",
               "eligibility_caveat": "Scenario tags and goal NULL counts are metadata proxies; original builder/history/map eligibility is not yet verified."}
    report = {"summary": summary, "created_utc": datetime.now(timezone.utc).isoformat(),
              "config": config, "config_sha256": sha(config_path), "prior_evidence_sha256": sha(prior_path),
              "data_root_coverage": root_reports, "database_inventory": inventory,
              "recording_classification": classification, "candidate_recordings": candidates,
              "model_assets": assets, "pilot_manifests": manifests,
              "current_caches": caches, "vae_trajectory_arrays": arrays,
              "known_evidence": {"old_diagnostic_recordings": sorted(old),
                                 "inspected_mini_recordings": sorted(mini),
                                 "observed_cache_recordings": sorted(observed_groups)},
              "limitations": ["Current caches/configuration are not historical training manifests.",
                              "User-reported actual training scopes are recorded separately from file-bound historical sample manifests.",
                              "No inference losses or gains were read to discover/select candidate logs.",
                              "No raw DB content hashing performed at this discovery stage; selected databases must be fingerprinted before confirmation.",
                              "Directory names or timestamp/trajectory equality do not certify full-release membership or training independence."]}
    write_json(out / "audit.json", report)
    write_json(out / "audit_summary.json", summary)
    write_json(out / "candidate_recordings.json", candidates)
    write_csv(out / "recordings.csv", classification, ["recording", "database_files", "paths", "locations",
              "original_type_tags_per_file", "independent_of_old_diagnostics", "independent_of_inspected_mini",
              "candidate", "exclusion_reasons", "historical_training_exposure", "eligible_scenes_verified"])
    write_json(out / "output_manifest.json", {"input_write_operations": 0, "model_inference": False,
              "panel_finalized": False, "files": {p.name: sha(p) for p in sorted(out.iterdir()) if p.is_file()},
              "code_sha256": {p.name: sha(p) for p in sorted(Path(__file__).parent.glob("*.py"))}})
    print("Models:", ", ".join(summary["models"]))
    print("Database files / recordings:", len(db_paths), "/", len(readable_groups))
    print("Old diagnostics / known mini exclusions:", len(old), "/", len(mini))
    print("Candidate new recordings:", len(candidates))
    print("Inspection issues:", len(failures))
    print("Historical training provenance: unknown where no bound sample manifest exists")
    print("Audit:", out / "audit.json")
    print("No model inference or panel selection performed.")
    print("Elapsed seconds: %.3f" % (time.monotonic() - start), flush=True)
    if args.trace_after:
        faulthandler.cancel_dump_traceback_later()
    return 0


def main(argv=None):
    try:
        return run(argv)
    finally:
        faulthandler.cancel_dump_traceback_later()
