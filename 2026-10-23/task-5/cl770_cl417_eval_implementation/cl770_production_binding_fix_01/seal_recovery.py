"""Verify final bytes and claims receipts, then create the review manifest."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
names = ("DESIGN_CL417_PRODUCTION_RECOVERY_DRAFT", "WALK_CL417_PRODUCTION_RECOVERY_DRAFT",
         "EVIDENCE_CL417_PRODUCTION_RECOVERY_DRAFT", "ACCEPTANCE_PLAN_241_RECOVERY_DRAFT", "REPORT_CL770_PRODUCTION_RECOVERY_01")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def receipt(name, wanted):
    for suffix in ("_3", "_2", ""):
        path = root / ("CLAIMS_" + name + suffix + ".txt")
        if path.is_file():
            lines = path.read_text(encoding="utf-8").splitlines()
            if lines[-1] == "RESULT: PASS" and "draft sha256 after fill: " + wanted in lines:
                return path
    raise ValueError("missing final PASS for " + name)


def main():
    files = {}
    for name in names:
        document = root / (name + ".md")
        value = sha(document)
        check = receipt(name, value)
        files.update({document.name: value, check.name: sha(check)})
        print(f"{name} observed=PASS expected=PASS sha={value}")
    lock = root / "PRODUCTION_SOURCE_LOCK_r3.json"
    frozen = json.loads(lock.read_bytes())
    for name, proof in frozen["sources"].items():
        if sha(root / name) != proof["sha256"]:
            raise ValueError("production source differs: " + name)
    for name, value in frozen["tools"].items():
        if sha(root / name) != value:
            raise ValueError("tool source differs: " + name)
    fixture = json.loads((root / "TARGET_FIXTURE_CONTRACT.json").read_bytes())
    if (fixture["case_manifest_fields"]["plan_sha256"] != files["ACCEPTANCE_PLAN_241_RECOVERY_DRAFT.md"]
            or fixture["source_lock_sha256"] != sha(lock)):
        raise ValueError("target draft plan and source pins differ")
    files.update({name: sha(root / name) for name in (
        "PRODUCTION_SOURCE_LOCK_r3.json", "PRODUCTION_RECOVERY_DIFF_01.patch",
        "FORMAL_BINDINGS_RECOVERY_DRAFT.json", "CANDIDATE_ACCESS_CARRY_FORWARD.json", "TARGET_FIXTURE_CONTRACT.json",
        "production_entry.py", "formal_phases.py", "formal_recovery.py", "target_recovery_cases.py", "diagnose_reentry.py",
        "records/step0.stdout.txt", "records/diagnostic_plan.json", "records/diagnostic.stdout.txt", "records/static.stdout.txt",
        "records/local_scope.jsonl", "records/scope_scan.stdout.txt")})
    path = root / "DELIVERY_MANIFEST_PRODUCTION_RECOVERY_01.json"
    with path.open("x", encoding="utf-8", newline="\n") as out:
        json.dump({"scope": "local deterministic diagnostics and target plan; no target execution", "files": files}, out, indent=2, sort_keys=True)
        out.write("\n")
    print(f"FINAL_PASS files={len(files)} sha256={sha(path)}")


if __name__ == "__main__":
    main()
