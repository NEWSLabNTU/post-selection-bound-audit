# -*- coding: utf-8 -*-
"""Run the v6 GPU self-test once on the laboratory server (user-approved 2026-11-09: "批准你去服务器测试").

The run makes exactly two SSH connections, with the same fixed host and options as the reviewed probe tool. There
is no retry, no cleanup and no reconnect.
1. upload: `mkdir` of a new, never-existing directory under our project root
   `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests/` (parent created if missing, leaf exclusive). Then
   `tar -x` of an in-memory tar sent on stdin: the mirrored files plus MANIFEST.sha256.
2. run: `sha256sum -c` of the manifest, then the self-test with our own environment's Python under
   `nice -n 19`, `timeout -k 10 1200` and OMP/MKL limited to 4 threads. The report and the stderr tail are printed
   back on the same connection.

What it never touches: no dataset, no other directory, no other user's or mainline's files, processes or
environment, and no signals. A read-only `ps` probe (readonly_server_probe_v2) must be run and inspected first.
Everything is recorded under SERVER_SELFTEST/<label>/.
usage: python -I -B run_server_selftest_v1.py <label> <probe_label>
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())  # D:\Codex\Skillformer
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402  (fixed host, options, executables)

REMOTE_BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests"
REMOTE_PY = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python"
BATCH = "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
FILES = [BATCH + "POST_20261108_RAW_STAB_DIAG_V1/" + n for n in (
    "formal_native_model_v4.py", "formal_s6_train_v6.py", "formal_s6_diag_record_v1.py",
    "test_raw_stab_diag_wsl_v1.py", "server_gpu_selftest_v1.py", "REVIEWED_ATTEMPT2_FILES/formal_s6_train_v6.py")] + [
    BATCH + "POST_20261107_STABILIZATION_V1/formal_native_model_v3.py",
    BATCH + "POST_20261107_STABILIZATION_V1/formal_s6_train_v5.py",
    BATCH + "POST_20261108_STABILIZED_DEPLOY_V1/formal_prefix_artifacts_v3.py",
    "aris-handoff/tools/formal_native_model_v2.py", "aris-handoff/tools/formal_s6_train_v2.py",
    "aris-handoff/tools/formal_data_boundary_v3.py"] + [
    BATCH + "POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_V1/bundle/" + n
    for n in ("model_utils.py", "model_fourier.py", "model_state.py", "model_codec.py")]
LABEL = re.compile(r"^[A-Za-z0-9_]{1,40}$")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def bundle():
    manifest, stream = [], io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w", format=tarfile.PAX_FORMAT) as tar:
        def add(name, raw):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(raw), 0o644, 0
            tar.addfile(info, io.BytesIO(raw))
        add("AGENTS.md", b"server self-test root marker (synthetic data only)\n")
        for rel in FILES:
            raw = (ROOT / rel).read_bytes()
            add(rel, raw)
            manifest.append("%s  %s" % (sha(raw), rel))
        add("MANIFEST.sha256", ("\n".join(manifest) + "\n").encode("utf-8"))
    return stream.getvalue(), manifest


def step(record, name, argv, payload, timeout):
    started = datetime.now(timezone.utc).isoformat()
    try:
        done = subprocess.run(argv, input=payload, capture_output=True, timeout=timeout)
        code, out, err, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, out, err, error = None, exc.stdout or b"", exc.stderr or b"", "timeout"
    folder = record["folder"]
    (folder / (name + "_stdout.txt")).write_bytes(out)
    (folder / (name + "_stderr.txt")).write_bytes(err)
    row = {"name": name, "argv": [str(a) for a in argv], "payload_sha256": sha(payload) if payload else None,
           "exit_code": code, "error": error, "started_at_utc": started,
           "finished_at_utc": datetime.now(timezone.utc).isoformat(),
           "stdout_sha256": sha(out), "stderr_sha256": sha(err)}
    record["steps"].append(row)
    (folder / "METHOD_RECORD.json").write_text(json.dumps({k: v for k, v in record.items() if k != "folder"},
                                                          indent=1, default=str), encoding="utf-8")
    return row, out


def main(label, probe_label):
    if not (LABEL.match(label) and LABEL.match(probe_label)):
        raise SystemExit("labels must be plain names")
    probe = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES" / probe_label
    inspection = json.loads((probe / "INSPECTION.json").read_bytes())
    if inspection.get("verdict") != "CLEAR" or inspection.get("stdout_sha256") != sha((probe / "stdout.txt").read_bytes()):
        raise SystemExit("the probe inspection is missing, not CLEAR, or for other bytes")
    folder = HERE / "SERVER_SELFTEST" / label
    folder.mkdir(parents=True, exist_ok=False)
    tar, manifest = bundle()
    leaf = "raw_stab_diag_" + label
    remote = REMOTE_BASE + "/" + leaf
    record = {"folder": folder, "label": label, "probe": probe_label, "remote_dir": remote, "connections": 2,
              "retry": False, "cleanup": False, "reconnect": False, "synthetic_data_only": True,
              "user_approval_verbatim": "我刚才不是说了本机的测试不代表在服务器上就有效吗？我的意思是批准你去服务器测试",
              "files": manifest, "tar_sha256": sha(tar), "steps": []}
    upload = "/bin/sh -ec 'mkdir -p %s && mkdir %s && cd %s && tar -xf -'" % (REMOTE_BASE, remote, remote)
    row, _ = step(record, "1_upload", transport.ssh_argv(upload), tar, 180)
    if row["exit_code"] != 0:
        print(json.dumps({"status": "UPLOAD_FAILED_NO_RETRY", "row": row}, indent=1))
        return 2
    workdir = remote + "/" + BATCH + "POST_20261108_RAW_STAB_DIAG_V1"
    run = ("/bin/sh -c 'cd %s && sha256sum -c --quiet MANIFEST.sha256 && cd %s && "
           "OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 nice -n 19 timeout -k 10 1200 %s -I -B server_gpu_selftest_v1.py "
           "SERVER_REPORT.json > selftest_stdout.txt 2> selftest_stderr.txt; echo exit=$?; "
           "echo ===REPORT; cat SERVER_REPORT.json 2>/dev/null; echo ===STDERR_TAIL; tail -c 12000 selftest_stderr.txt'"
           % (remote, workdir, REMOTE_PY))
    row, out = step(record, "2_run", transport.ssh_argv(run), None, 1500)
    text = out.decode("utf-8", "replace")
    status = "COMPLETED" if row["exit_code"] == 0 and "exit=0" in text else "SELFTEST_FAILED_OR_INCOMPLETE"
    record["status"] = status
    (folder / "METHOD_RECORD.json").write_text(json.dumps({k: v for k, v in record.items() if k != "folder"},
                                                          indent=1, default=str), encoding="utf-8")
    print(json.dumps({"status": status, "remote_dir": remote}, indent=1))
    print(text[-6000:])
    return 0 if status == "COMPLETED" else 2


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
