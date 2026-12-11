"""Build/verify a closed list of small local files; never contact the server."""
import argparse
from datetime import datetime, timezone, timedelta
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("ex", HERE / "extraction_runner.py")
ex = importlib.util.module_from_spec(sp)
sp.loader.exec_module(ex)


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_list():
    execution = HERE.parent
    extraction = execution.parent
    data = extraction.parent
    research = data.parent / "冻结实验协议与数据边界"
    split = data / "split_registration_v2"
    items = []
    def add(role, path, remote):
        items.append({"role":role,"source":str(path),"remote_relative_path":remote})
    for name in ["EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md","STAT_INFERENCE_REGISTRATION_V1.md",
                 "FROZEN_MANIFEST_V1_2.json","FROZEN_SHA256SUMS_V1_2.txt"]:
        add("research",research/name,"inputs/research_protocol/"+name)
    index = split / "SHA256SUMS.txt"
    add("split",index,"inputs/split_registration_v2/SHA256SUMS.txt")
    for line in index.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ",1)
        ex.relative_parts(rel)
        ex.require(file_hash(split/rel)==digest,"LOCAL_SPLIT_CHECKSUM:"+rel)
        add("split",split/rel,"inputs/split_registration_v2/"+rel)
    for name in ["EXPECTED_ARCHIVES_V1.csv","EXPECTED_ALLOWLIST_SUMMARY_V1.csv"]:
        add("extraction",extraction/name,"inputs/extraction_spec/"+name)
    for name in ["EXECUTOR_PROMPT_V1_3.md","EXECUTION_CHANGELOG.md"]:
        add("extraction",execution/name,"inputs/extraction_spec/"+name)
    for name in ["extraction_runner.py","preflight_capture.py","portable_inputs.py","test_acceptance.py"]:
        add("code",HERE/name,"inputs/code/"+name)
    add("acceptance",execution/"acceptance"/"ACCEPTANCE_FINAL.json",
        "inputs/acceptance/ACCEPTANCE_FINAL.json")
    add("acceptance",execution/"ACCEPTANCE_REPORT.md","inputs/acceptance/ACCEPTANCE_REPORT.md")
    return items


def build(destination, sources, metadata):
    """No recursion through external manifests, no overwrites, paths rooted in inputs."""
    destination = Path(destination)
    destination.mkdir(parents=True,exist_ok=False)
    tree = ex.Tree(destination)
    entries, ledger, seen = [], [], set()
    try:
        for item in sources:
            rel=item["remote_relative_path"]
            parts=ex.relative_parts(rel)
            ex.require(parts[0]=="inputs" and len(parts)>=3,"PORTABLE_DESTINATION_INVALID")
            ex.require(rel not in seen,"PORTABLE_DUPLICATE_DESTINATION")
            seen.add(rel)
            source=Path(item["source"])
            ex.require(source.is_absolute() and not source.is_symlink(),"PORTABLE_SOURCE_INVALID")
            parent=ex.Tree(source.parent)
            try:
                data=parent.read_small(source.name)
            finally:
                parent.close()
            digest=hashlib.sha256(data).hexdigest()
            tree.write_new(rel,data)
            entry={"role":item["role"],"remote_relative_path":rel,"bytes":len(data),"sha256":digest}
            entries.append(entry)
            ledger.append(dict(entry,local_source_path=str(source)))
        manifest={"version":"1.3","created_at":datetime.now(timezone(timedelta(hours=8))).isoformat(),
                  "files":entries,"metadata":metadata,
                  "historical_source_bindings":"Archived evidence only; not remote file-open instructions.",
                  "runtime_preflight":"Separate preflight.json and runtime_review.json outside immutable inputs."}
        raw=(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
        tree.write_new("portable_input_manifest.json",raw)
    finally:
        tree.close()
    return hashlib.sha256(raw).hexdigest(), ledger


def verify(destination, digest):
    tree=ex.Tree(destination)
    try:
        manifest=ex.verify_bundle(tree,digest,require_code_location=False)
        ex.load_production(tree)
    finally:
        tree.close()
    return {"state":"VERIFIED","files":len(manifest["files"]),"manifest_sha256":digest,
            "registration":"6887 members, 710 recordings, 179 days; metadata only"}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--build",type=Path)
    parser.add_argument("--verify",type=Path)
    parser.add_argument("--manifest-sha256")
    args=parser.parse_args()
    if args.build:
        result_path=HERE.parent/"acceptance"/"ACCEPTANCE_FINAL.json"
        acceptance=json.loads(result_path.read_text(encoding="utf-8"))
        ex.require(acceptance["passed"] is True,"ACCEPTANCE_NOT_PASSED")
        for name,digest in acceptance["code_hashes"].items():
            ex.require(file_hash(HERE/name)==digest,"CODE_CHANGED_AFTER_ACCEPTANCE:"+name)
        digest,ledger=build(args.build,source_list(),{"scope":"Approved execution-side corrections only",
                       "authorization":"Current conversation: implement execution fixes and acceptance.",
                       "server_executed":False})
        with (HERE.parent/"LOCAL_TRANSFER_LEDGER.json").open("x",encoding="utf-8") as handle:
            json.dump({"manifest_sha256":digest,"files":ledger},handle,ensure_ascii=False,indent=2)
        print(json.dumps(verify(args.build,digest),ensure_ascii=False))
    elif args.verify:
        ex.require(args.manifest_sha256 is not None,"MANIFEST_HASH_REQUIRED")
        print(json.dumps(verify(args.verify,args.manifest_sha256),ensure_ascii=False))
    else:
        parser.error("choose --build or --verify")


if __name__=="__main__":
    raise SystemExit(main())

