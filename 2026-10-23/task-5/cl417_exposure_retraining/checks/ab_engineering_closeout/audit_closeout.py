"""Record scope and verify the frozen five-case offline result."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RECORDS = HERE / "records"
SHADOW = HERE.parent / "ab_shared_gpu_bindings" / "shadow"
OLD = {
    SHADOW / "check_shared.py": "193f7871a14d974b6dea2c8cd43a2f745df4738dbb1cf49887358b9db3f541ca",
    SHADOW / "observe_shared.py": "58d7af37818f6f66c33bd3d349908b89f63147fe70c93267dd1c29c00219ef44",
}


def check(label, actual, expected):
    print(json.dumps({"item": label, "observed": actual, "expected": expected}, sort_keys=True))
    if actual != expected:
        raise ValueError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    for path, pin in OLD.items():
        check("unchanged original " + path.name, sha(path), pin)
    for frozen in (RECORDS / "device_pre.sha256").read_text(encoding="utf-8-sig").splitlines():
        pin, name = frozen.split("  ", 1)
        check("offline lock " + name, sha(HERE / name), pin)
    raw = (RECORDS / "device_tests.jsonl").read_text(encoding="utf-8").splitlines()
    rows = [json.loads(line) for line in raw if line.startswith("{")]
    check("first-run device cases",
          [row["observed"][0] for row in rows],
          ["MATCH", "MISMATCH", "MISMATCH", "MISMATCH", "UNKNOWN"])
    for name in ("LEDGER_ADAPTATION_PLAN_A.md", "RULINGS_2026-11-02_1423.md"):
        print(json.dumps({"exact_root_relative_path": name, "is_file": (ROOT / name).is_file()}))
    for serial in (2824, 2845, 2847):
        point = ROOT / "cl131_post_seed2_tools/phase_b/ssh_log" / f"{serial:04d}_10.4.42.241" / "meta.json"
        meta = json.loads(point.read_bytes())
        print(json.dumps({"previous_evidence": serial, "start": meta["start"], "end": meta["end"], "rc": meta["rc"]}))
    print("TASK_SCOPE_FROM_CODEX_CALLS: exact named reads, local writes in new closeout directory, one offline five-case test and syntax-only CPU probe compilation")
    print("NEW_SSH_REQUESTS=0 REMOTE_WRITES=0 LIVE_PROCESS_SIGNALS=0 GPU_ATTEMPTS=0 START_ENTRY_RUNS=0 LOADER_RUNS=0")
    print("GAPS: this scan does not cover other chats, existing poll4, or unreferenced server files")


if __name__ == "__main__":
    main()
