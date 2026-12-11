# -*- coding: utf-8 -*-
"""Run the chain's test suites on the laboratory server instead of this machine (test only; v1).

User, 2026-11-09: "不要用本机来跑测试，这样子电脑散热会很大声，吵到我睡觉，测试请全部移步到服务器上面！"
Two SSH connections with the probe tool's fixed host and options; no retry, no cleanup, no reconnect.
1. upload: exclusive `mkdir` of a new directory under our selftests root, then `tar -x` of an in-memory tar that mirrors
   the listed project code with its project-relative layout (tests locate the project root by AGENTS.md, so a marker
   file stands in for it), plus MANIFEST.sha256.
2. run: `sha256sum -c`, then each suite in turn with our own environment's Python at `nice -n 10`, under `timeout`,
   OMP/MKL at 4 threads and TMPDIR inside the test directory. The results are printed on the same connection.
Code only (no data, no credentials: every file is scanned before upload). Never touches another directory, the other
mainline, or any process but the suites' own children. A read-only probe with a CLEAR inspection must come first.
usage: python -I -B run_server_tests_v1.py <label> <probe_label> <suite> [<suite> ...]
       suites: trainer, scheduler, classify, gpuwait, accept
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
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402

REMOTE_BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests"
REMOTE_PY = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python"
BATCH = "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/"
DIRS = ["aris-handoff/tools", BATCH + "POST_20261108_RAW_STAB_DIAG_V1",
        BATCH + "POST_20261108_RAW_STAB_DIAG_V1/REVIEWED_ATTEMPT2_FILES",
        BATCH + "POST_20261108_RAW_STAB_DIAG_V1/REVIEWED_ATTEMPT3_FILES", BATCH + "POST_20261108_DIAG_BATCH_V1",
        BATCH + "POST_20261108_STABILIZED_DEPLOY_V1", BATCH + "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
        BATCH + "POST_20261108_STABILIZED_DEPLOY_V1/BINDINGS_V3",
        BATCH + "POST_20261107_STABILIZATION_V1", BATCH + "POST_20261106_DETACHED_LAUNCH_V1",
        BATCH + "POST_20261109_STEP2_PREP_V1",
        BATCH + "POST_20261106_SHARED_GPU_V1", BATCH + "POST_20261107_RAW_REPLAY_DIAG_V1/RAW_RERUN_V1/bundle"]
SUFFIXES = {".py", ".json", ".csv", ".md"}
# the step-2 preparation folder holds review documents; its tests need only its Python files
DIR_SUFFIXES = {BATCH + "POST_20261109_STEP2_PREP_V1": {".py"}}
SUITES = {
    "trainer": (BATCH + "POST_20261108_RAW_STAB_DIAG_V1", "test_raw_stab_diag_wsl_v1.py", 1800),
    "scheduler": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_stage17_scheduler_wsl_v1.py", 600),
    "classify": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_supervisor14_classify_wsl_v1.py", 300),
    "gpuwait": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_run15_gpu_wait_v1.py", 600),
    "accept": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_accept14_fixes_v1.py", 300),
    "acceptreal": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_accept14_real_complete_v1.py", 600),
    "bench": (BATCH + "POST_20261108_DIAG_BATCH_V1", "bench_d0_access_v1.py", 3000),
    "computeu": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_compute_u_v1.py", 300),
    "computeu2": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_compute_u_v2.py", 300),
    "warmstop3": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_warm_stop_v3.py", 300),
    "warmstop4": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_warm_stop_v4.py", 300),
    "warmstop5": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_warm_stop_v5.py", 300),
    "warmstop6": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_warm_stop_v6.py", 300),
    "warmstop7": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_warm_stop_v7.py", 300),
    "uploadscan": (BATCH + "POST_20261108_DIAG_BATCH_V1", "test_upload_scan_v1.py", 120),
    "estimate": (BATCH + "POST_20261109_STEP2_PREP_V1", "test_estimate_grid_budget_v1.py", 300),
    "estimate2": (BATCH + "POST_20261109_STEP2_PREP_V1", "test_estimate_grid_budget_v2.py", 300),
    "estimate3": (BATCH + "POST_20261109_STEP2_PREP_V1", "test_estimate_grid_budget_v3.py", 300),
    "estimate4": (BATCH + "POST_20261109_STEP2_PREP_V1", "test_estimate_grid_budget_v4.py", 300),
}
FORBIDDEN = re.compile(rb"sk-[A-Za-z0-9_-]{16,}|sk-ant-[A-Za-z0-9_-]{16,}|BEGIN [A-Z ]*PRIVATE KEY")
# Codex review rounds 6 and 7: the strict scan stays. The one known false positive is exempt only as a whole word:
# no key character [A-Za-z0-9_-] may stand directly before the exempt word, and none directly after it. Why this
# is enough: an sk- match is a run of key characters, so it cannot cross the non-key characters on either side of
# an exempt word; it lies either wholly inside that word (the known false positive itself) or wholly outside it,
# where blanking the word leaves it unchanged. A private-key header uses only capitals and spaces, and the word has
# neither, so the two never overlap. The exemption affects the scan only, never the bytes sent.
SCAN_EXEMPT = re.compile(rb"(?<![A-Za-z0-9_-])task-evidence-readback(?![A-Za-z0-9_-])")


def forbidden(raw):
    return FORBIDDEN.search(SCAN_EXEMPT.sub(b" ", raw))
MAX_FILE, MAX_TOTAL = 4 << 20, 96 << 20
LABEL = re.compile(r"^[a-z0-9]{1,24}$")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def build():
    manifest, stream, total = [], io.BytesIO(), 0
    with tarfile.open(fileobj=stream, mode="w", format=tarfile.PAX_FORMAT) as tar:
        def add(name, raw):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(raw), 0o644, 0
            tar.addfile(info, io.BytesIO(raw))
        add("AGENTS.md", b"server test root marker (code only)\n")
        for rel in DIRS:
            for path in sorted((ROOT / rel).iterdir()):
                if (not path.is_file() or path.suffix not in DIR_SUFFIXES.get(rel, SUFFIXES)
                        or path.stat().st_size > MAX_FILE):
                    continue
                raw = path.read_bytes()
                if forbidden(raw):
                    raise SystemExit("credential-like content, not uploading: " + str(path))
                name = rel + "/" + path.name
                add(name, raw)
                manifest.append("%s  %s" % (sha(raw), name))
                total += len(raw)
                if total > MAX_TOTAL:
                    raise SystemExit("upload exceeds the cap")
        add("MANIFEST.sha256", ("\n".join(manifest) + "\n").encode("utf-8"))
    return stream.getvalue(), manifest, total


def step(folder, record, name, argv, payload, timeout):
    started = datetime.now(timezone.utc).isoformat()
    try:
        done = subprocess.run(argv, input=payload, capture_output=True, timeout=timeout)
        code, out, err, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, out, err, error = None, exc.stdout or b"", exc.stderr or b"", "timeout"
    (folder / (name + "_stdout.txt")).write_bytes(out)
    (folder / (name + "_stderr.txt")).write_bytes(err)
    record["steps"].append({"name": name, "exit_code": code, "error": error, "started_at_utc": started,
                            "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                            "payload_sha256": sha(payload) if payload else None, "stdout_sha256": sha(out)})
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    return code, out


def main(label, probe_label, *suites):
    if not (LABEL.match(label) and re.fullmatch(r"[A-Za-z0-9_]{1,40}", probe_label) and suites
            and set(suites) <= set(SUITES)):
        raise SystemExit(__doc__)
    probe = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES" / probe_label
    inspection = json.loads((probe / "INSPECTION.json").read_bytes())
    if inspection.get("verdict") != "CLEAR" or inspection.get("stdout_sha256") != sha((probe / "stdout.txt").read_bytes()):
        raise SystemExit("probe inspection missing, not CLEAR, or for other bytes")
    folder = HERE / "SERVER_TESTS" / label
    folder.mkdir(parents=True, exist_ok=False)
    tar, manifest, total = build()
    remote = REMOTE_BASE + "/tests_" + label
    record = {"label": label, "probe": probe_label, "remote_dir": remote, "suites": list(suites), "files": len(manifest),
              "bytes": total, "tar_sha256": sha(tar), "connections": 2, "retry": False, "cleanup": False,
              "code_only": True, "user_instruction_verbatim": "不要用本机来跑测试，这样子电脑散热会很大声，吵到我睡觉，测试请全部移步到服务器上面！",
              "steps": []}
    (folder / "MANIFEST.sha256").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    upload = "/bin/sh -ec 'mkdir -p %s && mkdir %s && cd %s && tar -xf - && mkdir tmp'" % (REMOTE_BASE, remote, remote)
    code, _ = step(folder, record, "1_upload", transport.ssh_argv(upload), tar, 300)
    if code != 0:
        print("UPLOAD_FAILED_NO_RETRY")
        return 2
    parts = ["cd %s || exit 97" % remote, "sha256sum -c --quiet MANIFEST.sha256 || exit 98"]
    budget = 0
    for suite in suites:
        workdir, script, seconds = SUITES[suite]
        budget += seconds + 30
        parts.append("echo ===SUITE %s; cd %s/%s && TMPDIR=%s/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 nice -n 10 "
                     "timeout -k 10 %d %s -I -B %s > %s/tmp/%s.txt 2>&1; echo exit=$?; tail -c 6000 %s/tmp/%s.txt"
                     % (suite, remote, workdir, remote, seconds, REMOTE_PY, script, remote, suite, remote, suite))
    run = "/bin/sh -c '%s'" % "; ".join(parts)
    code, out = step(folder, record, "2_run", transport.ssh_argv(run), None, budget + 120)
    text = out.decode("utf-8", "replace")
    ok = code == 0 and text.count("exit=0") == len(suites)
    record["status"] = "ALL_PASSED" if ok else "FAILED_OR_INCOMPLETE"
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    print(record["status"])
    print(text[-20000:])
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
