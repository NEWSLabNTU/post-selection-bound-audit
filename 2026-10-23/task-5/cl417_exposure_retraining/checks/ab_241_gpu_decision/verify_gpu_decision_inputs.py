"""Read only named existing evidence and preserve exact approved model source bytes."""
import base64
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SHARED = HERE.parent / "ab_shared_gpu_bindings"
CPU = HERE.parent / "ab_241_native_cpu_retest_r2"
LOG = ROOT / "cl131_post_seed2_tools/phase_b/ssh_log/2847_10.4.42.241"
PINNED = {
    ROOT / "GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md": "2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662",
    ROOT / "CLAIMS_GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.txt": "291eb6bcdd739f489acddbe3604240b5a560abf77422f61c958055aab5f67524",
    ROOT / "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    CPU / "REPORT_CL417_241_NATIVE_CPU_RETEST_R2.md": "be6eb425a8ed272e6496ae4df84e3acb1191218159b4de003025a9f219122737",
    CPU / "RUN_PLAN_241_NATIVE_CPU_RETEST_R2.md": "49470bc59db794e4035ede6b4d05dfaaea0bc545832b69473c3cf8ca1f8abeef",
    CPU / "input_241_cpu_effective.json": "266b3d00bec33c39d01be34d3dcb1fb458fd3507d8af3e875bccb9d614b6d9c1",
    ROOT / "cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/stdout.txt": "7c44a2934d9c839fcdcfdeeb943ac93065240dd7a3f2ed50c0afa2d5cc536fc1",
    SHARED / "REPORT_CL417_SHARED_GPU_BINDINGS.md": "66ddf836d9bd29db4076bcb4d1f87df4d8617e16d213a113faa04bb69a9c5ec8",
    SHARED / "bundle_inventory.json": "28fad0aa30958dcfa2a52c1eed8fa1ff6a640744aa34d0aaea24a622ebff6a59",
}
INVENTORY_PATHS = (
    "shadow/shared_common.py", "shadow/start_shared.py", "staged/shadow_sequence.sh",
    "shadow/watch_shared.py", "shadow/start_241.sh", "staged/verify_deploy.py",
    "shadow/observe_shared.py", "shadow/check_shared.py", "shadow/code_pins.json",
    "staged/site_lock.shared.pending.json", "staged/shared_contract.json",
    "recovered/unitraj/configs/config.yaml", "recovered/unitraj/configs/method/autobot.yaml",
    "linux_case/fixtures/positive/probe/train/0.h5",
    "linux_case/fixtures/positive/probe/train/file_list.pkl",
    "linux_case/fixtures/synthetic_membership.jsonl", "linux_case/fixtures/synthetic_frozen_roots.json",
    "linux_case/fixtures/synthetic_bindings.json", "linux_case/fixtures/synthetic_basis.json",
)
MODEL_FILES = ("unitraj/models/autobot/autobot.py", "unitraj/models/base_model/base_model.py")


def emit(item, **values):
    print(json.dumps({"item": item, **values}, sort_keys=True), flush=True)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(item, got, want):
    emit(item, observed=got, expected=want, match=got == want)
    if got != want:
        raise ValueError(item)


def main():
    for path, pin in PINNED.items():
        check(path.relative_to(ROOT).as_posix(), sha(path.read_bytes()), pin)
    listing = {row["path"]: row for row in json.loads((SHARED / "bundle_inventory.json").read_bytes())["files"]}
    for name in INVENTORY_PATHS:
        path = SHARED / name
        raw = path.read_bytes()
        check("sha and bytes " + name, [sha(raw), len(raw)], [listing[name]["sha256"], listing[name]["bytes"]])
    meta = json.loads((LOG / "meta.json").read_bytes())
    request = (LOG / "request.txt").read_text(encoding="utf-8")
    raw = (LOG / "stdout.txt").read_bytes()
    stderr = (LOG / "stderr.txt").read_bytes()
    check("host and remote rc", [meta["host"], meta["rc"]], ["10.4.42.241", 0])
    check("frozen local SSH body", sha((HERE / "read_241_model_and_isolation.sh").read_bytes()), meta["request_sha256"])
    check("saved SSH body", sha(request.encode()), meta["request_sha256"])
    check("stdout receipt", sha(raw), meta["stdout_sha256"])
    check("stderr receipt", sha(stderr), meta["stderr_sha256"])
    expected = json.loads((CPU / "input_241_cpu_effective.json").read_bytes())["contract"]["bound_source_sha256"]
    rows = [json.loads(line) for line in raw.decode().splitlines() if line.startswith("{")]
    sources = {row["relative"]: row for row in rows if row["stage"] == "candidate_source" and row.get("match")}
    check("two exact candidate model names", tuple(sources), MODEL_FILES)
    for name, row in sources.items():
        decoded = base64.b64decode(row["source_base64"], validate=True)
        check(name + " source read/hash", [row["expected"], row["observed"], sha(decoded), len(decoded)],
              [expected[name]] * 3 + [row["bytes"]])
        destination = HERE / "records" / Path(name).name
        with destination.open("xb") as output:
            output.write(decoded)
    emit("bounded read scope", serial=meta["n"], start=meta["start"], end=meta["end"],
         request_lines=len(request.splitlines()), stdout_lines=len(raw.splitlines()),
         stderr_lines=len(stderr.splitlines()),
         mutating_command_matches=re.findall(
             r"\b(?:sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\s+-?[\w/\"]", request))
    print("SCOPE: only named original reports, exact prior file inventory entries, one read-only request and its receipt")
    print("GAPS: no audit of other sessions, other accounts, process writes, or permissions beyond named cgroups")


if __name__ == "__main__":
    main()
