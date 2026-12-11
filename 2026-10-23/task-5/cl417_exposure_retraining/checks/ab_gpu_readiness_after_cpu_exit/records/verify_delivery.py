import hashlib
import json
from pathlib import Path


RECORDS = Path(__file__).resolve().parent
PACKAGE = RECORDS.parent
ROOT = PACKAGE.parents[2]
ASSET_AREA = PACKAGE / "prepared_non_authority"
INDEX = ASSET_AREA / "PROPOSED_ASSET_INDEX.json"
FIXTURE = ROOT / "cl417_exposure_retraining/checks/ab_241_gpu_decision/unsigned_model_fixture"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def check(item, observed, expected):
    print(json.dumps({"item": item, "observed": observed, "expected": expected}, sort_keys=True))
    if observed != expected:
        raise SystemExit(1)


def exact_fingerprint(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "sha256": digest(raw)}


def main():
    catalog = json.loads(INDEX.read_bytes())
    check("local asset roles", len(catalog["generated"]), 17)
    found = set()
    for asset in catalog["generated"]:
        path = (ROOT / asset["local"]).resolve(strict=True)
        check("local asset scope " + asset["local"], path.is_relative_to(ASSET_AREA), True)
        if path in found:
            raise ValueError(f"duplicate artifact path {path}")
        found.add(path)
        check(asset["local"], exact_fingerprint(path), {"bytes": asset["bytes"], "sha256": asset["sha256"]})
    for name in ("0.h5", "record_keys.json", "unsigned_membership.jsonl"):
        check("original unsigned fixture " + name, exact_fingerprint(FIXTURE / name), catalog["fixture"][name])

    plans = (("local_pre.sha256", "ACCEPTANCE_PLAN_LOCAL.md", 0),
             ("local_pre.sha256", "build_readiness.py", 1),
             ("local_r2_pre.sha256", "build_readiness_r2.py", 0),
             ("local_r3_pre.sha256", "build_readiness_r3.py", 0))
    for pin_path, name, line in plans:
        want = (RECORDS / pin_path).read_text().splitlines()[line].split()[0]
        check("pre-execution SHA " + name, digest((PACKAGE / name).read_bytes()), want)

    for doc in ("WALK_EVIDENCE_CL417_GPU_AB_AFTER_CPU_EXIT", "DECISION_ONE_PAGE_CL417_GPU_AB"):
        receipt = (PACKAGE / f"CLAIMS_{doc}.txt").read_text(encoding="utf-8").splitlines()
        check(doc + " claims verdict", receipt[-1], "RESULT: PASS")
        recorded_sha = receipt[1].removeprefix("draft sha256 after fill: ")
        check(doc + " receipt still points to same bytes", digest((PACKAGE / f"{doc}.md").read_bytes()), recorded_sha)

    check("local-only builder scope receipt", (RECORDS / "local_evidence_r3.jsonl").read_text().splitlines()[-1],
          "SCOPE_FROM_CODEX: exact named reads and local unsigned artifacts only; no SSH, CPU rerun, live entry or GPU attempt")


if __name__ == "__main__":
    main()
