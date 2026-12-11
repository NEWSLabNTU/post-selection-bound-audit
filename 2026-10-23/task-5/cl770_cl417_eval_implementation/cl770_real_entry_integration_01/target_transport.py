"""Freeze and recover a strictly scoped CL770 CPU rehearsal using the existing SSH logger."""
import argparse
import base64
import gzip
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
import tarfile

ROOT = Path(__file__).resolve().parent
SITE_ROOT = "/tmp/cl770_cl417_real_entry_integration_01"
PYTHON = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
PYTHON_SHA = "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"
SITE_UID = 1000090
PROBE = "5130_10.4.42.241"
PROBE_META = "c21e39bb0aafa64db73d7f0318c895e7aec0e9ada67296bc323905382d205390"
PROBE_REQUEST = "9cb8479db55db8ea3d992334e2f3ccec2c3b8073bfbb4a6d3d8834fd9dd6d470"
ORIGINAL_BINDING = "6f6757d20b2f36d136d01e0d51cb5865a707e2a0c29bdaeeec80cb7b7d98f5f3"
TRANSFER_LIMIT = 48 * 1024**2
FORENSICS_LIMIT = 512 * 1024**2

CASES = [
    ("pass", {"append": True}, "available", "generated native joint A1/A2, both pairs, then three metrics and four SE supports"),
    ("wait", {"append": True}, "waiting_start", "first pair fixed and second pair honestly waiting"),
    ("repeat_fail", {"append": True}, "unavailable", "second M_Y follows native strict threshold-failure path"),
    ("no_support", {"append": True}, "unavailable", "native CL100 has exactly one paired vehicle-day"),
    ("mixed", {"status": "integrity_stop"}, None, "a lawful second M_X fail and second M_Y mask-integrity incident"),
    ("first_fail", {"status": "pending"}, None, "first M_X threshold failure cannot publish a trigger"),
    ("scene_digest", {"status": "integrity_stop"}, None, "A1 scene bytes mismatch"),
    ("ego", {"status": "integrity_stop"}, None, "A1 scene ego differs from cache"),
    ("anchor", {"status": "integrity_stop"}, None, "A1 anchor differs from the admitted ledger/window identity"),
    ("future", {"status": "integrity_stop"}, None, "future mask agrees but a scoring frame is invalid"),
    ("mask_mismatch", {"status": "integrity_stop"}, None, "authority and HDF5 scoring masks differ"),
    ("alias", {"status": "integrity_stop"}, None, "generated scene symlink points outside its case bundle"),
    ("missing_field", {"status": "integrity_stop"}, None, "missing one HDF5 field"),
    ("h5_external", {"status": "integrity_stop"}, None, "an external HDF5 link points to the generated sentinel"),
    ("wrong_purpose", {"status": "integrity_stop"}, None, "A1/A2 admission document names the other purpose"),
    ("wrong_arm", {"status": "integrity_stop"}, None, "A1/A2 admission document names the other native arm"),
    ("missing_b3", {"status": "integrity_stop"}, None, "two generated historical arms instead of the registered three"),
    ("outside", {"status": "integrity_stop"}, None, "absolute H5 path points to generated sentinel outside case root"),
    ("wrong_code", {"status": "integrity_stop"}, None, "candidate implementation pin points to another digest"),
    ("new_registry", {"status": "integrity_stop"}, None, "alternate registry selection at the parent entry"),
    ("live_mode", {"status": "integrity_stop"}, None, "unsupported live request at the parent entry"),
    ("p6_differs", {"status": "integrity_stop"}, None, "P6 baseline edited after its pre-access hash"),
    ("convert", {"status": "integrity_stop"}, None, "converter feature audit fails after score/store, then offline recovery"),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for blob in iter(lambda: stream.read(1024**2), b""):
            h.update(blob)
    return h.hexdigest()


def insist(condition, reason):
    if not condition:
        raise ValueError(reason)


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def create(path, data):
    with path.open("xb") as stream:
        stream.write(data)
    return sha(data)


def observed_environment(raw):
    meta_file = raw / "meta.json"
    out = raw / "stdout.txt"
    err = raw / "stderr.txt"
    meta = read_json(meta_file)
    insist(raw.name == PROBE and file_sha(meta_file) == PROBE_META and meta["rc"] == 0
           and meta["host"] == "10.4.42.241" and meta["request_sha256"] == PROBE_REQUEST
           and file_sha(out) == meta["stdout_sha256"] and file_sha(err) == meta["stderr_sha256"],
           "the historical-environment target probe is not the bound raw receipt")
    lines = out.read_text(encoding="utf-8").splitlines()
    line, = [line.removeprefix("INTERPRETER ") for line in lines if line.startswith("INTERPRETER ")]
    env = json.loads(line)
    insist("host=newslab-server-241" in lines and "account=thsxw" in lines and
           "CL770_ENV_PROBE_DONE" in lines and env["invoked"] == PYTHON and env["sha256"] == PYTHON_SHA,
           "site and interpreter do not match the original B7 path")
    packages = {name: {key: env["packages"][name][key] for key in ("origin", "sha256", "version")}
                for name in ("numpy", "h5py")}
    return {"python": PYTHON, "resolved": env["resolved"], "sha256": PYTHON_SHA, "isolated": 1,
            "dont_write_bytecode": True, "hdf5": env["packages"]["h5py"]["hdf5"], "packages": packages}


def package_members(plan):
    binding = ROOT / "records/input_bindings.json"
    insist(file_sha(binding) == ORIGINAL_BINDING, "reviewed source closure differs")
    record = read_json(binding)
    simple = ("entry.py", "accept_target.py", "fixtures/bundle.py", "fixtures/model_forward.py", "records/input_bindings.json")
    members = {name: ROOT / name for name in simple}
    members["records/acceptance_plan.json"] = plan
    members.update({file.relative_to(ROOT).as_posix(): file for file in sorted((ROOT / "amendment01").glob("*.py"))})
    for rel, item in record["dependency_copies"].items():
        name = "upstream/" + rel
        path = ROOT / name
        insist(file_sha(path) == item["sha256"], "upstream bytes changed " + name)
        members[name] = path
    return members


def build_archive(files):
    buffer = io.BytesIO()
    with gzip.GzipFile(fileobj=buffer, mode="wb", filename="", mtime=0) as compressed:
        with tarfile.open(fileobj=compressed, mode="w", format=tarfile.USTAR_FORMAT) as tar:
            for name, blob in sorted(files.items()):
                info = tarfile.TarInfo(name)
                info.mode, info.size = 0o600, len(blob)
                tar.addfile(info, io.BytesIO(blob))
    return buffer.getvalue()


PROLOGUE = """#!/bin/bash
set -euo pipefail
umask 077
test "$(id -u)" = %d
test "$(hostname -s)" = newslab-server-241
test "$(realpath -e /tmp)" = /tmp
py='%s'
test -x "$py"
read -r exe_sha _ < <(sha256sum "$py")
test "$exe_sha" = '%s'
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 LC_ALL=C
exec /usr/bin/timeout -k 10s %ds /usr/bin/nice -n 10 "$py" -I -B -X utf8 - <<'CL770_REQUEST_PY'
"""

RECEIVE = """
import base64
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import sys
import tarfile
import time

def need(value, reason):
    if not value:
        raise ValueError(reason)

def sha(data):
    return hashlib.sha256(data).hexdigest()

root = Path(SITE_ROOT)
need(root.parent.resolve(strict=True) == root.parent and shutil.disk_usage(root.parent).free >= 2 * 1024**3,
     "canonical temporary parent and at least 2 GiB free required")
try:
    root.mkdir(mode=0o700)
except FileExistsError:
    pass
info = root.lstat()
need(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o700
     and root.resolve(strict=True) == root, "wrong target root identity")
dest = root / RUN
dest.mkdir(mode=0o700)
need(dest.resolve(strict=True) == dest, "unsafe new dedicated directory")
archive = base64.b64decode("".join(ARCHIVE64.split()), validate=True)
need(sha(archive) == ARCHIVE_SHA, "inbound archive SHA differs")
seen = set()
with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as source:
    for member in source:
        name = member.name
        rel = PurePosixPath(name)
        need(name in FILES and name not in seen and member.isfile() and member.size <= 4 * 1024**2
             and rel.as_posix() == name and not rel.is_absolute() and ".." not in rel.parts, "unexpected package member")
        blob = source.extractfile(member).read()
        need(sha(blob) == FILES[name], "inbound member SHA differs: " + name)
        file = dest / name
        file.parent.mkdir(parents=True, exist_ok=True)
        need(file.parent.resolve(strict=True) == file.parent, "unsafe parent in new package")
        with file.open("xb") as stream:
            stream.write(blob)
        seen.add(name)
need(seen == set(FILES), "incomplete inbound file set")
plan = dest / "records/acceptance_plan.json"
print("TARGET_RECEIVED " + json.dumps({"target": str(dest), "archive_sha256": ARCHIVE_SHA,
      "files": len(seen), "plan_sha256": FILES["records/acceptance_plan.json"], "pid": os.getpid(),
      "at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, sort_keys=True), flush=True)
args = [sys.executable, "-I", "-B", "-X", "utf8", str(dest / "accept_target.py"),
        "--plan", str(plan), "--plan-sha", FILES["records/acceptance_plan.json"]]
with (dest / "records/target_harness.stderr.txt").open("xb") as stderr:
    run = subprocess.run(args, cwd=dest, stdin=subprocess.DEVNULL, stderr=stderr, check=False)
print("TARGET_EXIT " + json.dumps({"target": str(dest), "rc": run.returncode,
      "at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, sort_keys=True), flush=True)
sys.exit(run.returncode)
"""

RETURN = """
import base64
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import sys
import tarfile

def need(value, reason):
    if not value:
        raise ValueError(reason)

def sha(data):
    return hashlib.sha256(data).hexdigest()

dest = Path(SITE_ROOT) / RUN
for part in (dest.parent, dest):
    info = part.lstat()
    need(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o700
         and part.resolve(strict=True) == part, "readback directory identity changed")
plan = dest / "records/acceptance_plan.json"
need(plan.is_file() and not plan.is_symlink() and sha(plan.read_bytes()) == PLAN_SHA, "readback plan changed")
records = dest / "records"
root = records / "target_acceptance"
need(root.resolve() == root, "readback scope escaped")
files = [path for path in (records / "target_harness.stderr.txt",) if path.exists()]
aliases = {}
for directory, subdirs, names in os.walk(root, followlinks=False):
    folder = Path(directory)
    need(all(not (folder / name).is_symlink() for name in subdirs), "unexpected directory alias")
    for name in names:
        path = folder / name
        if path.is_symlink():
            target = Path(os.readlink(path))
            need(path.is_relative_to(root / "alias") and target == root / "unadmitted.h5", "unexpected generated link")
            aliases[path.relative_to(records).as_posix()] = target.relative_to(records).as_posix()
        else:
            files.append(path)
members = {}
buffer = io.BytesIO()
total = 0
with gzip.GzipFile(fileobj=buffer, mode="wb", filename="", mtime=0) as compressed:
    with tarfile.open(fileobj=compressed, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for path in sorted(files):
            relative = path.relative_to(records).as_posix()
            info = path.lstat()
            total += info.st_size
            need(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and path.resolve(strict=True) == path
                 and total <= FORENSICS_LIMIT, "wrong evidence file or total exceeds scope")
            blob = path.read_bytes()
            members[relative] = sha(blob)
            row = tarfile.TarInfo(relative)
            row.size, row.mode = len(blob), 0o600
            tar.addfile(row, io.BytesIO(blob))
archive = buffer.getvalue()
need(len(archive) <= TRANSFER_LIMIT, "evidence capsule exceeds authorized transport cap")
head = {"archive_sha256": sha(archive), "archive_size": len(archive), "plan_sha256": PLAN_SHA,
        "files": members, "aliases": aliases, "source": str(dest), "total_file_bytes": total}
out = sys.stdout.buffer
out.write(b"CL770_EVIDENCE_V1 " + json.dumps(head, sort_keys=True).encode() + b"\\n")
out.write(base64.encodebytes(archive))
out.write(b"CL770_EVIDENCE_END\\n")
"""


def script(seconds, assignments, body):
    prefix = PROLOGUE % (SITE_UID, PYTHON, PYTHON_SHA, seconds)
    return (prefix + assignments + body + "\nCL770_REQUEST_PY\n").encode()


def freeze(directory, probe):
    insist(re.fullmatch(r"cpu_20261202_r[0-9]{2}", directory) is not None, "invalid new directory identifier")
    env = observed_environment(probe)
    saved = ROOT / "records" / (directory + "_binding")
    saved.mkdir()
    bound_plan = saved / "acceptance_plan.json"
    members = package_members(bound_plan)
    members.pop("records/acceptance_plan.json")
    source = {name: path.read_bytes() for name, path in members.items()}
    plan = {"dispatch_sha256": "415ac051131f7f416656b47648951b18a6e5ea151d4f1cfde6fddee674219c2a",
            "supplement_sha256": "67fd853e481fa260adc2c304a7f056f9b1dcfac4343a2084ccd380f5a4f556b1",
            "preflight_binding_sha256": ORIGINAL_BINDING,
            "target": {"host": "newslab-server-241", "account": "thsxw", "directory": directory,
                       "interpreter": env, "probe_raw": PROBE, "probe_meta_sha256": PROBE_META,
                       "max_seconds": 500, "per_case_seconds": 75, "gpu": "disabled_cpu_only"},
            "code": {name: sha(value) for name, value in sorted(source.items())},
            "generated_inputs": "Only fixtures/bundle.py creates inputs in new run records. It consumes no source scenes, H5, "
                                "historical slices, model weights or real registry. Model forwards use fixtures/model_forward.py.",
            "checks": {"P1": "target interpreter, actual worker and selected load witnesses",
                       "P2": "CL149, HDF5 and CL100 hierarchy including legitimate lack of vehicle-day support",
                       "P3": "B3 first, A1 in joint gate, spent before HDF5, unchanged native scoring/store and offline recovery",
                       "P4": "first-bit invariance, second terminal states, scope and four descriptive SE supports",
                       "P5": "generated-only namespace and negative open checks with actual audit events",
                       "P6": "P6 stand-in before first writer and after closed child, evidence transfer with exact SHA"},
            "expectation_source": "C01 P1–P6, final Target Environment 01, FIX02; CL100 aggregate, paired_bootstrap and "
                                  "minimum_usability_gate; check_split and CL149 A1/A2; frozen design plus R5 and 01b",
            "cases": [{"case": case, "public": public, "terminal": terminal, "single_change": change}
                      for case, public, terminal, change in CASES]}
    plan_sha = create(bound_plan, json_bytes(plan))
    source["records/acceptance_plan.json"] = bound_plan.read_bytes()
    archive = build_archive(source)
    archive_sha = create(saved / "package.tar.gz", archive)
    bindings = {"SITE_ROOT": SITE_ROOT, "RUN": directory, "ARCHIVE_SHA": archive_sha,
                "FILES": {name: sha(blob) for name, blob in sorted(source.items())},
                "ARCHIVE64": base64.encodebytes(archive).decode("ascii")}
    payload = "".join(f"{key} = {value!r}\n" for key, value in bindings.items())
    ssh = create(saved / "run_241_cpu_once.sh", script(500, payload, RECEIVE))
    bindings = {"SITE_ROOT": SITE_ROOT, "RUN": directory, "PLAN_SHA": plan_sha, "TRANSFER_LIMIT": TRANSFER_LIMIT,
                "FORENSICS_LIMIT": FORENSICS_LIMIT}
    payload = "".join(f"{key} = {value!r}\n" for key, value in bindings.items())
    readback = create(saved / "read_241_cpu_evidence.sh", script(90, payload, RETURN))
    request = {"run_sha256": ssh, "evidence_readback_sha256": readback, "package_sha256": archive_sha,
               "plan_sha256": plan_sha, "input_scope": sorted(source), "target": SITE_ROOT + "/" + directory,
               "admission": "bounded synthetic CPU front ground", "transport_source_sha256": file_sha(Path(__file__))}
    create(saved / "frozen_requests.json", json_bytes(request))
    print(json.dumps({**request, "input_scope": len(source), "sha256": file_sha(saved / "frozen_requests.json")}, sort_keys=True))


def recover(binding, raw):
    requests = read_json(binding / "frozen_requests.json")
    frontier = raw / "stdout.txt"
    meta = read_json(raw / "meta.json")
    insist(meta["rc"] == 0 and meta["host"] == "10.4.42.241"
           and meta["request_sha256"] == requests["evidence_readback_sha256"]
           and file_sha(frontier) == meta["stdout_sha256"] and file_sha(raw / "stderr.txt") == meta["stderr_sha256"],
           "readback SSH envelope differs")
    with frontier.open("rb") as file:
        prefix = b"CL770_EVIDENCE_V1 "
        first = file.readline()
        insist(first.startswith(prefix), "readback evidence header missing")
        head = json.loads(first[len(prefix):])
        remaining = file.read(TRANSFER_LIMIT * 2)
    ending = b"CL770_EVIDENCE_END\n"
    insist(remaining.endswith(ending) and meta["stderr_sha256"] == sha(b""), "evidence transfer was not cleanly closed")
    archive = base64.b64decode(b"".join(remaining[:-len(ending)].split()), validate=True)
    insist(head["source"] == requests["target"] and head["plan_sha256"] == requests["plan_sha256"]
           and len(archive) == head["archive_size"] <= TRANSFER_LIMIT and sha(archive) == head["archive_sha256"],
           "evidence archive or scope differs")
    local = binding / "raw_target"
    local.mkdir()
    if os.name == "nt":
        local = Path("\\\\?\\" + str(local.resolve()))
    seen = {}
    total = 0
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as source:
        for item in source:
            path = PurePosixPath(item.name)
            total += item.size
            insist(item.isfile() and item.name in head["files"] and item.name not in seen and
                   path.as_posix() == item.name and not path.is_absolute() and ".." not in path.parts and
                   "\\" not in item.name and ":" not in item.name and total <= FORENSICS_LIMIT, "unexpected readback member")
            contents = source.extractfile(item).read()
            insist(sha(contents) == head["files"][item.name], "readback member SHA differs")
            destination = local.joinpath(*path.parts)
            destination.parent.mkdir(parents=True, exist_ok=True)
            seen[item.name] = create(destination, contents)
    insist(seen == head["files"] and total == head["total_file_bytes"], "incomplete recovered evidence")
    proof = {"receipt": raw.name, "receipt_meta_sha256": file_sha(raw / "meta.json"), "file_count": len(seen), **head}
    create(binding / "verified_readback.json", json_bytes(proof))
    print(json.dumps({key: proof[key] for key in ("receipt", "receipt_meta_sha256", "file_count", "archive_sha256",
                                                  "archive_size", "total_file_bytes", "source")}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="action", required=True)
    launch = subcommands.add_parser("freeze")
    launch.add_argument("directory")
    launch.add_argument("probe", type=Path)
    collected = subcommands.add_parser("recover")
    collected.add_argument("binding", type=Path)
    collected.add_argument("raw", type=Path)
    args = parser.parse_args()
    if args.action == "freeze":
        freeze(args.directory, args.probe)
    else:
        recover(args.binding, args.raw)
