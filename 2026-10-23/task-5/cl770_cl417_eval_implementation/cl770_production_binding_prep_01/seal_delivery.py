"""Read back final review receipts and verify the handoff manifest."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
docs = ("DESIGN_CL417_PRODUCTION_BINDING_DRAFT", "WALK_CL417_PRODUCTION_BINDING_DRAFT",
        "EVIDENCE_CL417_PRODUCTION_BINDING_DRAFT", "ACCEPTANCE_PLAN_241_DRAFT", "REPORT_CL770_PRODUCTION_BINDING_PREP_01")


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def receipt(name, document):
    for ending in ("_3", "_2", ""):
        file = root / ("CLAIMS_" + name + ending + ".txt")
        if file.is_file():
            rows = file.read_text(encoding="utf-8").splitlines()
            if rows[-1] == "RESULT: PASS" and "draft sha256 after fill: " + document in rows:
                return file
    raise ValueError("no matching PASS: " + name)


def main():
    files = {}
    for name in docs:
        md = root / (name + ".md")
        d = sha(md)
        check = receipt(name, d)
        print(f"{name} observed=PASS expected=PASS sha={d}")
        files.update({md.name: d, check.name: sha(check)})
    names = ("CANDIDATE_ACCESS_CARRY_FORWARD.json", "FORMAL_BINDINGS_DRAFT.json",
             "PRODUCTION_SOURCE_LOCK_r2.json", "PRODUCTION_SOURCE_DIFF_r2.patch",
             "production_entry.py", "probe_241_DRAFT.sh", "run_241_operation_DRAFT.sh",
             "records/step0.stdout.txt", "records/static_r3.stdout.txt", "records/bash_syntax.stdout.txt",
             "records/local_scope.jsonl", "records/scope_scan.stdout.txt")
    files.update({n: sha(root/n) for n in names})
    package = json.loads((root / "PRODUCTION_SOURCE_LOCK_r2.json").read_text(encoding="utf-8"))
    for name, entry in package["sources"].items():
        actual = sha(root / name)
        if actual != entry["sha256"]:
            raise ValueError(name + " source differs")
    for n in ("FORMAL_BINDINGS_DRAFT.json", "CANDIDATE_ACCESS_CARRY_FORWARD.json"):
        json.loads((root/n).read_text(encoding="utf-8"))
    with (root / "DELIVERY_MANIFEST_PRODUCTION_BINDING_01.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump({"scope": "static draft; target execution pending", "files": files}, stream, sort_keys=True, indent=2)
        stream.write("\n")
    print("FINAL_PASS", len(files), "manifest_sha256", sha(root / "DELIVERY_MANIFEST_PRODUCTION_BINDING_01.json"))


if __name__ == "__main__":
    main()
