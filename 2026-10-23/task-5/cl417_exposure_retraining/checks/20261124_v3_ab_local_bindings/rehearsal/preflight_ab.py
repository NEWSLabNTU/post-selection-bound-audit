"""Inspect point-named local source bytes and recorded isolation evidence."""
import base64
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

from observe_ab import read_json

PACK = Path(__file__).resolve().parents[1]
WORKSPACE = PACK.parents[2]
PROGRAMS = ("job_formal_local.py", "entry_launcher.py", "train_entry.py", "entry_stop.py")
MX_START_KEY = "00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def verify_sources():
    pins = json.loads((PACK / "rehearsal/source_pins.json").read_bytes())
    status = {}
    content = {}
    diagnostics = []
    for name, pin in pins.items():
        target = WORKSPACE / pin["path"]
        try:
            if target.resolve(strict=True) != target or not target.is_file():
                raise ValueError("expected a regular file at the bound path")
            data = target.read_bytes()
        except FileNotFoundError:
            status[name] = "PENDING"
            diagnostics.append([name, str(target), None, pin["sha256"], "PENDING"])
            continue
        observed = sha256(data)
        state = "PASS" if observed == pin["sha256"] else "FAIL"
        status[name] = state
        diagnostics.append([name, str(target), observed, pin["sha256"], state])
        if state == "PASS":
            content[name] = data

    if "start" in content:
        start = content["start"]
        body = re.search(rb"(?m)^DEPLOY_WANT=\$\(cat <<'SHA_EOF'\s*\n(.*?)^SHA_EOF\r?$", start, re.S | re.M)
        deploy_pins = dict(line.split()[::-1] for line in body[1].decode().splitlines()) if body else {}
        for program in PROGRAMS:
            expected = pins[program]["sha256"]
            observed = deploy_pins.get(program)
            state = "PASS" if observed == expected else "FAIL"
            diagnostics.append(["deploy_pin", program, observed, expected, state])
    if "start_manifest" in content and "start" in content:
        observed = json.loads(content["start_manifest"]).get(MX_START_KEY)
        expected = sha256(content["start"])
        state = "PASS" if observed == expected else "FAIL"
        diagnostics.append(["start_manifest_pin", MX_START_KEY, observed, expected, state])
    return diagnostics


def within(path, root):
    candidate = PurePosixPath(path)
    return candidate.is_absolute() and ".." not in candidate.parts and root in candidate.parents


def check_isolation(observation, config, pins, check):
    expected = config["shadow"]
    root = PurePosixPath(expected["root"])
    check("A1", "run identity", observation["run_id"], expected["run_id"])
    check("A1", "shadow root", observation["root"], str(root))
    check("A1", "isolation flags", observation["isolation"], {
        "private_pid": True, "private_mount": True, "network_denied": True,
        "production_visible": False, "credential_visible": False,
    })
    check("A1", "cgroup", observation["cgroup"], "/cl417-ab/offline-fixture")
    check("A1", "data origin", observation["data_origin"], expected["data_origin"])
    mounts = observation["mounts"]
    roles = sorted(expected["filesystems"])
    check("A1", "mount roles", sorted(m["role"] for m in mounts), roles)
    for mount in mounts:
        role = mount["role"]
        check("A1", f"{role} mount", [mount["resolved"], mount["mode"]],
              [str(root / role), expected["filesystems"].get(role)])
    invalid_links = [path for path in observation["resolved_fixture_links"]
                     if not within(path, root / "fixtures")]
    check("A1", "links outside fixture root", invalid_links, [])
    check("A1", "fresh entry", observation["fresh"],
          [expected["training_mode"], expected["resume"], expected["initial_checkpoint"]])
    check("A1", "bound source SHA", observation["source_sha"],
          {item: pins[item]["sha256"] for item in PROGRAMS})
    launch = observation["launch_inputs"]
    check("A1", "launch input names", sorted(launch), ["config", "job", "payload"])
    for name, item in launch.items():
        raw = base64.b64decode(item["blob_b64"], validate=True)
        check("A1", f"{name} input SHA", sha256(raw), item["sha256"])
        check("A1", f"{name} input run identity", read_json(raw)["run_id"], expected["run_id"])
