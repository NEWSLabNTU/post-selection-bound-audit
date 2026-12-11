"""Local WSL rehearsal for deploy_server_v2 with asserted outcomes and durable evidence.

This is a self-test driver, not a server deployment entry. A generated fake SSH
maps the fixed remote work root into a local evidence sandbox. Every invocation
of deploy_server_v2 writes stdout, stderr and its exit code directly to a unique
step directory. Unexpected nonzero codes are propagated, every expected result
is asserted, and evidence is never deleted on failure.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


MAPS = ("nuplan-maps-v1.0.json", "sg-one-north/9.17.1964/map.gpkg",
        "us-ma-boston/9.12.1817/map.gpkg", "us-nv-las-vegas-strip/9.15.1915/map.gpkg",
        "us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg")
FAKE_SSH = r'''#!/usr/bin/env python3
import os, subprocess, sys
if sys.argv[1:] == ["-V"]:
    sys.stderr.write("fake-ssh\n")
    sys.exit(0)
command = sys.argv[-1].replace("/mnt/disk1/thsxw", os.environ["FAKE_ROOT"])
with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as log:
    log.write(command + "\n")
sys.exit(subprocess.call(["/bin/bash", "-c", command], stdin=sys.stdin))
'''


class SelfTestFailure(Exception):
    def __init__(self, message, exit_code=1):
        super().__init__(message)
        self.exit_code = exit_code if type(exit_code) is int and 1 <= exit_code <= 255 else 1


def require(condition, message):
    if not condition:
        raise SelfTestFailure(message)


def sha256_file(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def write_json(path, value):
    Path(path).write_bytes((json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8"))


def run_step(argv, evidence, name, env, timeout):
    """Run one process with output and exit status written directly to a new evidence directory."""
    directory = Path(evidence) / name
    directory.mkdir(parents=False, exist_ok=False)
    write_json(directory / "argv.json", argv)
    code = None
    with open(directory / "stdout.bin", "xb") as stdout, open(directory / "stderr.bin", "xb") as stderr:
        try:
            process = subprocess.run(argv, stdout=stdout, stderr=stderr, env=env, timeout=timeout, check=False)
            code = process.returncode
        except subprocess.TimeoutExpired:
            code = 124
    (directory / "exit_code.txt").write_bytes((str(code) + "\n").encode("ascii"))
    return code, directory


def require_exit(code, expected, step):
    """Assert an expected result; propagate an unexpected child failure code unchanged."""
    if code != expected:
        propagated = code if code != 0 else 1
        raise SelfTestFailure("%s returned %s; expected %s" % (step, code, expected), propagated)


def read_json_output(directory):
    data = (Path(directory) / "stdout.bin").read_bytes()
    require(data, "step produced no JSON output: " + Path(directory).name)
    value = json.loads(data)
    require(isinstance(value, dict), "step JSON output is not an object: " + Path(directory).name)
    return value


def make_maps(base):
    root = Path(base) / "maps"
    report = {"maps": {"metadata": {}, "maps": {}}}
    for relative in MAPS:
        path = root.joinpath(*relative.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        seed = hashlib.sha256(relative.encode("utf-8")).digest()
        path.write_bytes((seed * (8192 // len(seed) + 1))[:8192])
    report["maps"]["metadata"]["sha256"] = sha256_file(root / MAPS[0])
    for relative in MAPS[1:]:
        location, version, _ = relative.split("/")
        report["maps"]["maps"][location] = {"version": version,
                                                "sha256": sha256_file(root / relative)}
    report_path = Path(base) / "map_report.json"
    write_json(report_path, report)
    return root, report_path, sha256_file(report_path)


def command(python, deploy_script, args):
    return [python, "-I", "-B", deploy_script] + list(args)


def run_required(python, deploy_script, args, evidence, name, env, timeout=7200):
    code, directory = run_step(command(python, deploy_script, args), evidence, name, env, timeout)
    require_exit(code, 0, name)
    return read_json_output(directory), directory


def remote_log_lines(path):
    path = Path(path)
    return len(path.read_text(encoding="utf-8").splitlines()) if path.exists() else 0


def rehearse(args, evidence):
    deploy_script = str(Path(args.deploy_script).resolve())
    handoff = str(Path(args.handoff).resolve())
    env_pack = str(Path(args.env_pack).resolve())
    require(Path(deploy_script).is_file(), "deploy script is missing")
    require(Path(handoff).is_dir(), "handoff directory is missing")
    require(Path(env_pack).is_file() and sha256_file(env_pack) == args.env_sha256,
            "environment pack differs from the approved SHA")

    sandbox = Path(evidence) / "sandbox"
    sandbox.mkdir()
    fake_root, empty_home = sandbox / "server_root", sandbox / "empty_home"
    fake_root.mkdir()
    empty_home.mkdir()
    fake_ssh = sandbox / "fake_ssh"
    fake_ssh.write_text(FAKE_SSH, encoding="utf-8", newline="\n")
    fake_ssh.chmod(0o755)
    remote_log = sandbox / "remote.log"
    env = dict(os.environ, FAKE_ROOT=str(fake_root), FAKE_LOG=str(remote_log), HOME=str(empty_home))

    bundle_a = sandbox / "bundle_a"
    first, _ = run_required(args.python, deploy_script,
                            ["bundle", "--handoff", handoff, "--output", str(bundle_a)],
                            evidence, "001_bundle", env)
    require(type(first.get("files")) is int and first["files"] > 0,
            "bundle result has no positive file count")
    require(all(isinstance(first.get(key), str) and len(first[key]) == 64
                for key in ("tar_sha256", "checksums_sha256")), "bundle result SHA fields differ")
    bundle_b = sandbox / "bundle_b"
    second, _ = run_required(args.python, deploy_script,
                             ["bundle", "--handoff", handoff, "--output", str(bundle_b)],
                             evidence, "002_bundle_repeat", env)
    require(first == second, "bundle output is not deterministic")

    maps, report, report_sha = make_maps(sandbox)
    staging = sandbox / "staging"
    staged, _ = run_required(args.python, deploy_script,
                             ["stage", "--env-pack", env_pack, "--env-sha256", args.env_sha256,
                              "--maps", str(maps), "--maps-report", str(report),
                              "--maps-report-sha256", report_sha, "--output", str(staging)],
                             evidence, "003_stage", env)
    scan = staged.get("env_pack_scan", {})
    require(staged.get("staging") == str(staging) and type(scan.get("members")) is int
            and scan["members"] > 0 and type(scan.get("links")) is int and scan["links"] >= 0,
            "stage result differs from the expected environment scan")

    common = ["deploy", "--ssh", str(fake_ssh), "--staging", str(staging),
              "--env-sha256", args.env_sha256, "--maps-report", str(report),
              "--maps-report-sha256", report_sha, "--bundle", str(bundle_a),
              "--bundle-sha256", first["tar_sha256"], "--checksums-sha256", first["checksums_sha256"],
              "--rate", str(args.rate)]
    deployed, _ = run_required(args.python, deploy_script,
                               common + ["--record", str(sandbox / "deploy_record"), "--with-tests"],
                               evidence, "004_deploy_with_tests", env)
    require(deployed.get("tests") == "Ran %d tests; OK; no skips" % args.expected_tests,
            "deployment self-test result does not assert the expected test count and clean OK")
    work = fake_root / "skillformer_obs_boundary_v1"
    require(work.is_dir(), "fake remote work directory is missing")
    require(set(path.name for path in fake_root.iterdir()) == {"skillformer_obs_boundary_v1"},
            "deployment wrote outside the fake work directory")
    require(list(empty_home.iterdir()) == [], "deployment wrote into HOME")
    require(list(work.rglob("*.partial")) == [], "partial files remain after successful deployment")

    code, directory = run_step(command(args.python, deploy_script,
                                        common + ["--record", str(sandbox / "second_record")]),
                               evidence, "005_existing_work_refusal", env, 600)
    require_exit(code, 2, "existing-work refusal")
    require((directory / "stderr.bin").read_bytes().startswith(b"STOPPED:"),
            "existing-work refusal did not produce the expected STOPPED diagnostic")

    bad = list(common)
    bad[bad.index("--bundle-sha256") + 1] = "0" * 64
    before = remote_log_lines(remote_log)
    code, directory = run_step(command(args.python, deploy_script,
                                        bad + ["--record", str(sandbox / "bad_sha_record")]),
                               evidence, "006_bad_sha_refusal", env, 600)
    require_exit(code, 2, "bad-SHA refusal")
    require(remote_log_lines(remote_log) == before, "bad local SHA issued a remote command")
    require((directory / "stderr.bin").read_bytes().startswith(b"STOPPED:"),
            "bad-SHA refusal did not produce the expected STOPPED diagnostic")
    return {"status": "PASS", "bundle": first, "stage": staged, "deploy_tests": deployed["tests"],
            "evidence_preserved": True, "server_connection": False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--deploy-script", required=True)
    parser.add_argument("--handoff", required=True)
    parser.add_argument("--env-pack", required=True)
    parser.add_argument("--env-sha256", required=True)
    parser.add_argument("--evidence", required=True)
    parser.add_argument("--rate", type=float, default=400e6)
    parser.add_argument("--expected-tests", type=int, default=132)
    args = parser.parse_args(argv)
    evidence = Path(args.evidence)
    try:
        evidence.mkdir(parents=False, exist_ok=False)
        result = rehearse(args, evidence)
    except SelfTestFailure as exc:
        if evidence.is_dir():
            write_json(evidence / "SELFTEST_RESULT.json",
                       {"status": "FAIL", "exit_code": exc.exit_code, "error": str(exc),
                        "evidence_preserved": True})
        print("SELFTEST FAILED: %s; evidence preserved at %s" % (exc, evidence), file=sys.stderr)
        return exc.exit_code
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        if evidence.is_dir():
            write_json(evidence / "SELFTEST_RESULT.json",
                       {"status": "ERROR", "exit_code": 1, "error": "%s: %s" % (type(exc).__name__, exc),
                        "evidence_preserved": True})
        print("SELFTEST ERROR: %s: %s; evidence preserved at %s" % (type(exc).__name__, exc, evidence),
              file=sys.stderr)
        return 1
    write_json(evidence / "SELFTEST_RESULT.json", result)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
