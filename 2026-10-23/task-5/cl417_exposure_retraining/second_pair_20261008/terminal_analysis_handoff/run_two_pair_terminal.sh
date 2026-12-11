#!/bin/sh
set -eu
umask 077
w=/home/thsxw/cl131/cl770_first_pair_20261007
tur=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
p="$w/package"
c="$w/compute_input"
first="$w/formal_output"
second="$w/results/second_20261008_relocated_r2/output_view"
dst="$w/results/two_pair_terminal_20261007_20261008"
features="$w/history/features"
hist1=/home/thsxw/cl131/cl183_seed1/slices/s20261006_slice
hist2=/home/thsxw/cl131/cl173_converter/slices/s20261007_slice
hist3=/home/thsxw/cl131/cl173_converter/slices/s20261008_slice
mkdir -p "$dst"
mkdir "$dst/analysis_01"
run="$dst/analysis_01"
exec 9<"$first/.operation.lock"
flock -sn 9
start=$(date -Iseconds)
rc=0
bwrap --clearenv --setenv PATH /usr/bin:/bin --setenv OPENBLAS_NUM_THREADS 1 \
  --unshare-pid --unshare-net --unshare-ipc --die-with-parent \
  --ro-bind /usr /usr --proc /proc --dev /dev --tmpfs /tmp \
  --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64 \
  --ro-bind "$tur" "$tur" --ro-bind "$p" "$p" --ro-bind "$c" "$c" \
  --ro-bind "$first" "$first" --ro-bind "$second" "$second" \
  --ro-bind "$w/history/metadata.json" "$w/history/metadata.json" \
  --ro-bind "$w/history/window_list.csv.gz" "$w/history/window_list.csv.gz" \
  --ro-bind "$w/../policy_pipeline_v1_0/features" "$features" \
  --ro-bind "$hist1" "$hist1" --ro-bind "$hist2" "$hist2" --ro-bind "$hist3" "$hist3" \
  --bind "$run" "$run" --chdir /tmp "$tur/bin/python3.10" -I -B -X utf8 - "$w" "$run" "$hist1" "$hist2" "$hist3" \
  >"$run/stdout.txt" 2>"$run/stderr.txt" <<'PY' || rc=$?
import csv
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

import numpy

w, run, *historical = map(Path, sys.argv[1:])
c = w / "compute_input"
package = w / "package"
first = w / "formal_output"
second = w / "results/second_20261008_relocated_r2/output_view"
sys.path.insert(0, str(package))
from formal_contract import check, check_package, digest, json_pin, pinned
from formal_phases import producer_pins
from amendment01.native_provider import make_runtime
from amendment01.publication import publish
from amendment01.release import verify_implementation
from amendment01.reporting import LIMITATIONS, describe
from amendment01.reporting_helpers import (
    annotate_sensitivity, annotate_support, annotated_placebo, common_pair_difference,
)
from amendment01.same_arm import slice_reference
from amendment01.sources import baseline
from amendment01.statistics import support_statistics, validate_systems
from amendment01.terminal import terminal_statement
from amendment01.workflow import verified_systems

def ref(path, sha256=None):
    return {"path": str(path), "sha256": sha256 if sha256 is not None else digest(path)}

def load(reference):
    return json_pin(reference, readonly=True)

def write(name, value):
    path = run / name
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")
    return ref(path)

lock = ref(package / "PRODUCTION_SOURCE_LOCK_r3.json", "e6aabd48b54292a0b322e8085335489f13c3f255f9af971976ab27bd007df500")
implementation = verify_implementation(check_package(lock["sha256"]))
inputs = "6c6b56e8e232e7621f1cdb184f8336cb8c15b33b03823c34a32e51490dfeac40"
analysis_ref = ref(c / "decision_inputs/analysis_inputs.json", "b246c3615c714a0120063f2784811fa7ae0937bffb8c87809f998c321dff2d9b")
analysis = load(analysis_ref)
exp = load(analysis["first_pair_experiment"])
preaccess = load(analysis["first_pair_preaccess"])
check(exp["implementation_sha256"] == implementation == preaccess["implementation_sha256"]
      and analysis["first_pair_inputs_sha256"] == exp["inputs_sha256"] == preaccess["inputs_sha256"] == inputs,
      "first pair implementation or inputs differ")
delivery_ref = ref(c / "CL417_SECOND_PAIR_R2_DELIVERY.json", "949f6a32841c801e332b5af87f395b468372e3d3262f01ac76be79148bbeef7e")
delivery = load(delivery_ref)
sign_ref = ref(c / "CL417_SECOND_PAIR_FOUR_PURPOSE_SIGNOFF_20261008_r2.json", "b84eaa4266aa8f02bc71a93a02b9008567d24da8cf13f2d8bf9b726168b9d6e2")
sign = load(sign_ref)
binding = load(sign["second_pair_binding"])
check(sign["inputs_sha256"] == inputs and sign["production"]["implementation_sha256"] == implementation
      and binding["plan_sha256"] == exp["pair_plan"]["sha256"]
      and binding["status"] == "approved_actual_second_candidates",
      "r2 lineage differs")
