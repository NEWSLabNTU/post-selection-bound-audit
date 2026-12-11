"""Assemble the reviewed mixed-source archive and exact foreground SSH request files."""
import base64
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
PREP = ROOT.parent / "cl770_recovery_target_prep_01"
FIX = ROOT.parent / "cl770_recovery_environment_fix_01"
OBS = FIX / "records/environment_observations.json"
MANIFEST_NAME = "TARGET_PACKAGE_ENV_FIX_01.sha256"
MANIFEST_PIN = "b24948eafcf92ed1d4d99aa899e83b5b878f9b6a6cdc2bbb634d65a7fe73da41"
LAUNCHER_PIN = "c56e2e052d62bc1761638b22631d48b2491b97dc2d814889d747ae8e8ed0c3bb"
PREVIOUS_MANIFEST_PIN = "1ba8b93c0da00256d79c5a287e2a311758d62c7f8ee4bb9ff72ed74f1618ab31"
OBSERVATION_PIN = "c2e47f0f3527891ce7f3a2dd6fe601425db5504bade500122206d51fd9646a51"
WRAPPER_DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
PYTHON = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10"


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def manifest(raw):
    entries = [row.split("  ") for row in raw.decode("ascii").splitlines()]
    result = {name: wanted for wanted, name in entries}
    check(len(result) == len(entries) == 72, "manifest member count")
    for name in result:
        check(re.fullmatch(r"[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*", name) and ".." not in name.split("/"),
              "unexpected manifest path")
    return result


def put(name, data):
    with (ROOT / name).open("xb") as stream:
        stream.write(data)
    return sha(data)


def archive_bytes(entries, manifest_raw):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, raw in {**entries, MANIFEST_NAME: manifest_raw}.items():
            item = zipfile.ZipInfo(name)
            item.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(item, raw)
    return buffer.getvalue()


def accepted_environment():
    raw = OBS.read_bytes()
    check(sha(raw) == OBSERVATION_PIN, "bound environment observation differs")
    observed = json.loads(raw)
    phases = observed["phases"]
    check(observed["status"] == "pass" and observed["meta"]["n"] == 5209 and len(phases) == 2,
          "environment not accepted for land readback")
    view = phases[1]
    check(view["python"] == PYTHON, "unexpected project interpreter")
    return {"interpreter": {"path": PYTHON, "sha256": view["python_sha256"]},
            "packages": {name: {"source": {"path": item["origin"], "sha256": item["sha256"]},
                                "version": item["distribution_version"]} for name, item in view["packages"].items()}}


def main():
    code = (ROOT / "site_stage1.py").read_text(encoding="utf-8")
    compile(code, "site_stage1.py", "exec")
    raw_manifest = (FIX / MANIFEST_NAME).read_bytes()
    old_manifest = (PREP / "TARGET_PACKAGE.sha256").read_bytes()
    check(sha(raw_manifest) == MANIFEST_PIN and sha(old_manifest) == PREVIOUS_MANIFEST_PIN, "bound manifest differs")
    current, past = manifest(raw_manifest), manifest(old_manifest)
    check(set(current) == set(past) and [name for name in current if current[name] != past[name]] ==
          ["run_generated_target.sh"] and current["run_generated_target.sh"] == LAUNCHER_PIN, "unexpected manifest delta")
    entries = {}
    for name, expected in current.items():
        source = FIX if name == "run_generated_target.sh" else PREP
        path = source / name
        check(path.resolve(strict=True) == path and not path.is_symlink(), "unexpected payload path")
        raw = path.read_bytes()
        got = sha(raw)
        print(f"{name} observed={got} expected={expected}", flush=True)
        check(got == expected, "source member differs")
        entries[name] = raw
    raw_zip = archive_bytes(entries, raw_manifest)
    payload_sha = put("stage1_payload_73.zip", raw_zip)
    package_info = accepted_environment()
    requests = {}
    for role, timeout in (("land", 90), ("healthy", 220), ("fault", 220), ("readback", 110), ("failure", 60)):
        pinlines = ("EXPECTED_ENV = " + repr(package_info) + "\nEXPECTED_MANIFEST = " + repr(MANIFEST_PIN) +
                    "\nEXPECTED_LAUNCHER = " + repr(LAUNCHER_PIN) + "\n")
        if role == "land":
            pinlines += ("EXPECTED_ZIP = " + repr(payload_sha) + "\n"
                         "ZIP_PAYLOAD = " + repr(base64.b64encode(raw_zip).decode("ascii")) + "\n")
        python = PYTHON if role in ("land", "healthy", "fault") else "/usr/bin/python3.10"
        header = ("#!/usr/bin/env bash\n"
                  "nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu "
                  "--format=csv,noheader,nounits || exit 20\n"
                  "set -euo pipefail\n"
                  "export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1\n"
                  f"exec {python} -I -B -X utf8 - {role} <<'CL770_STAGE1_PYTHON'\n")
        embedded = pinlines + code
        compile(embedded, role, "exec")
        request = header + embedded + "\nCL770_STAGE1_PYTHON\n"
        check(not WRAPPER_DENY.search(request) and not re.search(r"\brm\s+", request),
              "request would violate the wrapper restrictions")
        name = f"request_{role}.sh"
        requests[role] = {"filename": name, "sha256": put(name, request.encode("utf-8")), "timeout": timeout,
                          "command": f"python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script {ROOT / name} --timeout {timeout}"}
    result = {"payload": {"name": "stage1_payload_73.zip", "bytes": len(raw_zip), "members": 73, "sha256": payload_sha},
              "source_members": 72, "manifest": {"name": MANIFEST_NAME, "sha256": MANIFEST_PIN}, "requests": requests}
    output = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode("utf-8")
    print("REQUESTS_SHA " + put("records/requests.json", output))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    sys.exit(main())
