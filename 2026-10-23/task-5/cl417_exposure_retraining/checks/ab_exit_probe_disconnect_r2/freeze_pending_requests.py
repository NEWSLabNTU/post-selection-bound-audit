"""Freeze offline bytes without submitting either request."""
import hashlib
import json
import re
from pathlib import Path

from run_ssh_pair_pending import CASE, SSH, SSH_BINARY, SSH_BINARY_SHA


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OLD = HERE.parent / "ab_engineering_closeout"
PINNED = {
    ROOT / "RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.md": "630cfb4f78ccfbd1d89320169ccc0de60512925a97632540ece890c639b3b741",
    ROOT / "CLAIMS_RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.txt": "9b622271cf7b08681e31cab23fbb653a6b253983902d20ee4fc1abbb57401a6e",
    ROOT / "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    OLD / "REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md": "b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1",
    OLD / "records/device_tests.jsonl": "127a2475f2d11a2dd6bd6102bd9ca6dc5c9aa50cdece1da3f0472a42d24416a9",
    OLD / "AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md": "e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0",
    OLD / "CPU_EXIT_PROBE_REVIEW_PLAN_R2.md": "de0f64e27adc2994be113b36787e73b8e962f697f7b68aed2e17a66c97d11e0c",
    OLD / "cpu_exit_probe_pending.py": "7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(item, observed, expected):
    print(json.dumps({"item": item, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(item)


def store(path, data):
    with path.open("xb") as stream:
        stream.write(data)


def build():
    for path, expected in PINNED.items():
        check(path.relative_to(ROOT).as_posix(), sha(path.read_bytes()), expected)
    receipt = (ROOT / "CLAIMS_RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.txt").read_text(encoding="utf-8").splitlines()
    check("ruling receipt", receipt[-1], "RESULT: PASS")
    check("OpenSSH executable SHA", sha(Path(SSH_BINARY).read_bytes()), SSH_BINARY_SHA)
    staged = {}
    for filename in ("cpu_exit_probe_r2.py", "exit_identity_r2.py"):
        raw = (HERE / filename).read_bytes()
        check(filename + " newline contract", b"\r" not in raw and raw.endswith(b"\n"), True)
        compile(raw, filename, "exec")
        staged[filename] = raw
    for filename in ("run_ssh_pair_pending.py", "test_exit_disconnect_offline.py"):
        compile((HERE / filename).read_bytes(), filename, "exec")
    for raw in staged.values():
        check("payload has no heredoc delimiter", b"\nCL417_FROZEN\n" not in raw, True)
    sums = "".join(f"{sha(raw)}  {name}\n" for name, raw in staged.items())
    stage = "".join(f"cat > {name} <<'CL417_FROZEN'\n{raw.decode()}CL417_FROZEN\n" for name, raw in staged.items())
    checksum = f"sha256sum -c - <<'CL417_FROZEN'\n{sums}CL417_FROZEN\n"
    first = (HERE / "first_request.template.sh").read_text(encoding="utf-8").replace("# INSERT_FROZEN_PROBE\n", stage + checksum)
    second = (HERE / "second_request.template.sh").read_text(encoding="utf-8").replace("# INSERT_FROZEN_SHA_CHECK\n", checksum)
    actual = dict(re.findall(r"(?ms)^cat > ([\w.]+) <<'CL417_FROZEN'\n(.*?)^CL417_FROZEN\n", first))
    check("emitted payload SHA", {name: sha(raw.encode()) for name, raw in actual.items()},
          {name: sha(raw) for name, raw in staged.items()})
    check("one controller, one observer and one readback",
          [first.count(" --role controller"), first.count(" --role witness"), second.count(" --role verify")], [1, 1, 1])
    check("budget guarding first and second requests", ["timeout 23s" in first, "timeout 6s" in second,
                                                       "ulimit -f 128" in first], [True, True, True])
    check("frozen requests start with original card query", [raw.splitlines()[2 if i else 3].startswith("nvidia-smi ")
          for i, raw in enumerate((first, second))], [True, True])
    check("no staged writers in second request", not any(token in second for token in ("mkdir ", " > ", "--role controller")), True)
    patterns = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
    check("prior wrapper guard lexical conflicts", [patterns.findall(first), patterns.findall(second)], [[], []])
    bundle = {**staged, "request_01_frozen.sh": first.encode(), "request_02_frozen.sh": second.encode(),
              "run_ssh_pair_pending.py": (HERE / "run_ssh_pair_pending.py").read_bytes(),
              "REQUEST_AND_ACCEPTANCE_PLAN.md": (HERE / "REQUEST_AND_ACCEPTANCE_PLAN.md").read_bytes()}
    manifest = {"case": CASE, "state": "pending_separate_cpu_authority", "host": "10.4.42.241", "uid": 1000090,
                "workspace": "/home/thsxw/cl417_exposure/ab_exit_cpu_disconnect_r2",
                "ssh_argv": SSH, "ssh_binary_sha256": SSH_BINARY_SHA, "controller_seconds": 23,
                "readback_seconds": 7, "remote_writes_max_bytes": 1048576,
                "files": {name: sha(raw) for name, raw in bundle.items()}}
    for name in ("request_01_frozen.sh", "request_02_frozen.sh"):
        store(HERE / name, bundle[name])
    raw_manifest = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    store(HERE / "FROZEN_REQUESTS.json", raw_manifest)
    print(json.dumps({"manifest_sha256": sha(raw_manifest), "frozen": manifest}, sort_keys=True), flush=True)


if __name__ == "__main__":
    build()
