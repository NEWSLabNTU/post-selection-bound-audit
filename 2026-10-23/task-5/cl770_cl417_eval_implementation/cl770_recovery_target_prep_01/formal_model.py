"""Production AutoBot loading and original label-free P4 consumers."""
from datetime import datetime, timezone
import csv
import importlib
from importlib.machinery import PathFinder
import json
import math
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

from amendment01.common import load, write_once
from amendment01.evidence import check_candidate
from amendment01.same_arm import load_source
from formal_contract import ROOT, check, digest, json_pin, pinned, real, sha

UPSTREAM = ROOT / "upstream"
SMOKE_INPUTS = ("s0_obj_trajs", "s0_obj_trajs_mask", "w_map_polylines",
                "w_map_polylines_mask", "w_track_index_to_predict")


def claim_resources(site, op, control, out):
    limits = json_pin(op["resource_receipt"], under=control, readonly=True)
    gpu = site["gpu"]
    check(limits["status"] == "approved_compute_slot" and limits["operation_id"] == op["operation_id"]
          and limits["gpu_uuid"] == gpu["uuid"] and limits["pci_bus_id"] == gpu["pci_bus_id"]
          and datetime.now(timezone.utc) < datetime.fromisoformat(limits["expires_at_utc"]),
          "current compute capacity/handoff was not established")
    exe = pinned(site["nvidia_smi"], readonly=True)
    fields = "index,uuid,pci.bus_id,memory.free,utilization.gpu"
    sample = subprocess.run([str(exe), "--id=" + gpu["uuid"], "--query-gpu=" + fields,
                             "--format=csv,noheader,nounits"], timeout=15, capture_output=True, text=True)
    write_once(out / "gpu.json", {"raw": sample.stdout, "stderr": sample.stderr, "rc": sample.returncode,
                                 "receipt_sha256": op["resource_receipt"]["sha256"]})
    check(sample.returncode == 0, "GPU inventory did not return")
    row, = list(csv.reader(sample.stdout.splitlines(), skipinitialspace=True))
    check(row[:3] == [str(gpu["index"]), gpu["uuid"], gpu["pci_bus_id"]]
          and int(row[3]) >= limits["minimum_free_mib"] and int(row[4]) <= limits["max_compute_util_percent"],
          "current GPU identity or agreed resource bounds differ")
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == gpu["uuid"]
          and os.environ.get("CUBLAS_WORKSPACE_CONFIG") == ":4096:8", "actual CUDA scope/determinism differs")


def input_anchors(spec, control):
    candidate = check_candidate(spec["candidate"])
    record = json_pin(spec["training_identity"], under=control, readonly=True)
    check(record["schema"] == "cl417-native-training-proof-v1" and record["status"] == "pass"
          and all(record[key] == candidate[key] for key in ("arm", "seed", "epoch", "native_run_id",
                                                            "checkpoint_sha256", "recipe_sha256", "cut_sha256"))
          and record["global_step"] == spec["global_step"] and spec["checkpoint"]["sha256"] == candidate["checkpoint_sha256"]
          and all(sha(record[key]) for key in ("lineage_sha256", "checkpoint_record_sha256", "terminal_sha256",
                                              "platform_comparison_sha256", "exposure_audit_sha256")),
          "candidate vs original training/audit binding differs")
    check(record["paired_actual_initialization"] == "accepted"
          and record["training_identity_coverage"] == "full_registered_scope", "training proof still incomplete")
    if candidate["seed"] == 20261007:
        check(record["analysis_role"] == {"M_X": "M_X v3", "M_Y": "M_Y"}[candidate["arm"]], "first pair replacement")
    return candidate, record


class PinnedUniTraj:
    def __init__(self, root, bindings):
        self.root, self.bindings = root, bindings

    def find_spec(self, name, path, target=None):
        if name != "unitraj" and not name.startswith("unitraj."):
            return None
        spec = PathFinder.find_spec(name, path, target)
        check(spec is not None, "bound UniTraj module missing")
        if spec.origin is not None:
            path = real(spec.origin, readonly=True)
            rel = path.relative_to(self.root).as_posix()
            check(rel in self.bindings and digest(path) == self.bindings[rel], "unbound UniTraj import")
        else:
            check(all(real(p, directory=True, readonly=True).is_relative_to(self.root)
                      for p in spec.submodule_search_locations), "unbound UniTraj namespace")
        return spec


