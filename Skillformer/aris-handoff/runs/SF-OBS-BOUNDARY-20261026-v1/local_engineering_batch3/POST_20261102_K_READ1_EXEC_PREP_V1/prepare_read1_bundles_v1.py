"""Local metadata-only preparer; never opens a DB or modifies policy."""
import argparse
import csv
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v1 as c


def pin(path):
    return {"path": str(path.resolve()), "sha256": c.sha(path)}


def prepare(output):
    source_path = c.HERE.parent / "SCALEOUT_BATCHES_20261031" / "batch_sources_v3.json"
    source = json.loads(c.read_pin({"path": str(source_path),
        "sha256": "e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd"}))
    stat = json.loads(c.read_pin(source["stat_report"], 16 << 20))
    parents = list(csv.DictReader(io.StringIO(c.read_pin(source["parents_csv"]).decode())))
    wanted = {(x["role"], x["recording_id"]): x for x in parents if x["role"] in {"D0", "V0", "A"}}
    rows = [x for x in stat["parents"] if (x["role"], x["parent_log"]) in wanted]
    c.require(len(rows) == 352 and sum(len(x["db_files"]) for x in rows) == 3295,
              "full scope is not 352 parents/3295 shards")
    small = []
    for role in ("D0", "V0", "A"):
        small.extend(sorted([x for x in rows if x["role"] == role],
                            key=lambda x: (len(x["db_files"]), x["total_size_bytes"], x["parent_log"]))[:2])
    output.mkdir()
    reader_path = c.READERS / "formal_k_db_metadata_read_v2.py"
    reader = c.load_exact(reader_path, c.READER_SHA, "kr1_prep_reader")
    for label, selection, seconds in (("sanity", small, 600), ("full_draft", rows, None)):
        root = c.WORK + "/k_read1_20261102_" + label + "_v1"
        selection = sorted(selection, key=lambda x: (x["role"], x["parent_log"]))
        spec = {"schema": reader.SPEC_SCHEMA, "contract_id": c.load_exact(reader_path, c.READER_SHA, "kr1_contract_reader").CONTRACT,
                "action_id": "k_read1_"+label, "roles": ["A", "D0", "V0"], "d2_roles": ["D0", "V0"],
                "parents": [{"role": x["role"], "parent_log": x["parent_log"]} for x in selection],
                "db_files": [dict(role=x["role"], parent_log=x["parent_log"], **{
                    k: f[k] for k in ("path", "size_bytes", "mtime_ns")}) for x in selection for f in x["db_files"]],
                "production_tools_dir": root, "production_tool_sha256": reader.PINNED_PRODUCTION_SHA256,
                "limits": dict(reader.COMPILED_LIMITS, max_seconds=seconds, max_output_bytes=c.REPORT_CAP)}
        spec_path = output / (label+"_spec.json")
        spec_path.write_bytes(c.canon(spec).rstrip(b"\n"))
        uploads = {"formal_k_db_metadata_read_v2.py": pin(reader_path),
                   **{n: pin(c.TOOLS/n) for n in reader.PINNED_PRODUCTION_SHA256}, "spec.json": pin(spec_path)}
        for action in ("upload", "read"):
            entry = "k_read1_" + ("su" if label == "sanity" else "fu") + ("p" if action == "upload" else "r")
            plan = {"schema": "skillformer_k_read1_plan_v1", "entry": entry, "action": action,
                    "remote_root": root, "reader_seconds": seconds,
                    "reader_spec": pin(spec_path), "uploads": uploads,
                    "upload_entry": "k_read1_"+("sup" if label == "sanity" else "fup"),
                    "chain_sha256": {n: c.sha(c.HERE/n) for n in c.FILES},
                    "report_cap_bytes": c.REPORT_CAP, "wire_cap_bytes": c.WIRE_CAP}
            c.new_json(output/(label+"_"+action+"_plan.json"), plan)
        c.new_json(output/(label+"_scope.json"), {
            "parent_count": len(selection), "db_files": len(spec["db_files"]),
            "parents": [{"role": x["role"], "parent_log": x["parent_log"],
                         "shards": len(x["db_files"]), "frames": int(wanted[(x["role"], x["parent_log"])]["frames"]),
                         "db_bytes": x["total_size_bytes"]} for x in selection],
            "reader_seconds": seconds, "time_budget_note": "等试跑实测后填写" if seconds is None else "试跑候选上限600秒，须另批",
            "sources": {"batch_sources": pin(source_path), "parents_csv": source["parents_csv"], "stat_report": source["stat_report"]}})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    prepare(args.output.resolve())
