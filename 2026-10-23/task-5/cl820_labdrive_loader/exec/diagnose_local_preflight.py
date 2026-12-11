import hashlib
import json
from pathlib import PurePosixPath

from check_acceptance import HERE, LAB, RECORDS, REMOTE
from benchmark_118 import ROOT, ROOTS


original_argument = "60d405250c2ae424ec1be55ef149d16ecdefe570401aa965f919499e975d091"
read_script = HERE / "read_subset_142.py"
print(json.dumps({
    "checked_relay_argument": original_argument,
    "argument_length": len(original_argument),
    "original_script_sha256": hashlib.sha256(read_script.read_bytes()).hexdigest(),
    "exists": {name: (RECORDS / name).exists() for name in (
        "transfer_142_to_118.txt", "transfer_142_stderr.txt", "transfer_118_stdout.jsonl",
        "transfer_118_stderr.txt")},
}))
print(json.dumps({
    "host_path_type": type(ROOT).__name__,
    "old_local_root": str(REMOTE),
    "old_local_root_is_posix_absolute": REMOTE.is_absolute(),
    "old_lab_root": str(LAB),
    "old_lab_root_is_posix_absolute": LAB.is_absolute(),
    "posix_root": ROOT.as_posix(),
    "posix_root_is_absolute": PurePosixPath(ROOT.as_posix()).is_absolute(),
    "posix_lab_root": ROOTS["lab"].as_posix(),
    "posix_lab_root_is_absolute": PurePosixPath(ROOTS["lab"].as_posix()).is_absolute(),
}))
