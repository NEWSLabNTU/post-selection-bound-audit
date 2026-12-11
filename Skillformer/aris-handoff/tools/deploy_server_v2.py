"""Deploy SkillFormer's own environment, verified maps and reviewed code to its new server work dir (v2).

Bottom line: every remote write is inside WORK (/mnt/disk1/thsxw/skillformer_obs_boundary_v1), which must
not exist at the start; nothing runs with the login environment. Each remote command runs as
  nice -n 19 timeout ... env -i PATH=/usr/bin:/bin HOME=WORK/tmp/home XDG_*=... TMPDIR=WORK/tmp/t
      bash --noprofile --norc -p -c '<fixed command>'
so no conda, venv, user site, PYTHON* variable or home directory of anyone else can be used or written;
Python always runs as the env's own interpreter (-I -B, or -E -s -B for unittest). Heavy steps run
under choom -n 1000 so memory pressure kills our process first. Steps stop at the first failure, no retry:
  bundle     (local) deterministic code bundle of the server test closure + LF checksum list
  stage      (local) copy env pack and maps to an NTFS staging dir, hashing while copying against the
             approved SHAs (maps from the pinned map-verification report); scan env-pack members
  deploy     preflight (load, memory, swap and I/O pressure from PSI, fail closed) -> mkdir -> transfer
             code bundle, maps, env pack (rate-limited, tee into .partial with a one-pass remote SHA that
             must equal the approved SHA before the rename; page cache dropped) -> verify code bundle ->
             pressure re-check -> throttled env unpack + conda-unpack -> versions (CUDA hidden) ->
             pressure re-check -> the synthetic suites (exit 0, exact test count, OK, no skips)
Every command, stdout, stderr, exit code and timing is recorded locally (UTF-8). No private-key path is
used or recorded; ssh uses its default identity. The GPU is never used. A partial WORK is never deleted by
this tool; removing it is a separate user decision (see DEPLOY_PLAN).
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shlex
import subprocess
import sys
import tarfile
import time
from pathlib import Path

HOST = "thsxw@10.4.42.243"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
SAFE = re.compile(r"[A-Za-z0-9._/-]+")
SSH_OPTIONS = ["-F", "none", "-T", "-x", "-o", "BatchMode=yes", "-o", "IdentitiesOnly=yes", "-o",
               "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no", "-o", "ConnectTimeout=15", "-o",
               "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2", "-o", "ForwardAgent=no", "-o",
               "ClearAllForwardings=yes"]
CLEAN_ENV = ("/usr/bin/env -i PATH=/usr/bin:/bin HOME={w}/tmp/home XDG_CACHE_HOME={w}/tmp/home/.cache "
             "XDG_CONFIG_HOME={w}/tmp/home/.config MPLCONFIGDIR={w}/tmp/mpl LANG=C.UTF-8 LC_ALL=C.UTF-8 "
             "TMPDIR={w}/tmp/t").format(w=WORK)
TOOL_FILES = (
    "formal_calibration_run_v1", "formal_calibration_run_v3", "formal_codec_train_v2", "formal_data_boundary_v3",
    "formal_data_boundary_v5", "formal_data_extract_v3", "formal_data_extract_v5", "formal_data_load_v3",
    "formal_data_load_v5", "formal_data_store_v5", "formal_data_supervisor_v3", "formal_k_boundary_v2",
    "formal_k_boundary_v4", "formal_k_math_v2", "formal_k_run_v2", "formal_k_run_v4", "formal_k_select_v2",
    "formal_k_select_v3", "formal_native_model_v2", "formal_nuplan_processor_v3", "formal_nuplan_source_v3",
    "formal_nuplan_sql_v3", "formal_s6_train_v2", "formal_time_grid_v3", "formal_training_boundary_v2",
    "formal_training_boundary_v4", "formal_training_run_v2", "formal_training_run_v4", "test_calibration_fixtures_v1",
    "test_formal_calibration_gate_v1", "test_formal_data_regressions_v3", "test_formal_data_v3",
    "test_formal_k_completion_v2", "test_formal_k_entry_v2", "test_formal_k_math_v2", "test_formal_native_codec_v2",
    "test_formal_nuplan_compat_v3", "test_formal_processor_v3", "test_formal_s6_loop_v2", "test_formal_scaleup_v5",
    "test_formal_time_grid_v3", "test_formal_training_completion_v2", "test_formal_training_gate_v2",
    "test_k_fixtures_v2", "test_training_fixtures_v2")
BUNDLE_FILES = tuple("tools/%s.py" % name for name in TOOL_FILES) + (
    "audit/source-text/current-wayformer-utils.py", "audit/source-text/current-wayformer-wf_dataset.py",
    "audit/source-text/current-wayformer-wayformer.py",
    "audit/source-text/batch1_approved_source/Wayformer/fourier_embedding.py",
    "audit/source-text/batch1_approved_source/Wayformer/state_attention_encoder.py",
    "audit/source-text/batch1_approved_source/Wayformer/wayformer_config.py",
    "audit/source-text/batch1_approved_source/config/wayformer.1.json",
    "audit/source-text/batch1_approved_source/utils/common_utils.py",
    "implementation/s2_observations/interface_observations.py", "config/preregistration.json",
    "idea-stage/docs/research_contract.md",
    "runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json",
    "runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv",
    "runs/SF-OBS-BOUNDARY-20261026-v1/g1/K_INTERPRETATION_USER_DECISION_20261029.json",
    "runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/scan/exports/train_VAE.py")
SUITES = ("test_formal_data_v3", "test_formal_nuplan_compat_v3", "test_formal_processor_v3",
          "test_formal_data_regressions_v3", "test_formal_time_grid_v3", "test_formal_native_codec_v2",
          "test_formal_training_gate_v2", "test_formal_s6_loop_v2", "test_formal_training_completion_v2",
          "test_formal_calibration_gate_v1", "test_formal_k_math_v2", "test_formal_k_entry_v2",
          "test_formal_k_completion_v2", "test_formal_scaleup_v5")
EXPECTED_TESTS = 132
MAP_FILES = ("nuplan-maps-v1.0.json", "sg-one-north/9.17.1964/map.gpkg", "us-ma-boston/9.12.1817/map.gpkg",
             "us-nv-las-vegas-strip/9.15.1915/map.gpkg", "us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg")
LIMITS = {"load1_max": 24.0, "mem_available_kib_min": 8 * 1024 * 1024, "io_some_avg60_max": 10.0,
          "io_full_avg60_max": 5.0}


class Stop(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Stop(message)


def under_work(relative):
    require(SAFE.fullmatch(relative) is not None and ".." not in relative.split("/") and not relative.startswith("/"),
            "unsafe remote path: " + relative)
    return WORK + "/" + relative


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def approved_maps(report_path, report_sha):
    data = Path(report_path).read_bytes()
    require(hashlib.sha256(data).hexdigest() == report_sha, "map verification report differs from the pinned SHA")
    report = json.loads(data)
    maps = {"nuplan-maps-v1.0.json": report["maps"]["metadata"]["sha256"]}
    maps.update({"%s/%s/map.gpkg" % (loc, entry["version"]): entry["sha256"] for loc, entry in report["maps"]["maps"].items()})
    require(set(maps) == set(MAP_FILES), "map files differ from the verified map report")
    return maps


class Remote:
    def __init__(self, ssh, record):
        self.ssh, self.record, self.count = ssh, Path(record), 0

    def run(self, command, seconds, stdin=None, rate=None, approved_sha=None):
        self.count += 1
        wrapped = "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 %d %s /bin/bash --noprofile --norc -p -c %s" % (
            seconds, CLEAN_ENV, shlex.quote(command))
        argv = [self.ssh] + SSH_OPTIONS + [HOST, wrapped]
        name = "%03d" % self.count
        (self.record / (name + ".command.txt")).write_bytes((" ".join(argv[:-1]) + " " + shlex.quote(wrapped) + "\n").encode())
        started, code, process = time.monotonic(), None, None
        try:
            with open(self.record / (name + ".stdout.txt"), "wb") as out, open(self.record / (name + ".stderr.txt"), "wb") as err:
                process = subprocess.Popen(argv, stdin=subprocess.PIPE if stdin else subprocess.DEVNULL, stdout=out, stderr=err)
                if stdin:
                    hasher, sent = hashlib.sha256(), 0
                    with open(stdin, "rb") as source:
                        for chunk in iter(lambda: source.read(1 << 20), b""):
                            process.stdin.write(chunk)
                            hasher.update(chunk)
                            sent += len(chunk)
                            ahead = sent / rate - (time.monotonic() - started)
                            if ahead > 0:
                                time.sleep(ahead)
                    process.stdin.close()
                    require(hasher.hexdigest() == approved_sha, "streamed bytes differ from the approved SHA: " + str(stdin))
                code = process.wait(timeout=seconds + 60)
        except subprocess.TimeoutExpired:
            code = "local_timeout"
            raise Stop("remote step %s exceeded its local timeout" % name)
        finally:
            if process is not None and process.poll() is None:
                process.kill()
                process.wait()
                code = code if code is not None else "killed"
            elapsed = round(time.monotonic() - started, 3)
            (self.record / (name + ".exit.txt")).write_bytes(("exit=%s seconds=%s\n" % (code, elapsed)).encode())
        require(code == 0, "remote step %s failed with %s" % (name, code))
        return (self.record / (name + ".stdout.txt")).read_bytes().decode("utf-8", errors="replace")


def pressure(remote, label):
    out = remote.run("cat /proc/loadavg && grep -E '^(MemAvailable|SwapFree):' /proc/meminfo && cat /proc/pressure/io", 60)
    load1 = float(out.split()[0])
    memory = int(re.search(r"MemAvailable:\s+(\d+)", out).group(1))
    some = re.search(r"some avg10=[0-9.]+ avg60=([0-9.]+)", out)
    full = re.search(r"full avg10=[0-9.]+ avg60=([0-9.]+)", out)
    require(some is not None and full is not None, "I/O pressure (PSI) unavailable; refusing to proceed")
    result = {"at": label, "load1": load1, "mem_available_kib": memory,
              "swap_free_kib": int(re.search(r"SwapFree:\s+(\d+)", out).group(1)),
              "io_some_avg60": float(some.group(1)), "io_full_avg60": float(full.group(1))}
    require(load1 <= LIMITS["load1_max"] and memory >= LIMITS["mem_available_kib_min"]
            and result["io_some_avg60"] <= LIMITS["io_some_avg60_max"] and result["io_full_avg60"] <= LIMITS["io_full_avg60_max"],
            "server busy at %s: %s" % (label, result))
    return result


def transfer(remote, local, relative, approved_sha, rate):
    target = under_work(relative)
    seconds = int(os.path.getsize(local) / rate * 1.5) + 300
    out = remote.run("set -o pipefail; umask 077; mkdir -p %s && test ! -e %s.partial && test ! -e %s && "
                     "tee %s.partial | sha256sum && dd if=%s.partial iflag=nocache count=0 status=none"
                     % (target.rsplit("/", 1)[0], target, target, target, target), seconds,
                     stdin=local, rate=rate, approved_sha=approved_sha)
    require(out.split()[0] == approved_sha, "remote SHA-256 differs for " + relative)
    remote.run("test ! -e %s && mv -n %s.partial %s && test -f %s && test ! -e %s.partial" % (target, target, target, target, target), 60)
    return approved_sha


def build_bundle(handoff, output):
    handoff = Path(handoff)
    entries = []
    for name in sorted(BUNDLE_FILES):
        path = handoff / name
        require(path.is_file() and not path.is_symlink(), "bundle file missing or a link: " + name)
        entries.append(("aris-handoff/" + name, path.read_bytes()))
    sums, buffer = [], io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for relative, data in entries:
            require(SAFE.fullmatch(relative) is not None, "unsafe bundle path: " + relative)
            info = tarfile.TarInfo(relative)
            info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o600, 0, 0, "", ""
            tar.addfile(info, io.BytesIO(data))
            sums.append("%s  %s\n" % (hashlib.sha256(data).hexdigest(), relative))
    output = Path(output)
    output.mkdir(parents=False, exist_ok=False)
    (output / "code_bundle.tar").write_bytes(buffer.getvalue())
    (output / "code_bundle.sha256").write_bytes("".join(sums).encode("ascii"))
    return {"files": len(entries), "tar_sha256": sha256_file(output / "code_bundle.tar"),
            "checksums_sha256": sha256_file(output / "code_bundle.sha256")}


def scan_env_pack(path):
    """Members must be relative, inside the prefix, and plain files, directories or links that stay inside."""
    counts = {"members": 0, "links": 0}
    with tarfile.open(path, "r:gz") as tar:
        for member in tar:
            name = member.name
            require(not name.startswith("/") and ".." not in name.split("/"), "unsafe env member: " + name)
            require(member.isfile() or member.isdir() or member.issym() or member.islnk(), "special env member: " + name)
            if member.issym() or member.islnk():
                target = member.linkname
                joined = os.path.normpath(os.path.join(os.path.dirname(name), target)) if member.issym() else target
                require(not target.startswith("/") and not joined.startswith(".."), "env link escapes the prefix: " + name)
                counts["links"] += 1
            counts["members"] += 1
    return counts


def copy_hashed(source, target, approved_sha):
    hasher = hashlib.sha256()
    Path(target).parent.mkdir(parents=True, exist_ok=True)
    with open(source, "rb") as src, open(target, "xb") as dst:
        for chunk in iter(lambda: src.read(1 << 22), b""):
            dst.write(chunk)
            hasher.update(chunk)
    require(hasher.hexdigest() == approved_sha, "staged copy differs from the approved SHA: " + str(source))


def stage(args):
    output = Path(args.output)
    output.mkdir(parents=False, exist_ok=False)
    maps = approved_maps(args.maps_report, args.maps_report_sha256)
    copy_hashed(args.env_pack, output / "sf_server_cu128.tar.gz", args.env_sha256)
    for relative in MAP_FILES:
        copy_hashed(os.path.join(args.maps, *relative.split("/")), output.joinpath("maps", *relative.split("/")), maps[relative])
    return {"staging": str(output), "env_pack_scan": scan_env_pack(output / "sf_server_cu128.tar.gz")}


def deploy(args):
    staging = Path(args.staging)
    maps = approved_maps(args.maps_report, args.maps_report_sha256)
    bundle = {"code_bundle.tar": args.bundle_sha256, "code_bundle.sha256": args.checksums_sha256}
    inputs = [(Path(args.bundle) / name, "incoming/" + name, sha) for name, sha in bundle.items()]
    inputs += [(staging.joinpath("maps", *r.split("/")), "maps/" + r, maps[r]) for r in MAP_FILES]
    inputs += [(staging / "sf_server_cu128.tar.gz", "incoming/sf_server_cu128.tar.gz", args.env_sha256)]
    for local, _, sha in inputs:
        require(sha256_file(local) == sha, "local input differs from its approved SHA: " + str(local))
    record = Path(args.record)
    record.mkdir(parents=False, exist_ok=False)
    remote = Remote(args.ssh, record)
    summary = {"ssh_version": subprocess.run([args.ssh, "-V"], capture_output=True, text=True).stderr.strip(),
               "pressure": [pressure(remote, "preflight")]}
    remote.run("test ! -e %s && test ! -L %s && test -w %s" % (WORK, WORK, WORK.rsplit("/", 1)[0]), 60)
    remote.run("mkdir %s && cd %s && mkdir incoming env maps code logs tmp tmp/home tmp/home/.cache "
               "tmp/home/.config tmp/mpl tmp/t" % (WORK, WORK), 60)
    summary["transferred_sha256"] = {relative: transfer(remote, str(local), relative, sha, args.rate)
                                     for local, relative, sha in inputs}
    remote.run("cd %s && tar -xf incoming/code_bundle.tar -C code && cd code && sha256sum -c --quiet "
               "../incoming/code_bundle.sha256" % WORK, 600)
    summary["pressure"].append(pressure(remote, "before env unpack"))
    remote.run("cd %s && mkdir env/sf_server_cu128 && /usr/bin/choom -n 1000 -- tar --checkpoint=2000 "
               "--checkpoint-action=sleep=1 -xzf incoming/sf_server_cu128.tar.gz -C env/sf_server_cu128 && "
               "/usr/bin/choom -n 1000 -- env/sf_server_cu128/bin/python -I -B env/sf_server_cu128/bin/conda-unpack"
               % WORK, 5400)
    summary["versions"] = remote.run(
        "cd %s && CUDA_VISIBLE_DEVICES= env/sf_server_cu128/bin/python -I -B -c \"import sys, numpy, torch, pyogrio; "
        "from importlib.metadata import version; print(sys.version.split()[0], numpy.__version__, torch.__version__, "
        "torch.version.cuda, version('nuplan-devkit'), pyogrio.__gdal_version_string__)\"" % WORK, 300).strip()
    if args.with_tests:
        summary["pressure"].append(pressure(remote, "before tests"))
        out = remote.run(
            "cd %s/code/aris-handoff/tools && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "
            "OPENBLAS_NUM_THREADS=1 /usr/bin/choom -n 1000 -- /usr/bin/prlimit --as=21474836480 --nofile=4096 "
            "%s/env/sf_server_cu128/bin/python -E -s -B -m unittest %s 2>&1" % (WORK, WORK, " ".join(SUITES)), 2400)
        lines = [line.strip() for line in out.splitlines()]
        require("Ran %d tests" % EXPECTED_TESTS in " ".join(lines) and "OK" in lines and "skipped" not in out,
                "server tests did not pass cleanly (count, OK line, no skips)")
        summary["tests"] = "Ran %d tests; OK; no skips" % EXPECTED_TESTS
    (record / "SUMMARY.json").write_bytes((json.dumps(summary, indent=2) + "\n").encode())
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="step", required=True)
    b = sub.add_parser("bundle")
    b.add_argument("--handoff", required=True)
    b.add_argument("--output", required=True)
    s = sub.add_parser("stage")
    for name in ("env-pack", "env-sha256", "maps", "maps-report", "maps-report-sha256", "output"):
        s.add_argument("--" + name, required=True)
    d = sub.add_parser("deploy")
    for name in ("ssh", "record", "staging", "env-sha256", "maps-report", "maps-report-sha256", "bundle",
                 "bundle-sha256", "checksums-sha256"):
        d.add_argument("--" + name, required=True)
    d.add_argument("--rate", type=float, default=20e6)
    d.add_argument("--with-tests", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = {"bundle": lambda: build_bundle(args.handoff, args.output), "stage": lambda: stage(args),
                  "deploy": lambda: deploy(args)}[args.step]()
    except (Stop, OSError, ValueError, KeyError, AttributeError, tarfile.TarError) as exc:
        print("STOPPED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
