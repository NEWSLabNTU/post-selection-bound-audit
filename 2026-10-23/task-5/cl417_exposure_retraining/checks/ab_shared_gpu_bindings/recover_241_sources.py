"""Validate one existing SSH receipt and recover only its four pinned source objects."""
import base64
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
RAW = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/2832_10.4.42.241"
SOURCE_ROOT = "/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/"
PINS = {
    "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
    "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80",
    "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
    "unitraj/configs/method/autobot.yaml": "df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(label, got, expected):
    print(json.dumps({"field": label, "observed": got, "expected": expected}), flush=True)
    if got != expected:
        raise ValueError(f"unexpected {label}")


def main():
    meta = json.loads((RAW / "meta.json").read_bytes())
    stdout = (RAW / "stdout.txt").read_bytes()
    stderr = (RAW / "stderr.txt").read_bytes()
    own_request = (HERE / "read_241_shared.sh").read_bytes()
    recorded = (RAW / "request.txt").read_bytes().replace(b"\r\n", b"\n")
    check("host and remote rc", [meta["host"], meta["rc"]], ["10.4.42.241", 0])
    check("request SHA", [digest(recorded), meta["request_sha256"]], [digest(own_request)] * 2)
    check("stdout/stderr SHA", [digest(stdout), digest(stderr)], [meta["stdout_sha256"], meta["stderr_sha256"]])
    check("stderr bytes", len(stderr), 0)
    rows = [json.loads(line[7:]) for line in stdout.decode().splitlines() if line.startswith("SOURCE ")]
    check("point-named source set", sorted(row["path"] for row in rows), sorted(SOURCE_ROOT + p for p in PINS))
    copied = []
    for row in rows:
        relative = row["path"][len(SOURCE_ROOT):]
        if row["status"] == "PENDING":
            print(json.dumps({"path": row["path"], "expected": PINS[relative], "status": "PENDING"}), flush=True)
            continue
        raw = base64.b64decode(row["base64"], validate=True)
        check(relative, [row["observed"], digest(raw), len(raw)], [PINS[relative], PINS[relative], row["bytes"]])
        copied.append((relative, raw))
    for relative, raw in copied:
        path = HERE / "recovered" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(raw)
    print(f"RECOVERY files={len(copied)} remote_reads=1", flush=True)


if __name__ == "__main__":
    main()
