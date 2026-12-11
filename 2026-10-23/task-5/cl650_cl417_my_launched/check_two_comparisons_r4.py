"""Verify the registered inputs and judge each unchanged logged response."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TRACK = ROOT / "cl131_post_seed2_tools/phase_b"
CHECKS = ROOT / "cl417_exposure_retraining/checks"
LOG = TRACK / "ssh_log"
TOOLS = {
    "smoke": (
        CHECKS / "20261123_cl612/script/cmp_smoke_cl612_241.sh",
        "d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972",
        CHECKS / "20261123_cl612/compare/judge_smoke_cl612_r2.py",
        "53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775",
    ),
    "init": (
        CHECKS / "20261123_cl612/script/read_init_records_cl612_r3_241.sh",
        "9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0",
        CHECKS / "20261123_cl613/compare/judge_init_records_cl612_r3.py",
        "3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638",
    ),
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def checked_file(path, expected):
    raw = path.read_bytes()
    digest = sha(raw)
    if digest != expected:
        raise ValueError(f"{path}: expected {expected}, found {digest}")
    return raw


def read_pins():
    path = TRACK / "ssh_log.py"
    checked_file(path, "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2")
    spec = importlib.util.spec_from_file_location("cl650_logged_transport", path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    for key, (request, request_sha, judge, judge_sha) in TOOLS.items():
        data = checked_file(request, request_sha)
        checked_file(judge, judge_sha)
        text = data.decode("utf-8")
        if wrapper.DENY.search(text):
            raise ValueError(f"{key}: wrapper DENY match")
        for match in wrapper.RM.findall(text):
            if not all(any(word.startswith(prefix) for prefix in wrapper.ALLOWED_RM)
                       for word in match.split()[1:] if not word.startswith("-")):
                raise ValueError(f"{key}: wrapper RM match")
        print(f"{key}: request {request_sha}, judge {judge_sha}, both wrapper rules clear")
    checked_file(CHECKS / "20261122_cl526/records/rebuild_01/verdict_AB.txt",
                 "8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85")


def judge_response(key, number):
    folder = LOG / f"{number:04d}_10.4.42.241"
    _, request_sha, judge, judge_sha = TOOLS[key]
    checked_file(judge, judge_sha)
    meta = json.loads((folder / "meta.json").read_bytes())
    print("SSH " + json.dumps(meta, sort_keys=True), flush=True)
    if (meta["n"], meta["host"], meta["request_sha256"], meta["rc"]) != (number, "10.4.42.241", request_sha, 0):
        raise ValueError("SSH or request mismatch")
    raw = folder / "stdout.txt"
    checked_file(raw, meta["stdout_sha256"])
    checked_file(folder / "stderr.txt", meta["stderr_sha256"])
    result_dir = HERE / f"comparison_r4_{key}_{number}"
    result_dir.mkdir()
    result = subprocess.run([sys.executable, "-I", "-B", str(judge), str(raw)], capture_output=True)
    outputs = {}
    for name, data in (("judge_stdout.txt", result.stdout), ("judge_stderr.txt", result.stderr)):
        (result_dir / name).write_bytes(data)
        outputs[name] = sha(data)
    evidence = {"ssh_log": number, "raw_stdout_sha256": meta["stdout_sha256"], "judge_sha256": judge_sha,
                "judge_rc": result.returncode, **outputs}
    (result_dir / "meta.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print("JUDGE_META " + json.dumps(evidence, sort_keys=True), flush=True)
    sys.stdout.buffer.write(result.stdout)
    sys.stdout.buffer.flush()
    if result.returncode == 0 and result.stdout.splitlines()[-1:] != [b"JUDGE ALL_HOLD"]:
        raise ValueError("judge returned 0 without ALL_HOLD")
    return result.returncode


if sys.argv[1:] == ["preflight"]:
    read_pins()
else:
    mode, sequence = sys.argv[1:]
    sys.exit(judge_response(mode, int(sequence)))
