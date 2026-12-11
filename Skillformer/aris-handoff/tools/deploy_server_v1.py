"""Deploy SkillFormer's own environment, verified maps and reviewed code to its new server work dir.

Every remote write is inside WORK (/mnt/disk1/thsxw/skillformer_obs_boundary_v1), which must not exist at
the start. Remote commands are fixed strings built only from validated paths under WORK and run under
`nice -n 19 timeout ... bash --noprofile --norc -p -c`. Steps run in order and stop at the first failure,
without retry:
  preflight  load, memory and I/O pressure must be low; WORK must not exist; its parent must be writable
  mkdir      WORK and its subdirectories
  transfer   env pack, maps (metadata + four GPKG) and the code bundle; each is streamed at <= --rate bytes/s
             into <name>.partial (noclobber), its remote SHA-256 must equal the local one, then it is renamed
  unpack     env pack into WORK/env/sf_server_cu128 plus conda-unpack; code bundle into WORK/code, checked
             with sha256sum -c against the bundle's own checksum list
  verify     interpreter and package versions, CPU only (CUDA hidden)
  test       the synthetic suites under prlimit/timeout with TMPDIR inside WORK; no real data
`bundle` builds the deterministic code bundle locally. Every command, stdout, stderr, exit code and timing
is recorded in a new local record directory. No private-key path is used or recorded: ssh uses its default
identity. Nothing touches the other mainline's tree, environment, conda or dataset, and the GPU is not used.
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
BUNDLE_GLOBS = ("tools/*.py", "audit/source-text/**/*", "implementation/s2_observations/*.py")
BUNDLE_FILES = ("config/preregistration.json", "idea-stage/docs/research_contract.md",
                "runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json",
                "runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv",
                "runs/SF-OBS-BOUNDARY-20261026-v1/g1/K_INTERPRETATION_USER_DECISION_20261029.json",
                "runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run02/scan/exports/train_VAE.py")
SUITES = ("test_formal_data_v3", "test_formal_nuplan_compat_v3", "test_formal_processor_v3",
          "test_formal_data_regressions_v3", "test_formal_time_grid_v3", "test_formal_native_codec_v2",
          "test_formal_training_gate_v2", "test_formal_s6_loop_v2", "test_formal_training_completion_v2",
          "test_formal_calibration_gate_v1", "test_formal_k_math_v2", "test_formal_k_entry_v2",
          "test_formal_k_completion_v2", "test_formal_scaleup_v5")
MAP_FILES = ("nuplan-maps-v1.0.json", "sg-one-north/9.17.1964/map.gpkg", "us-ma-boston/9.12.1817/map.gpkg",
             "us-nv-las-vegas-strip/9.15.1915/map.gpkg", "us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg")
LIMITS = {"load1_max": 24.0, "io_some_avg10_max": 30.0, "mem_available_kib_min": 8 * 1024 * 1024}


class Stop(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Stop(message)


def under_work(relative):
    require(SAFE.fullmatch(relative) and ".." not in relative.split("/") and not relative.startswith("/"),
            "unsafe remote path: " + relative)
    return WORK + "/" + relative


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


class Remote:
    def __init__(self, ssh, record):
        self.ssh, self.record, self.count = ssh, Path(record), 0

    def run(self, command, seconds, stdin=None, rate=None, local_sha=None):
        self.count += 1
        wrapped = ("/usr/bin/nice -n 19 /usr/bin/timeout -k 5 %d /usr/bin/env -u BASH_ENV -u LD_PRELOAD "
                   "-u LD_LIBRARY_PATH /bin/bash --noprofile --norc -p -c %s" % (seconds, shlex.quote(command)))
        argv = [self.ssh] + SSH_OPTIONS + [HOST, wrapped]
        name = "%03d" % self.count
        (self.record / (name + ".command.txt")).write_text(" ".join(argv[:-1]) + " " + shlex.quote(wrapped) + "\n")
        started = time.monotonic()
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
                require(hasher.hexdigest() == local_sha, "local file changed while it was sent: " + str(stdin))
            try:
                code = process.wait(timeout=seconds + 60)
            except subprocess.TimeoutExpired:
                process.kill()
                code = "local_timeout"
        elapsed = round(time.monotonic() - started, 3)
        (self.record / (name + ".exit.txt")).write_text("exit=%s seconds=%s\n" % (code, elapsed))
        require(code == 0, "remote step %s failed with %s" % (name, code))
        return (self.record / (name + ".stdout.txt")).read_text()


def preflight(remote):
    parent = WORK.rsplit("/", 1)[0]
    out = remote.run("test ! -e %s && test ! -L %s && test -w %s && cat /proc/loadavg && "
                     "grep -E '^MemAvailable:' /proc/meminfo && (cat /proc/pressure/io || echo psi=unavailable)"
                     % (WORK, WORK, parent), 60)
    load1 = float(out.split()[0])
    memory = int(re.search(r"MemAvailable:\s+(\d+)", out).group(1))
    psi = re.search(r"some avg10=([0-9.]+)", out)
    require(load1 <= LIMITS["load1_max"], "server load too high: %s" % load1)
    require(memory >= LIMITS["mem_available_kib_min"], "server memory too low: %s KiB" % memory)
    require(psi is None or float(psi.group(1)) <= LIMITS["io_some_avg10_max"], "server I/O pressure too high")
    return {"load1": load1, "mem_available_kib": memory, "io_some_avg10": float(psi.group(1)) if psi else None}


def transfer(remote, local, relative, rate):
    target = under_work(relative)
    local_sha = sha256_file(local)
    directory = target.rsplit("/", 1)[0]
    remote.run("set -C; umask 077; mkdir -p %s && cat > %s.partial" % (directory, target), 7200,
               stdin=local, rate=rate, local_sha=local_sha)
    out = remote.run("sha256sum %s.partial" % target, 1800)
    require(out.split()[0] == local_sha, "remote SHA-256 differs for " + relative)
    remote.run("test ! -e %s && mv -n %s.partial %s && test -f %s" % (target, target, target, target), 60)
    return local_sha


def build_bundle(handoff, output):
    handoff = Path(handoff)
    files = sorted({p for g in BUNDLE_GLOBS for p in handoff.glob(g) if p.is_file() and "__pycache__" not in p.parts}
                   | {handoff / name for name in BUNDLE_FILES})
    require(all(path.is_file() and not path.is_symlink() for path in files), "bundle file missing or a link")
    sums, buffer = [], io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for path in files:
            relative = "aris-handoff/" + path.relative_to(handoff).as_posix()
            require(SAFE.fullmatch(relative) is not None, "unsafe bundle path: " + relative)
            data = path.read_bytes()
            info = tarfile.TarInfo(relative)
            info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o600, 0, 0, "", ""
            tar.addfile(info, io.BytesIO(data))
            sums.append("%s  %s\n" % (hashlib.sha256(data).hexdigest(), relative))
    output = Path(output)
    output.mkdir(parents=False, exist_ok=False)
    (output / "code_bundle.tar").write_bytes(buffer.getvalue())
    (output / "code_bundle.sha256").write_text("".join(sums))
    return {"files": len(files), "tar_sha256": sha256_file(output / "code_bundle.tar"),
            "checksums_sha256": sha256_file(output / "code_bundle.sha256")}


def deploy(args):
    # Every local input is checked against its approved hash before anything is sent.
    require(sha256_file(args.env_pack) == args.env_sha256, "env pack SHA differs from the approved one")
    require(sha256_file(os.path.join(args.bundle, "code_bundle.tar")) == args.bundle_sha256,
            "code bundle SHA differs from the approved one")
    report = json.loads(Path(args.maps_report).read_bytes())
    approved_maps = {"nuplan-maps-v1.0.json": report["maps"]["metadata"]["sha256"]}
    approved_maps.update({"%s/%s/map.gpkg" % (location, entry["version"]): entry["sha256"]
                          for location, entry in report["maps"]["maps"].items()})
    require(set(approved_maps) == set(MAP_FILES), "map files differ from the verified map report")
    for relative in MAP_FILES:
        require(sha256_file(os.path.join(args.maps, *relative.split("/"))) == approved_maps[relative],
                "local map differs from the verified map report: " + relative)
    record = Path(args.record)
    record.mkdir(parents=False, exist_ok=False)
    remote = Remote(args.ssh, record)
    summary = {"preflight": preflight(remote)}
    remote.run("mkdir %s && cd %s && mkdir incoming env maps code tmp logs" % (WORK, WORK), 60)
    sent = {"incoming/sf_server_cu128.tar.gz": transfer(remote, args.env_pack, "incoming/sf_server_cu128.tar.gz", args.rate)}
    for relative in MAP_FILES:
        sent["maps/" + relative] = transfer(remote, os.path.join(args.maps, *relative.split("/")), "maps/" + relative, args.rate)
    for name in ("code_bundle.tar", "code_bundle.sha256"):
        sent["incoming/" + name] = transfer(remote, os.path.join(args.bundle, name), "incoming/" + name, args.rate)
    require(sent["incoming/sf_server_cu128.tar.gz"] == args.env_sha256 and sent["incoming/code_bundle.tar"] == args.bundle_sha256
            and all(sent["maps/" + r] == approved_maps[r] for r in MAP_FILES), "a transferred file differs from its approved SHA")
    summary["transferred_sha256"] = sent
    remote.run("cd %s && mkdir env/sf_server_cu128 && tar -xzf incoming/sf_server_cu128.tar.gz -C env/sf_server_cu128 "
               "&& env/sf_server_cu128/bin/conda-unpack" % WORK, 3600)
    remote.run("cd %s && tar -xf incoming/code_bundle.tar -C code && cd code && sha256sum -c --quiet "
               "../incoming/code_bundle.sha256" % WORK, 600)
    summary["versions"] = remote.run(
        "cd %s && CUDA_VISIBLE_DEVICES= env/sf_server_cu128/bin/python -I -B -c \"import sys, numpy, torch, pyogrio, "
        "geopandas, shapely; from importlib.metadata import version; print(sys.version.split()[0], numpy.__version__, "
        "torch.__version__, torch.version.cuda, version('nuplan-devkit'), pyogrio.__gdal_version_string__)\"" % WORK, 300).strip()
    if args.with_tests:
        out = remote.run(
            "cd %s/code/aris-handoff/tools && mkdir %s/tmp/tests && env OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "
            "OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR=%s/tmp/tests PYTHONDONTWRITEBYTECODE=1 "
            "/usr/bin/prlimit --as=21474836480 --nofile=4096 %s/env/sf_server_cu128/bin/python -B -m unittest %s 2>&1 "
            "| tail -n 5" % (WORK, WORK, WORK, WORK, " ".join(SUITES)), 2400)
        require("OK" in out and "FAILED" not in out, "server tests did not pass")
        summary["tests_tail"] = out.strip()
    (record / "SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="step", required=True)
    b = sub.add_parser("bundle")
    b.add_argument("--handoff", required=True)
    b.add_argument("--output", required=True)
    d = sub.add_parser("deploy")
    for name in ("ssh", "record", "env-pack", "env-sha256", "maps", "maps-report", "bundle", "bundle-sha256"):
        d.add_argument("--" + name, required=True)
    d.add_argument("--rate", type=float, default=40e6)
    d.add_argument("--with-tests", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = build_bundle(args.handoff, args.output) if args.step == "bundle" else deploy(args)
    except (Stop, OSError, ValueError, KeyError, AttributeError) as exc:
        print("STOPPED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