def model(spec, site, control):
    candidate, record = input_anchors(spec, control)
    root = real(spec["unitraj_root"], directory=True, readonly=True)
    source_map = spec["unitraj_sources"]
    check(root in tuple(map(Path, site["input_roots"])), "model source root not admitted")
    for name, pin in source_map.items():
        actual = pinned({"path": str(root / name), "sha256": pin}, under=root, readonly=True)
        check(actual.relative_to(root).as_posix() == name and actual.suffix in {".py", ".yaml"}, "unexpected model dependency")
    location = Path(spec["checkpoint"]["path"])
    matches = [Path(base) for base in site["input_roots"] if location.is_relative_to(Path(base))]
    check(len(matches) == 1, "checkpoint not under a site input root")
    checkpoint = pinned(spec["checkpoint"], under=matches[0], readonly=True)
    from cl131 import model_adapter
    expected = UPSTREAM / "cl131_post_seed2_tools/tools/cl131/model_adapter.py"
    check(Path(model_adapter.__file__).resolve() == expected, "original model adapter import differs")
    check(not any(name == "unitraj" or name.startswith("unitraj.") for name in sys.modules), "ambiguous preloaded model code")
    # Retain the restriction for lazy imports during first and later forwards.
    sys.meta_path.insert(0, PinnedUniTraj(root, source_map))
    adapter = model_adapter.load_checkpoint_model(str(root), source_map, str(checkpoint),
                                                  candidate["checkpoint_sha256"], "cuda:0", "highest", deterministic=True)
    identity = adapter.identity
    check((identity["run_id"], identity["epoch_completed"], identity["global_step"])
          == (candidate["native_run_id"], 100, record["global_step"])
          and identity["config_fingerprint"] == spec["config_fingerprint"]
          and identity["checkpoint_sha256"] == candidate["checkpoint_sha256"], "loaded checkpoint/config differs")
    torch = adapter.torch
    check(torch.get_float32_matmul_precision() == "highest" and torch.are_deterministic_algorithms_enabled()
          and torch.backends.cudnn.deterministic and not torch.backends.cudnn.benchmark
          and torch.cuda.device_count() == 1 and str(adapter.device) == "cuda:0", "runtime precision or CUDA scope differs")
    sources = {}
    for name, mod in sys.modules.copy().items():
        if name == "unitraj" or name.startswith("unitraj."):
            if getattr(mod, "__file__", None):
                file = Path(mod.__file__).resolve()
                key = file.relative_to(root).as_posix()
                loaded = digest(file)
                check(source_map.get(key) == loaded, "an unbound UniTraj module was loaded")
                sources[key] = loaded
    mandatory = "unitraj/models/autobot/autobot.py"
    check(sources.get(mandatory) == model_adapter.AUTOBOT_SHA256, "actual AutoBot import differs")
    identity = dict(identity, source_files=sources, checkpoint_record_sha256=record["checkpoint_record_sha256"],
                    active_adapter_sha256=digest(expected), torch_origin=str(Path(torch.__file__).resolve()),
                    cuda_device_name=torch.cuda.get_device_name(0), context_workspace=os.environ["CUBLAS_WORKSPACE_CONFIG"])
    return adapter, identity


def smoke(spec, site, control):
    from cl131.invariants import t5_determinism
    adapter, identity = model(spec, site, control)
    proof = json_pin(spec["smoke_fixture_proof"], under=control, readonly=True)
    check(proof["origin"] == "generated_history_only" and proof["npz_sha256"] == spec["smoke_fixture"]["sha256"],
          "smoke fixture is not admitted generated history")
    path = pinned(spec["smoke_fixture"], under=control, readonly=True)
    with np.load(path, allow_pickle=False) as pack:
        check(set(pack.files) == set(SMOKE_INPUTS), "unexpected smoke tensor")
        result = t5_determinism(adapter, {key: pack[key] for key in SMOKE_INPUTS})
    check(result["within_T5_tol"] and adapter.calls > 0, "CUDA smoke repeat failed")
    return {"model": identity, "T5": result, "forward_calls": adapter.calls, "fixture": spec["smoke_fixture"]["sha256"]}


class History403:
    def __init__(self, members, view, fields):
        self.members, self.view, self.fields = members, view, set(fields)

    def read(self, group, fields):
        check(set(fields) == self.fields and group in self.members, "403 fields or group outside projection")
        with np.load(self.view.file(self.members[group]), allow_pickle=False) as pack:
            check(set(pack.files) == self.fields, "unexpected field in history projection")
            data = {name: np.array(pack[name]) for name in fields}
        for name in ("center_objects_id", "scenario_id"):
            value = data[name].item()
            data[name] = value.decode() if isinstance(value, bytes) else str(value)
        return data


