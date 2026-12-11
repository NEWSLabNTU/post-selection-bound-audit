"""End-to-end self-test and rehearsal of deploy_server_v2.py in WSL (command record, not implementation code).

A fake ssh runs the exact remote command string locally after mapping /mnt/disk1/thsxw to a temp root,
with HOME pointing at an empty directory that must stay empty. The REAL env pack is staged, streamed,
unpacked (throttled), conda-unpacked with the env's own python under env -i, version-checked and used to
run the 14 suites. Maps are small fake files with a pinned fake report (the real maps are not read here).
Nothing contacts the server.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

TOOLS = "/mnt/d/Codex/Skillformer/aris-handoff/tools"
HANDOFF = "/mnt/d/Codex/Skillformer/aris-handoff"
PACK = "/home/thsxw/skillformer_envs/dist/sf_server_cu128.tar.gz"
PACK_SHA = "2baa6a57c0567ff85903262ce2c684a9bfab5c47134d8684eac888cfeb84d887"
MAPS = ("nuplan-maps-v1.0.json", "sg-one-north/9.17.1964/map.gpkg", "us-ma-boston/9.12.1817/map.gpkg",
        "us-nv-las-vegas-strip/9.15.1915/map.gpkg", "us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg")
FAKE_SSH = r'''#!/usr/bin/env python3
import os, subprocess, sys
if sys.argv[1:] == ["-V"]:
    sys.stderr.write("fake-ssh\n"); sys.exit(0)
command = sys.argv[-1].replace("/mnt/disk1/thsxw", os.environ["FAKE_ROOT"])
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(command + "\n")
sys.exit(subprocess.call(["/bin/bash", "-c", command], stdin=sys.stdin))
'''


def sha(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def run(args, env):
    result = subprocess.run([sys.executable, "-B", TOOLS + "/deploy_server_v2.py"] + args, capture_output=True, text=True, env=env)
    return result.returncode, result.stdout, result.stderr.strip()[-400:]


def main():
    base = os.path.realpath(tempfile.mkdtemp())
    root, home = base + "/server_root", base + "/empty_home"
    os.makedirs(root)
    os.makedirs(home)
    open(base + "/fake_ssh", "w").write(FAKE_SSH)
    os.chmod(base + "/fake_ssh", 0o755)
    env = dict(os.environ, FAKE_ROOT=root, FAKE_LOG=base + "/remote.log", HOME=home)
    tmp_before = set(os.listdir("/tmp"))
    code, out, err = run(["bundle", "--handoff", HANDOFF, "--output", base + "/bundle"], env)
    bundle = json.loads(out)
    print("bundle:", code, bundle["files"], "files; deterministic:",
          json.loads(run(["bundle", "--handoff", HANDOFF, "--output", base + "/bundle_b"], env)[1])["tar_sha256"] == bundle["tar_sha256"],
          "tar", bundle["tar_sha256"][:16], "sums", bundle["checksums_sha256"][:16])
    report = {"maps": {"metadata": {}, "maps": {}}}
    for relative in MAPS:
        path = base + "/maps/" + relative
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "wb").write(os.urandom(8192))
    report["maps"]["metadata"]["sha256"] = sha(base + "/maps/nuplan-maps-v1.0.json")
    for relative in MAPS[1:]:
        location, version, _ = relative.split("/")
        report["maps"]["maps"][location] = {"version": version, "sha256": sha(base + "/maps/" + relative)}
    json.dump(report, open(base + "/map_report.json", "w"))
    report_sha = sha(base + "/map_report.json")
    code, out, err = run(["stage", "--env-pack", PACK, "--env-sha256", PACK_SHA, "--maps", base + "/maps",
                          "--maps-report", base + "/map_report.json", "--maps-report-sha256", report_sha,
                          "--output", base + "/staging"], env)
    print("stage:", code, err or json.loads(out)["env_pack_scan"])
    common = ["deploy", "--ssh", base + "/fake_ssh", "--staging", base + "/staging", "--env-sha256", PACK_SHA,
              "--maps-report", base + "/map_report.json", "--maps-report-sha256", report_sha, "--bundle", base + "/bundle",
              "--bundle-sha256", bundle["tar_sha256"], "--checksums-sha256", bundle["checksums_sha256"], "--rate", "400e6"]
    code, out, err = run(common + ["--record", base + "/record1", "--with-tests"], env)
    print("deploy+tests:", code, err or json.dumps({k: v for k, v in json.loads(out).items() if k != "transferred_sha256"}))
    work = root + "/skillformer_obs_boundary_v1"
    print("outside WORK under fake parent:", sorted(set(os.listdir(root)) - {"skillformer_obs_boundary_v1"}))
    print("HOME untouched:", os.listdir(home) == [])
    print("new /tmp entries besides the test base:", sorted(set(os.listdir("/tmp")) - tmp_before - {os.path.basename(base)}))
    print("partials left:", subprocess.run(["find", work, "-name", "*.partial"], capture_output=True, text=True).stdout.split())
    print("conda-unpack fixed prefixes:", subprocess.run(["grep", "-rl", "/home/thsxw/skillformer_envs/sf_server_cu128",
                                                         work + "/env/sf_server_cu128/bin"], capture_output=True, text=True).stdout.count("\n"),
          "files in bin still name the build prefix")
    print("second deploy (WORK exists):", run(common + ["--record", base + "/record2"], env)[::2])
    bad = list(common)
    bad[bad.index("--bundle-sha256") + 1] = "0" * 64
    before = sum(1 for _ in open(base + "/remote.log"))
    print("wrong approved bundle SHA:", run(bad + ["--record", base + "/record3"], env)[::2],
          "remote commands issued:", sum(1 for _ in open(base + "/remote.log")) - before)
    subprocess.run(["chmod", "-R", "u+w", base])
    subprocess.run(["rm", "-rf", "--", base])


main()
