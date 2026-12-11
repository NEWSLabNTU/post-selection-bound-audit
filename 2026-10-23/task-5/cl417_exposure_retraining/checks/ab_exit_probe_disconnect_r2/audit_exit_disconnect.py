"""Summarize the local-only scope and verify the first offline receipts."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORDS = HERE / "records"
OLD = HERE.parent / "ab_engineering_closeout" / "cpu_exit_probe_pending.py"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(item, got, want):
    print(json.dumps({"item": item, "observed": got, "expected": want}, sort_keys=True))
    if got != want:
        raise ValueError(item)


def main():
    check("original probe unchanged", sha(OLD), "7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f")
    for line in (RECORDS / "offline_pre.sha256").read_text(encoding="utf-8-sig").splitlines():
        want, name = line.split("  ", 1)
        check("unchanged offline input " + name, sha(HERE / name), want)
    audit = (RECORDS / "offline_exit_results.jsonl").read_text(encoding="utf-8").splitlines()
    entries = [json.loads(line) for line in audit if line.startswith("{")]
    check("first-run local cases", [len(entries), sum(row["observed"] != row["expected"] for row in entries)], [25, 0])
    check("offline evidence mode", audit[-1], "EXIT_DISCONNECT_OFFLINE cases=25 failures=0 ssh_calls=0 cpu_tree_starts=0")
    check("local execution ledger absent", (HERE / "execution_records").exists(), False)
    pattern = re.compile(r"\b(?:sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\s+-?[\w/\"]")
    for name in ("request_01_frozen.sh", "request_02_frozen.sh"):
        lines = (HERE / name).read_text(encoding="utf-8").splitlines()
        print(json.dumps({"pending_artifact": name, "lines": len(lines), "destructive_patterns": pattern.findall("\n".join(lines))}))
    print("MANUAL_SCOPE_FROM_CODEX_CALLS: named local reads, new local package, injected-data tests, OpenSSH -G local expansion, requested local WSL Bash parsing denied")
    print("CURRENT_REMOTE_CONNECTIONS=0 LIVE_SIGNALS=0 CURRENT_CPU_TREES=0 REMOTE_WRITES=0 GPU_ATTEMPTS=0")
    print("GAPS: no actual remote pipe/socket or authentication evidence, no remote namespace/teardown test, no access outside named inputs")


if __name__ == "__main__":
    main()