pinned(exp["pair_plan"], readonly=True)
pinned(delivery["P6"]["proof"], readonly=True)
check(delivery["P6"]["proof"]["sha256"] == "269eb2bc815e78ff308c63d4c3bd6d58cef228ae368e188c979f37d77ffac309",
      "r2 prior P6 differs")
for op in delivery["operations"].values():
    close = load(op["closed"])
    check(close["writers_closed"] and close["status"] == 0 and load(op["result"]) == {"status": "pass"},
          "r2 operation not closed")

first_index = ref(first / "first_pair_index.json", "ff2b71235ae57c2cdd700698d48bf5c577a9ef76f1f578c600fb9a8cbd6558e3")
fp = load(first_index)
check(fp == producer_pins(first, "first"), "first pair index differs")
rp = producer_pins(second, "second")
for op in delivery["operations"].values():
    for stage, value in op["stages"].items():
        pin = rp[op["arm"]][stage]
        check(value["receipt"] == ref(second / pin["path"], pin["sha256"]), "r2 stage receipt differs")
c1 = {arm: row["candidate"] for arm, row in exp["first"].items()}
c2 = {arm: row["candidate"] for arm, row in binding["arms"].items()}
state1, left = verified_systems(first, c1, fp, implementation, inputs, 20261007)
state2, right = verified_systems(second, c2, rp, implementation, inputs, 20261008)
check(state1.state == state2.state == "ready", f"sealed pair states: {state1.state}, {state2.state}")
decision_pin = {"path": "trigger_control/decision.json", "sha256": "545e1b2c4082369d7da2bf5e919a1625d099a35ccfa201ae6c66ae6f16f5d1b3"}
seal_pin = {"path": "trigger_control/seal.json", "sha256": "5ef06ab760ffa9b29182fadb095cf303fe3b58a427511a64614dfc9ac0dbc2fc"}
decision = load(ref(first / decision_pin["path"], decision_pin["sha256"]))
bit = publish(first, decision_pin, seal_pin, decision["binding_sha256"])
check(bit["append"] and decision["first_pair_index"] == {"path": first_index["path"].split("/")[-1], "sha256": first_index["sha256"]},
      "frozen append or first pair index differs")
authority, roster, identity = (load(analysis["projections"][name]) for name in ("authority", "roster", "identity_fields"))
d5, reports = baseline(str(package / "upstream"))
summaries = support_statistics(left + right, authority, roster, identity, d5)
original_intervals = load(ref(first / decision["intervals_pin"]["path"], decision["intervals_pin"]["sha256"]))
check(all(summaries[metric]["first_original"]["bands"]["e"] == original_intervals[metric]
          for metric in ("J", "H", "Hdel")), "first-original bands differ from sealed intervals")
city_ref = analysis["frozen_sources"]["dev_recordings"]["target"]
with pinned(city_ref, readonly=True).open(encoding="utf-8-sig", newline="") as stream:
    city_groups = {}
    recordings = {}
    for row in csv.DictReader(stream):
        day = row["vehicle_day"]
        city_groups.setdefault(day, set()).add(row["city_status"])
        recordings[row["recording_id"]] = day
check(set(city_groups) == set(roster) and set(recordings) == {row["recording"] for row in authority.values()}
      and all(recordings[row["recording"]] == row["vehicle_day"] for row in authority.values())
      and all(len(states) == 1 for states in city_groups.values()), "city table does not map to frozen dev roster")
known = {day for day, statuses in city_groups.items() if statuses == {"inferred_from_archive_name"}}
check(Counter(roster[day] for day in known) == {"X": 16, "Y": 7, "other": 13}, "registered city support differs")
historical_pins = [
    ref(path / "HEADER.json", sha)
    for path, sha in zip(historical, (
        "5c6bdfa695dee1ed2ba808699a83eade088a968363617c4e6d63f7a2f3bd35f8",
        "55893d086de0fdd4ec7c99c1a204d4140e8c71130f5b3e7d127b43a0229a4af2",
        "30ce6ac2ec8c2ff00fcfa9e2065854e342df065e38ef9213568a4a08c6fb5f46",
    ))
]
meta_ref = analysis["frozen_sources"]["existing_first_pair_window_metadata"]
official, placebo_error = [], None
try:
    metadata = load(meta_ref)
    runtime, _ = make_runtime()
    for seed, path, header_pin in zip((20261006, 20261007, 20261008), historical, historical_pins):
        header = load(header_pin)
        check(header["system"] == seed, "historical slice seed differs")
        values, _ = slice_reference(runtime, path, w / "history/features", metadata)
        official.append({key: dict(authority[key], **value) for key, value in values.items()})
    validate_systems(official[:2], authority, roster, identity)
    validate_systems(official[1:], authority, roster, identity)
