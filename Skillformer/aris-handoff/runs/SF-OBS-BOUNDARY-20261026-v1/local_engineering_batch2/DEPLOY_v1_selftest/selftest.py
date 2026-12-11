"""Synthetic end-to-end self-test of deploy_server_v1.py in WSL (command record, not implementation code).

A fake ssh runs the exact remote command string locally after mapping /mnt/disk1/thsxw to a temp root.
The env pack is a tiny tar.gz whose bin/python execs the real new env; maps are small fake files with
the verified layout. Nothing contacts the server.
"""
import hashlib
import json
import os
import stat
import subprocess
import sys
import tarfile
import tempfile

TOOLS = "/mnt/d/Codex/Skillformer/aris-handoff/tools"
HANDOFF = "/mnt/d/Codex/Skillformer/aris-handoff"
REAL_PY = "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
MAPS = ("nuplan-maps-v1.0.json", "sg-one-north/9.17.1964/map.gpkg", "us-ma-boston/9.12.1817/map.gpkg",
        "us-nv-las-vegas-strip/9.15.1915/map.gpkg", "us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg")

FAKE_SSH = r'''#!/usr/bin/env python3
import os, subprocess, sys
root = os.environ["FAKE_ROOT"]
command = sys.argv[-1].replace("/mnt/disk1/thsxw", root)
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(command + "\n")
sys.exit(subprocess.call(["/bin/bash", "-c", command], stdin=sys.stdin))
'''


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def run(args, env):
    result = subprocess.run([sys.executable, "-B", TOOLS + "/deploy_server_v1.py"] + args, capture_output=True, text=True, env=env)
    return result.returncode, result.stdout[-1500:], result.stderr[-400:]


def main():
    base = os.path.realpath(tempfile.mkdtemp())
    root = base + "/server_root"
    os.makedirs(root)
    ssh = base + "/fake_ssh"
    open(ssh, "w").write(FAKE_SSH)
    os.chmod(ssh, 0o755)
    env = dict(os.environ, FAKE_ROOT=root, FAKE_LOG=base + "/remote_commands.log")
    # Deterministic bundle, built twice.
    code, out, err = run(["bundle", "--handoff", HANDOFF, "--output", base + "/bundle"], env)
    first = json.loads(out)
    code2, out2, _ = run(["bundle", "--handoff", HANDOFF, "--output", base + "/bundle2"], env)
    print("bundle:", code, first["files"], "files; deterministic:", json.loads(out2)["tar_sha256"] == first["tar_sha256"])
    # Tiny env pack.
    pack_dir = base + "/pack/bin"
    os.makedirs(pack_dir)
    open(pack_dir + "/python", "w").write('#!/bin/sh\nexec %s "$@"\n' % REAL_PY)
    open(pack_dir + "/conda-unpack", "w").write("#!/bin/sh\necho conda-unpack-ok\n")
    for name in ("python", "conda-unpack"):
        os.chmod(pack_dir + "/" + name, 0o755)
    with tarfile.open(base + "/env.tar.gz", "w:gz") as tar:
        tar.add(pack_dir, arcname="bin")
    # Fake maps and a matching map report.
    report = {"maps": {"metadata": {}, "maps": {}}}
    for relative in MAPS:
        path = base + "/maps/" + relative
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "wb").write(os.urandom(4096))
    report["maps"]["metadata"]["sha256"] = sha(base + "/maps/nuplan-maps-v1.0.json")
    for relative in MAPS[1:]:
        location, version, _ = relative.split("/")
        report["maps"]["maps"][location] = {"version": version, "sha256": sha(base + "/maps/" + relative)}
    json.dump(report, open(base + "/map_report.json", "w"))
    common = ["deploy", "--ssh", ssh, "--env-pack", base + "/env.tar.gz", "--env-sha256", sha(base + "/env.tar.gz"),
              "--maps", base + "/maps", "--maps-report", base + "/map_report.json", "--bundle", base + "/bundle",
              "--bundle-sha256", first["tar_sha256"], "--rate", "50e6"]
    code, out, err = run(common + ["--record", base + "/record1", "--with-tests"], env)
    print("deploy+tests:", code, err.strip()[-300:] or out[-600:])
    work = root + "/skillformer_obs_boundary_v1"
    outside = sorted(set(os.listdir(root)) - {"skillformer_obs_boundary_v1"})
    print("writes outside WORK under the fake parent:", outside)
    print("deployed maps:", all(os.path.isfile(work + "/maps/" + r) for r in MAPS),
          "partials left:", [f for f in os.popen("find %s -name '*.partial'" % work).read().split()])
    print("second deploy (WORK exists):", run(common + ["--record", base + "/record2"], env)[::2][:2])
    bad = list(common)
    bad[bad.index("--env-sha256") + 1] = "0" * 64
    commands_before = sum(1 for _ in open(base + "/remote_commands.log"))
    print("wrong approved env SHA:", run(bad + ["--record", base + "/record3"], env)[::2][:2],
          "remote commands issued:", sum(1 for _ in open(base + "/remote_commands.log")) - commands_before)
    subprocess.run(["chmod", "-R", "u+w", base])
    subprocess.run(["rm", "-rf", "--", base])


main()