def label_free(spec, site, control, view, out):
    from cl131 import cache_build as cb, common, invariants, ledger
    cl135 = load_source("production_cl135", UPSTREAM / "cl135_seed2_formal_labelfree/cl135_steps.py")
    cl143 = load_source("production_cl143", UPSTREAM / "cl143_t3_supplement/cl143_t3.py")
    adapter, identity = model(spec, site, control)
    head, rows = view.verify_cache()
    cache = str(head.parent)
    windows = sorted(r["window_id"] for r in rows)
    check(len(windows) == spec["candidate"]["expected_windows"] and all(r["status"] == "cached" for r in rows)
          and load(head)["split"] == "dev" and load(head)["tools_sha256"] == common.tools_sha256(),
          "cache identity/coverage differs")

    source = json_pin(spec["label_free_origin"], under=control, readonly=True)
    check(source["scope"] == "history_and_input_fields_only" and source["inventory_sha256"] == spec["label_free_index"]["sha256"]
          and sha(source["native_t1_attestation_sha256"]) and sha(source["CL133_writer_source_sha256"]),
          "history projection and native T1 provenance missing")
    static = cl135.check(cache, windows)
    check(static["T1_t1_fields_all_true"], "CL135 T1 cache receipt differs")
    index = load(view.file("t1_inputs.json"))
    check(set(index) == set(windows), "native T1 source coverage differs")
    for row in rows:
        _, rebuilt = cb.load_window(cache, row)
        with np.load(view.file(index[row["window_id"]]), allow_pickle=False) as pack:
            check(set(pack.files) == set(common.T1_FIELDS), "T1 non-history field")
            cached = {n: rebuilt[("s0_" if n in common.AGENT_FIELDS else "w_") + n] for n in pack.files}
            check(all(cb.t1_compare({n: pack[n] for n in pack.files}, cached).values()), "native T1 input comparison differs")
    list403 = view.file("map_tie_order_403.csv")
    with list403.open(encoding="utf-8", newline="") as stream:
        rows403 = list(csv.DictReader(stream))
    pair403 = load(view.file("map_tie_input_projections.json"))
    check(len(rows403) == 403, "CL135 registered 403 identities missing")
    cmp403 = cl135.cmp403(adapter, rows403, *(History403(pair403[side], view, cl135.INPUT_FIELDS) for side in ("new", "old")))
    write_once(out / "CL135.json", {"check": static, "map_tie_403": cmp403})
    check(all(row["within_perm_tol"] for row in cmp403), "CL135 map-tie comparison exceeds existing tolerance")

    lst = view.file("cl143_throughput_windows.csv")
    aa, ab, ba, bb = cl143.build_groups(cache, str(lst))
    for group, inputs, batches in (("A", aa, ab), ("B", ba, bb)):
        repeat, rows, skipped = cl143.run_group(adapter, inputs, batches)
        # JSON cannot encode a nonfinite amplitude. Preserve native nonfinite flags,
        # plus the original result in the private repr alongside the JSON.
        with (out / ("CL143_" + group + ".raw.txt")).open("x", encoding="utf-8") as stream:
            stream.write(repr((repeat, rows, skipped)) + "\n")
        check(repeat, "无法归因：CL143 R0 / R0' 重复对照不一致")
        clean = [{k: (None if isinstance(v, float) and not math.isfinite(v) else v) for k, v in row.items()} for row in rows]
        summary = cl143.summarize(rows, group)
        for detail in summary.values():
            for key, value in detail.items():
                if isinstance(value, float) and not math.isfinite(value):
                    detail[key] = None
        write_once(out / ("CL143_" + group + ".json"),
                   {"control_R0_vs_R0prime_bitwise": repeat, "summary": summary, "rows": clean, "skipped": skipped})

    invariant_windows = view.file("invariant_windows.txt").read_text(encoding="utf-8").splitlines()
    check(len(invariant_windows) > 1 and len(set(invariant_windows)) == len(invariant_windows)
          and set(invariant_windows) <= set(windows), "registered invariant window list differs")
    result = invariants.run_all(adapter, cache, invariant_windows)
    per = [row for item in result["permutation"].values() if item.get("applicable") for row in item["results"]]
    flip = [row for item in result["batch_flip"].values() for row in item.values() if isinstance(row, dict)]
    write_once(out / "CL131_invariants.json", result)
    check(result["windows"] == invariant_windows and result["summary"]["T5_pass"] and per and flip
          and all(row["top1_same"] and row["max_xy_m"] <= 1e-3 for row in per + flip), "registered P4 tolerance failed")

    candidate = spec["candidate"]
    dest = out / "ledger"
    dest.mkdir()
    counts = ledger.run_ledger(cache, str(dest), adapter, 128)
    path = dest / "HEADER.json"
    raw = load(path)
    check(counts["written"] == candidate["expected_windows"] and counts["not_cached"] == 0,
          "formal ledger coverage differs")
    write_once(out / "native_ledger_header.json", raw)
    # These two identity keys are adapter metadata for FIX02's consumer.
    common.atomic_write_json(str(path), dict(raw, arm=candidate["arm"], seed=candidate["seed"]))
    proof = {"candidate": candidate, "epoch": 100, "model": identity, "ledger_counts": counts,
             "checks": {name: "pass" for name in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")},
             "T3_disposition": "repeat_controls_passed_B10_amplitudes_disclosed"}
    write_once(out / "identity.json", proof)
    return proof