except (ValueError, OSError, KeyError, RuntimeError) as exc:
    placebo_error = f"{type(exc).__name__}: {exc}"

result = {"metrics": {}, "limitations": LIMITATIONS, "third_layer": "skipped_optional_layer_not_enabled",
          "trigger": decision, "second_state": "available"}
first_j = original_intervals["J"]
for metric, views in summaries.items():
    tables, _ = d5.daily_tables(*left, roster, metric)
    sensitivity = reports.study_rows(tables, roster, known, identity)
    sensitivity["known_other"] = d5.band(reports.signed_subset(tables, known), d5.CONTRASTS["c"])
    statement = terminal_statement(first_j, bit["append"], "available", metric_interval=views["pooled"]["bands"]["e"],
                                   first_common_point=views["first_common"]["bands"]["e"]["point"],
                                   second_common_point=views["second_common"]["bands"]["e"]["point"], metric=metric)
    check(statement["final"], "terminal branch is pending")
    result["metrics"][metric] = {
        "supports": {name: annotate_support(view, authority, roster, identity, d5) for name, view in views.items()},
        "common_pair_difference": common_pair_difference(views, authority, roster, identity, d5, "available"),
        "main_statement": statement,
        "sensitivity": describe(annotate_sensitivity(sensitivity, *left, authority, roster, identity, metric, known, d5)),
        "exclusion": {"status": "source_not_bound", "needed": "frozen dev tight/wide original-training verified m0=1 window keys"},
        "placebo": {"status": "source_unavailable", "reason": placebo_error} if placebo_error else
          describe(annotated_placebo(reports.placebo_rows(tuple(official), roster, metric),
                                     official, authority, roster, identity, metric, d5)),
    }

support_ids = {}
for metric, entry in result["metrics"].items():
    support_ids[metric] = {name: view.pop("window_ids") for name, view in entry["supports"].items()}
with (run / "window_supports.json.gz").open("xb") as raw:
    with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as stream:
        stream.write(json.dumps(support_ids, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
operation = write("terminal_bindings.json", {
    "handoff_sha256": "74f607b74046c50e0be8f9732d0f6f93199b914791b05650b3d3cdab3fbc4bf0",
    "python": sys.version, "numpy": numpy.__version__, "argv": sys.orig_argv,
    "interpreter": ref(Path(sys.executable)),
    "source_lock": lock, "implementation_sha256": implementation, "historical_inputs_sha256": inputs,
    "analysis": analysis_ref, "projections": analysis["projections"], "frozen_sources": analysis["frozen_sources"],
    "first": {"root": str(first), "candidates": c1, "index": first_index, "stage_pins": fp},
    "second": {"root": str(second), "candidates": c2, "site_signoff": sign_ref, "binding": sign["second_pair_binding"],
               "delivery": delivery_ref, "stage_pins": rp},
    "trigger": ref(first / decision_pin["path"], decision_pin["sha256"]),
    "trigger_seal": ref(first / seal_pin["path"], seal_pin["sha256"]),
    "city_source": city_ref, "known_city_days": sorted(known),
    "official_historical_slice_headers": historical_pins,
    "window_supports": ref(run / "window_supports.json.gz"),
    "detail": "Two read-only output roots wired to the maintained verified_systems and terminal report/statistics calls.",
})
report = write("terminal_report.json", result)
print("TERMINAL_WRITTEN", json.dumps({"report": report, "operation": operation, "placebo_error": placebo_error}), flush=True)
PY
"$tur/bin/python3.10" -I -B - "$run" "$start" "$rc" <<'PY'
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import json, sys
folder = Path(sys.argv[1])
record = {"started_at": sys.argv[2], "closed_at_utc": datetime.now().astimezone().isoformat(),
          "status": int(sys.argv[3]), "writers_closed": True, "scope": "CL417 two-pair terminal statistics"}
for name in ("stdout", "stderr"):
    record[name+"_sha256"] = sha256((folder/(name+".txt")).read_bytes()).hexdigest()
with (folder/"closed.json").open("x", encoding="utf-8") as stream:
    json.dump(record, stream, sort_keys=True)
    stream.write("\n")
print("TERMINAL_CLOSED", json.dumps(record), sha256((folder/"closed.json").read_bytes()).hexdigest())
PY
cat "$run/stdout.txt"
cat "$run/stderr.txt" >&2
exit "$rc"
