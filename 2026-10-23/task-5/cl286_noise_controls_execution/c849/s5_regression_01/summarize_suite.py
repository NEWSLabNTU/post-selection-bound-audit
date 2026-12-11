"""Postprocess saved outputs only. No test entry is imported or rerun."""
import hashlib
import json
from pathlib import Path

here=Path(__file__).resolve().parent
suite=here/"suite"
records=suite/"records"
base=here.parent.parent
workspace=base.parent
linux_workspace="/mnt/d/Codex/2026-10-23/task-5/"
def load(p):
    return json.loads(p.read_bytes())
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def local(p):
    assert p.startswith(linux_workspace),p
    return workspace/p[len(linux_workspace):]

out={"exit_codes":{},"matrix":[],"comparisons":[],"faults":[],"module_identities":[]}
for name in load(suite/"PLAN.json")["order"]:
    rec=load(records/(name+".result.json"))
    assert rec["observed"]==rec["expected"]==0,(name,rec)
    out["exit_codes"][name]=rec["observed"]
matrix=load(records/"matrix.after.json")
expected_cases=[f"rev{v:02}_{fixture}" for v in range(7,13) for fixture in ("old","distinct")]
assert matrix["unchanged"] and [case["case"] for case in matrix["cases"]]==expected_cases
order=["A1","A2","A3"]+[prefix+str(i) for i in range(1,7) for prefix in ("B","C")]
for case in matrix["cases"]:
    tag=case["case"]
    result=load(records/("matrix_"+tag+".PASSED.json"))
    first=load(records/("matrix_"+tag+".FIRST_RESULT.json"))
    assert result["expected_behavior_verified"] and result["all_truth_related_counts_zero"]
    assert not first["forbidden"] and case["rc"]==0
    spawnorder=[r["role"] for r in first["spawns"]]
    if tag=="rev07_distinct":
        assert result["expected_failure"] and "resolved import differs" in first["error"]["message"]
        assert spawnorder==order[:6] and len(first["crosses"])==1
        assert {r for r,v in first["roles"].items() if v["status"]=="completed"}==set(order[:5])
        assert first["roles"]["B2"]["status"]=="stopped" and first["roles"]["B2"]["opens"]==first["roles"]["B2"]["gets"]==0
    else:
        assert result["original_assertion_count"]==89 and not result["expected_failure"]
        assert all(r["ok"] for r in result["checks"]) and spawnorder==order
        assert set(first["roles"])==set(order) and all(r["status"]=="completed" for r in first["roles"].values())
        assert len(first["crosses"])==6 and first["error"] is None
    out["matrix"].append(dict(case=tag,original_assertions=result["original_assertion_count"],
        total_recorded=len(result["checks"]),internal_error=first["error"]["message"] if first["error"] else None,
        spawns=len(first["spawns"]),crosses=len(first["crosses"]),qualified=True))
plan=load(suite/"PLAN.json")
recovery_states=[]
for name in plan["order"][1:4]:
    folder=records/Path(name).stem
    record=load(folder/"compare_resume.result.json")
    rows=record["reduced_payloads"]
    result=record["result"]
    assert len(rows)==15 and all(row["byte_equal"] and row["sha256"][0]==row["sha256"][1] for row in rows)
    assert [row["role"] for row in rows]==order
    for row in rows:
        paths=list(map(local,row["paths"]))
        assert paths[0].read_bytes()==paths[1].read_bytes() and [sha(p) for p in paths]==row["sha256"]
    normalized=list(folder.glob("report_*.normalized.json"))
    assert len(normalized)==2 and normalized[0].read_bytes()==normalized[1].read_bytes()
    assert all(result[field] for field in ("report_byte_equal_after_declared_metadata_exemptions","completed_continuation_no_reopen","continued_report_byte_equal"))
    assert len(result["raw_artifacts_unchanged"])==3
    for path,identity in result["raw_artifacts_unchanged"].items():
        assert sha(local(path))==identity["sha256"]
        assert local(path).stat().st_size==identity["bytes"]
    recovery_states.append(result["raw_artifacts_unchanged"])
    out["comparisons"].append(dict(name=name,reduced_byte_equal=len(rows),normalized_report_equal=True,
        no_reopen=True,raw_artifacts_unchanged=len(result["raw_artifacts_unchanged"])))
assert recovery_states[0]==recovery_states[1]==recovery_states[2]
out["raw_mtime_ns_stable_across_all_three_recoveries"]=True
faults=load(records/"faults.after.json")
fault_names=["disk_full","memory","rename","capacity","reduced_fail","hard_exit_raw","hard_exit_reduced"]
assert faults["unchanged"] and [r["fault"] for r in faults["cases"]]==fault_names
for case in faults["cases"]:
    name=case["fault"]
    saved=load(records/("fault_"+name+".PASSED.json"))
    first=load(records/("fault_"+name+".FIRST_RESULT.json"))
    assert case["rc"]==0 and first["error"] is None and saved["expected_behavior_verified"]
    a1=first["receipts"]["A1"]
    if name== "reduced_fail":
        assert a1["status"]=="stopped" and "continuation payload persistence failed" in a1["error"] and "raw_gains" not in a1
    elif name.startswith("hard_exit_"):
        assert a1["status"]=="stopped" and a1["child_exitcode"]==73
        assert saved["result"]["actual_receipt_absent"] and saved["result"]["parent_interrupted_receipt"]["status"]=="stopped"
    else:
        marker={"disk_full":"ENOSPC injected","memory":"MemoryError","rename":"rename injected","capacity":"insufficient free space"}[name]
        assert a1["status"]=="completed" and a1["raw_gains"]["status"]=="not_written" and marker in a1["raw_gains"]["reason"]
        assert first["receipts"]["A2"]["status"]=="completed" and first["receipts"]["A2"]["raw_gains"]["status"]=="written"
    out["faults"].append(dict(case=name,A1=first["receipts"]["A1"]["status"],optional_raw=first["receipts"]["A1"].get("raw_gains"),passed=True))
receipt=load(records/"test6.result.json")
assert receipt["error"] is None and all(c["ok"] and c["got"]==c["want"] for c in receipt["checks"])
out["receipt_rows"]=len(receipt["checks"])
expected_hashes={}
for key,digest in load(suite/"location_checks.json")["dependency_pins"].items():
    expected_hashes[str((workspace/key).resolve())]=digest
for key,digest in load(here/"RECEIPT_MODULES_BEFORE.json")["files"].items():
    expected_hashes[str((workspace/key).resolve())]=digest
for f in sorted(records.glob("modules_*.jsonl")):
    for line in f.read_bytes().splitlines():
        entry=json.loads(line)
        for row in entry["modules"]:
            p=local(row["path"])
            assert sha(p)==row["sha256"]
            if row["expected_path"]:assert row["expected_path"]==row["path"]
            assert row["sha256"]==expected_hashes[str(p.resolve())]
        out["module_identities"].append(dict(file=f.name,pid=entry["pid"],case=entry["case"],modules=len(entry["modules"])))
for path,digest in load(suite/"BEFORE.json")["files"].items():assert sha(here/path)==digest,path
out["suite_files_preserved"]=True
with (here/"SUITE_RESULT.json").open("x",encoding="utf-8") as f:json.dump(out,f,indent=2,ensure_ascii=False)
print("matrix",len(out["matrix"]),"comparisons",len(out["comparisons"]),"faults",len(out["faults"]),
      "receipt checks",out["receipt_rows"],"identity rows",len(out["module_identities"]),"artifact",sha(here/"SUITE_RESULT.json"))
