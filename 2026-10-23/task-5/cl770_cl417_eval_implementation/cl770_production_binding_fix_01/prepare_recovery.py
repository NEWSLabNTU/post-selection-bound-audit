"""Verify prior receipts and copy only the enumerated production sources."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREV = ROOT.parent / "cl770_production_binding_prep_01"
T5 = ROOT.parents[1]
GATE = T5 / "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_production_prep01"
CPU = GATE.parent / "gate_cl770_real_entry01"
DOCS = (
    (GATE / "SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01.md", "9dae3d2a125f3b5322f1f5285cda42b76e9430b8ccfec9bb72cd585e09d8f897", ""),
    (GATE / "GATE_CL770_PRODUCTION_PREP_01.md", "4e34fc592eae4a09743bb80956fac3c6c73a22e4c975a5ab8de86ec894005c23", "_2"),
    (CPU / "GATE_CL770_TARGET_CPU_01.md", "292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7", "_3"),
    (PREV / "REPORT_CL770_PRODUCTION_BINDING_PREP_01.md", "48b5594c063e1b15370a8bf0f3d06c289bc7bb80199cffe6070f15f9e53c8aab", ""),
    (PREV / "ACCEPTANCE_PLAN_241_DRAFT.md", "bfe0f83ae24d653c1338af6509d32d288dfa49e9c0def8ece91f2d107ac08186", "_2"),
    (PREV / "DESIGN_CL417_PRODUCTION_BINDING_DRAFT.md", "5a3a4acbeab4414ba156e96820a61924254952654a73e4cd3355c6fd5428aecf", ""),
    (PREV / "WALK_CL417_PRODUCTION_BINDING_DRAFT.md", "68f34c256be5dcdb437015f34ff0feb40e887234491b3a49a88b0fa4d99966ef", "_2"),
    (PREV / "EVIDENCE_CL417_PRODUCTION_BINDING_DRAFT.md", "278c077967e84b8f255a042ecfd316ebb68c1759165f36d6c405ce2e5b3ff518", "_2"),
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, expected):
    data = path.read_bytes()
    actual = sha(data)
    print(f"{path.relative_to(T5)} observed={actual} expected={expected}", flush=True)
    if actual != expected:
        raise ValueError(f"SHA mismatch {path}")
    return data


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)


def main():
    proofs = {}
    for path, expected, suffix in DOCS:
        checked(path, expected)
        receipt = path.with_name("CLAIMS_" + path.stem + suffix + ".txt")
        raw = receipt.read_bytes()
        lines = raw.decode("utf-8").splitlines()
        bound = "draft sha256 after fill: " + expected in lines
        print(f"{receipt.relative_to(T5)} observed={lines[-1]},{bound} expected=RESULT: PASS,True")
        if lines[-1] != "RESULT: PASS" or not bound:
            raise ValueError(f"receipt mismatch {receipt}")
        proofs[path.relative_to(T5).as_posix()] = {"sha256": expected, "receipt": receipt.relative_to(T5).as_posix(),
                                                 "receipt_sha256": sha(raw)}
    audit = json.loads(checked(GATE / "AUDIT_PREPARATION.json", "a48f6a3acf91b27c6a3ae2d602749a66a76f7a5ff4ccaf86c302e602e923e21d"))
    prep = json.loads(checked(PREV / "PRODUCTION_SOURCE_LOCK_r2.json", "3a365f4908d1edf8ad7fbbff472f7ec65542770e96d7bf7201c9ddd0079de172"))
    closure = {}
    for file, proof in prep["sources"].items():
        data = checked(PREV / file, proof["sha256"])
        write(ROOT / file, data)
        closure[file] = {"path": (PREV / file).relative_to(T5).as_posix(), "sha256": proof["sha256"]}
    for file, num, text in (("formal_phases.py", 171, "receipt.json"), ("formal_phases.py", 236, "producer_pins"),
                            ("amendment01/workflow.py", 78, "raise ValueError"),
                            ("WALK_CL417_PRODUCTION_BINDING_DRAFT.md", 60, "结果交复审")):
        found = text in (PREV / file).read_text(encoding="utf-8").splitlines()[num - 1]
        print(f"{file}:{num}: observed={found} expected=True")
        if not found:
            raise ValueError("governing source anchor differs")
    old = audit["reproduction"]
    if (old["failed_stage"], old["observed"]) != ("reconcile", "stage artifact escaped the restricted root"):
        raise ValueError("reviewer reproduction changed")
    write(ROOT / "records/baseline.json",
          (json.dumps({"documents": proofs, "copies": closure, "review_r1_reproduction": old}, indent=2, sort_keys=True) + "\n").encode())
    print(f"STEP0_PASS documents={len(proofs)} source_files={len(closure)} expected=8,65")


if __name__ == "__main__":
    main()
