"""Inventory reviewable bytes and check the original 14 candidate code members."""
import base64
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SHARED = HERE.parent / "ab_shared_gpu_bindings"
OLD = HERE.parent / "20261124_v3_ab_local_bindings"
CANDIDATE = ROOT / (
    "cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/"
    "00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh"
)
EXPECTED = {
    CANDIDATE: "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b",
    SHARED / "shadow/code_pins.json": "1c6c70dc9007af25cbb14e64c94c885f08f22fa9e45166db84c5877a26b1f742",
    OLD / "shadow_config.json": "2d816d6980c4a00c36a904e5b77528ee75e1c49f885ac0fdf0833bbb236a6363",
    OLD / "rehearsal/judge_ab.py": "c51b2ea0f184e4f5c888fcca14820fda9d82868882dc0664e271e71ce89f970c",
}
SHADOW = {
    "shadow/start_shared.py": "reviewed host entry bytes",
    "shadow/shared_common.py": "entry/observer helper",
    "staged/shadow_sequence.sh": "shadow-only sequence",
    "shadow/watch_shared.py": "shadow watcher",
    "shadow/start_241.sh": "shadow start",
    "staged/verify_deploy.py": "deployment verifier",
    "shadow/observe_shared.py": "native observer",
    "shadow/check_shared.py": "capture checker, UUID-token binding conflict is open",
    "shadow/code_pins.json": "candidate code table",
    "staged/site_lock.shared.pending.json": "pending site lock only",
    "staged/shared_contract.json": "reviewed site contract",
    "recovered/unitraj/configs/config.yaml": "authentic candidate YAML",
    "recovered/unitraj/configs/method/autobot.yaml": "authentic candidate YAML",
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(label, observed, expected):
    print(json.dumps({"check": label, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(label)


def identify(path, role):
    raw = path.read_bytes()
    return {"path": path.relative_to(ROOT).as_posix(), "role": role, "bytes": len(raw), "sha256": sha(raw)}


def main():
    for path, expected in EXPECTED.items():
        check(path.name, sha(path.read_bytes()), expected)
    shared_manifest = {row["path"]: row for row in json.loads((SHARED / "bundle_inventory.json").read_bytes())["files"]}
    rows = []
    for name, role in SHADOW.items():
        row = identify(SHARED / name, role)
        expected = shared_manifest[name]
        check(name, (row["sha256"], row["bytes"]), (expected["sha256"], expected["bytes"]))
        rows.append(row)
    rows.extend(identify(path, role) for path, role in (
        (OLD / "shadow_config.json", "nonexecutable shadow configuration"),
        (OLD / "rehearsal/judge_ab.py", "offline A1-A4/B1-B3 checker"),
    ))
    candidate = CANDIDATE.read_bytes()
    pins = json.loads((SHARED / "shadow/code_pins.json").read_bytes())
    check("expected candidate code member count", len(pins), 14)
    candidate_rows = []
    for name, expected in sorted(pins.items()):
        tag = re.escape(name.encode())
        match = re.search(rb"(?ms)^base64 -d > \"\$DDIR/" + tag + rb"\" <<'B64_EOF'\n(.*?)^B64_EOF$", candidate)
        raw = base64.b64decode(b"".join(match[1].split()), validate=True)
        check(name + " embedded code SHA", sha(raw), expected)
        candidate_rows.append({"embedded_in": CANDIDATE.relative_to(ROOT).as_posix(),
                               "name": name, "bytes": len(raw), "sha256": expected})
    fixture = HERE / "unsigned_model_fixture"
    generated = json.loads((fixture / "fixture_manifest.json").read_bytes())
    for name in ("0.h5", "record_keys.json", "unsigned_membership.jsonl"):
        row = identify(fixture / name, "unsigned local model-shaped fixture")
        check(name, {key: row[key] for key in ("bytes", "sha256")}, generated["artifacts"][name])
        rows.append(row)
    rows.append(identify(fixture / "fixture_manifest.json", "unsigned fixture schema and source binding"))
    rows.extend(identify(HERE / "records" / name, "exact candidate model source, recovered read-only")
                for name in ("autobot.py", "base_model.py"))
    output = {"scope": "decision package, no deployment or attempt authority", "files": rows,
              "candidate_embedded_programs": candidate_rows,
              "not_present_in_this_package": [
                  "one-attempt approved site lock, separate approval and delegated cgroup entry",
                  "approved shadow application and independently signed synthetic acceptance basis",
                  "final shadow job, payload, runtime config and deployment manifest",
                  "shadow POSIX file_list source and arm indexes, input links and frozen root record",
                  "actual settled synthetic predecessor identity and shadow-only release",
                  "one-attempt watcher start digest table, bound to the selected attempt identity",
              ]}
    path = HERE / "DECISION_INVENTORY.json"
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(output, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({"artifact": path.name, "sha256": sha(path.read_bytes()), "rows": len(rows),
                      "embedded_rows": len(candidate_rows)}), flush=True)


if __name__ == "__main__":
    main()
