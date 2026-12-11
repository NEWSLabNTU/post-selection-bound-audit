"""Verify the three point-named SSH receipts and scan their recorded request text."""
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
LOG = HERE.parents[2] / "cl131_post_seed2_tools" / "phase_b" / "ssh_log"
REQUESTS = {
    2836: ("read_241_first.sh", 0),
    2839: ("run_241_frozen.sh", 1),
    2840: ("read_editable_targets_241.sh", 0),
}
DESTRUCTIVE = re.compile(r"\b(?:sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\s+-?[\w/\"]")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def compare(item, observed, expected):
    print(json.dumps({"item": item, "observed": observed, "expected": expected}, sort_keys=True))
    if observed != expected:
        raise ValueError(item)


def main():
    for serial, (name, rc) in REQUESTS.items():
        folder = LOG / f"{serial}_10.4.42.241"
        meta = json.loads((folder / "meta.json").read_bytes())
        request = (folder / "request.txt").read_text(encoding="utf-8")
        standard = (folder / "stdout.txt").read_bytes()
        errors = (folder / "stderr.txt").read_bytes()
        compare(f"{serial} requested host, remote rc", [meta["host"], meta["rc"]], ["10.4.42.241", rc])
        compare(f"{serial} untouched request", sha((HERE / name).read_bytes()), meta["request_sha256"])
        compare(f"{serial} recorded request", sha(request.encode()), meta["request_sha256"])
        compare(f"{serial} stdout", sha(standard), meta["stdout_sha256"])
        compare(f"{serial} stderr", sha(errors), meta["stderr_sha256"])
        first = next(line for line in request.splitlines() if line.startswith("nvidia-smi "))
        print(json.dumps({"serial": serial, "start": meta["start"], "end": meta["end"],
                          "gpu_query": first, "destructive_command_matches": DESTRUCTIVE.findall(request),
                          "request_line_count": len(request.splitlines()),
                          "stdout_line_count": len(standard.splitlines()),
                          "stderr_line_count": len(errors.splitlines())}))
    print("LOCAL_SCOPE: exact-path source and receipt reads, source bundle generation, optional local shell parse, local evidence sealing")
    print("REMOTE_SCOPE: two read-only queries and one exclusive task-only CPU package; fixed timeouts; three recorded SSH invocations")
    print("SCAN_GAPS: pattern scan cannot certify Python or C-extension side effects, other threads, polls, or global host state")


if __name__ == "__main__":
    main()
