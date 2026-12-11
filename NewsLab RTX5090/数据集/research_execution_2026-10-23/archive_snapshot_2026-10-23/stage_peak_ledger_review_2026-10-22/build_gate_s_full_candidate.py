"""Build the immutable 710-recording full-conversion candidate plan; never executes it."""
from __future__ import annotations

import csv, gzip, hashlib, json
from collections import Counter
from pathlib import Path

DATA = Path(r"D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits")
OUT = Path(__file__).resolve().parent
FILES = {
    "train": (DATA / "train_pool_v2_recordings.csv", "ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b"),
    "development": (DATA / "development_v2_full_recordings.csv", "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df"),
    "allowlist": (DATA / "train_development_full_db_extraction_allowlist.csv", "88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6"),
}
PROJECT = "/mnt/disk1/thsxw/unitraj_av2_v1"

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))

for path, expected in FILES.values():
    assert sha(path) == expected, path
registered = rows(FILES["train"][0]) + rows(FILES["development"][0])
allow = rows(FILES["allowlist"][0])
by_id: dict[str, list[dict]] = {}
for r in allow: by_id.setdefault(r["recording_id"], []).append(r)
assert len(registered) == len({r["recording_id"] for r in registered}) == 710
selected=[]
for ordinal, r in enumerate(registered, 1):
    matches=by_id.get(r["recording_id"], [])
    assert len(matches) == int(r["db_shards"])
    assert all(x["split"] == r["split"] and x["archive"] == r["archive"] for x in matches)
    selected.append({
        "ordinal": ordinal, "split": r["split"], "city": r["city"],
        "recording_id": r["recording_id"], "archive": r["archive"],
        "input_bytes": int(r["uncompressed_db_bytes"]),
        "shards": [{"member_path": x["member_path"], "bytes": int(x["uncompressed_db_bytes"])} for x in matches],
    })
assert sum(len(x["shards"]) for x in selected) == 6887
assert sum(x["input_bytes"] for x in selected) == 784_557_981_696
assert all(sum(s["bytes"] for s in x["shards"]) == x["input_bytes"] for x in selected)

plan={
 "schema":"gate-s-full-production-plan-candidate-v0.1",
 "status":"CANDIDATE_NOT_APPROVED_NOT_DEPLOYED",
 "scope":"complete registered train/development ScenarioNet conversion only",
 "input_manifests":{k:{"sha256":e,"name":p.name} for k,(p,e) in FILES.items()},
 "counts":{"recordings":710,"shards":6887,"input_bytes":784_557_981_696,
           "split_counts":dict(Counter(x["split"] for x in selected))},
 "paths":{
   "project_root":PROJECT,
   "extracted_root":PROJECT+"/data/extracted/nuplan_v1.1_split_v2",
   "maps_root":PROJECT+"/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0",
   "code_root":PROJECT+"/code/gate_s_full_v0_1",
   "writer_root":PROJECT+"/data/scenarionet/nuplan_train_dev_v2_full_v0_1",
   "runtime_root":PROJECT+"/runtime/gate_s_full_v0_1"},
 "conversion_identity":{
   "scenario_length_frames":150,"sample_period_seconds":0.1,
   "recording_concurrency":1,"processes":1,"gpu":False,
   "pilot_outputs_reused":False,
   "note":"Complete 710-recording fresh run; existing 15-recording pilot remains untouched and is already included in current df."},
 "budget_candidate":{
   "logical_writer_hard_limit_bytes":900_000_000_000,
   "physical_observation_stop_bytes":900_000_000_000,
   "free_space_planning_charge_bytes":945_000_000_000,
   "physical_margin_note":"The extra 45 GB is free-space admission reserve only, not output allowance or a filesystem worst-case proof",
   "nonwriter_stop_bytes":4*1024**3,"df_low_water_bytes":4_000_000_000_000,
   "next_action_admission":"free_before >= df_low_water + remaining_planned_charge, with next action counted once",
   "on_limit":"stop whole run; never skip, replace, truncate, or change stride"},
 "runtime_candidate":{"rlimit_as_bytes":16*1024**3,"nice":19,"ionice":"idle","cuda_visible_devices":"",
   "background":"nohup with persistent singleton lock, PID/start identity, per-recording events, and exact final exit code"},
 "recordings":selected}
canonical=json.dumps(plan,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
pretty=json.dumps(plan,ensure_ascii=False,sort_keys=True,indent=2).encode()
(OUT/"GATE_S_FULL_PLAN_CANDIDATE_V0_1.json").write_bytes(pretty)
with gzip.GzipFile(filename=str(OUT/"GATE_S_FULL_PLAN_CANDIDATE_V0_1.json.gz"),mode="wb",compresslevel=9,mtime=0) as f: f.write(pretty)
(OUT/"GATE_S_FULL_PLAN_CANDIDATE_V0_1.sha256").write_text(hashlib.sha256(canonical).hexdigest()+"  canonical-json\n",encoding="ascii")
print(json.dumps({"canonical_plan_sha256":hashlib.sha256(canonical).hexdigest(),"recordings":710,"shards":6887,"input_bytes":784_557_981_696}))
