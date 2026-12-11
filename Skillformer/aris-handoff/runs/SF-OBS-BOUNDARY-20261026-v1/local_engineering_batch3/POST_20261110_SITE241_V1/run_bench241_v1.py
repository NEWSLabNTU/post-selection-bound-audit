# -*- coding: utf-8 -*-
"""Engineering benchmark on server 241 (test only; never a registered run): run_diag_sanity_v2 with 241 paths.

Derived from POST_20261108_DIAG_BATCH_V1/run_diag_sanity_v2.py by derive_run_bench241_v1.py. Differences:
- host 10.4.42.241 (site241_v1: the reviewed transport's options); root /home/thsxw/skillformer_obs_boundary_v1
  (HDD); env, D0/V0 role stores and codec-1 artifacts copied there from 243 by copy241_v1.sh (same relative layout);
- every 243 path in the raw request, policy and spec (prefix /mnt/disk1/thsxw/skillformer_obs_boundary_v1) is
  rewritten to the 241 root; contents and SHAs are unchanged;
- GPU0 only: CUDA_VISIBLE_DEVICES=<GPU0 UUID>, and a PATH shim `nvidia-smi -i <GPU0 UUID>` so the unchanged
  single-GPU checks see GPU0 only;
- mode `single` (lraw1001 alone) or `pair` (lraw1001 and qout1001); harness server_bench241_v1.py (sampler);
- the pre-check is a 241 read-only probe (site241_v1 probe) with Claude's CLEAR inspection.
---- original v2 notes follow ----
Build and start the server sanity mini-batch once, detached; read its report later (v2). Test only.

v2 (after round 2, where both admitted runs timed out at 900 s while loading D0/V0 under the shared disk load):
- 2 runs (L raw seed 1001, Q output_only seed 1001), each with a longer limit (LIMITS below);
- the harness runs detached (setsid, nohup) at normal priority; the scheduler's children keep their nice 10, as in
  the real batch. `start` uploads and starts it in two SSH connections and returns; `read` reads the report in one
  more connection. A dropped connection therefore cannot end the test;
- the harness is server_diag_sanity_v2.py (2 runs); every other file is unchanged.

The run makes two SSH connections with the reviewed probe tool's fixed host and options. There is no retry, no
cleanup and no reconnect.
1. upload: `mkdir` of a new test root under our own selftests directory (exclusive), then `tar -x` of an in-memory
   tar holding:
   - bundle/: the uploaded closure, the real D0/V0 controls and model sources, and the harness;
   - task/: one spec and four runs' requests and test policies, all with this test root's paths;
   - MANIFEST.sha256.
2. run: `cd` into the test root (exit 97 if that fails), `sha256sum -c`, then the harness under `nice -n 19` and
   `timeout`, with TMPDIR inside the test root. The report is read by its absolute path in the same command.

The requests start from the executed raw request (DEPLOY_DRAFTS_V5/raw/training_request.json), the policies from
its policy (BINDINGS_V3/raw_task_policy.json). They change only:
- identity, stage, training block (variant, 200 updates), diagnostic block and flags;
- limits (RUN_SECONDS, the same 44 MiB output, GPU cap 8,192 MiB);
- output paths, closure SHAs and model-source paths, and the test policy's purpose and expiry.
Data artifacts, codec-1, R03 tools and controls are unchanged: real D0/V0, never B. A read-only probe with a CLEAR
inspection must come first.
usage: python -I -B run_diag_sanity_v2.py start <label> <probe_label>
       python -I -B run_diag_sanity_v2.py read <label>
"""
from __future__ import annotations

import hashlib
import io
import os
import json
import re
import subprocess
import sys
import tarfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "POST_20261108_DIAG_BATCH_V1"  # the sanity files' folder
BATCH3 = HERE.parent
DEPLOY = BATCH3 / "POST_20261108_STABILIZED_DEPLOY_V1"
OLD_BUNDLE = DEPLOY / "DEPLOY_DRAFTS_V5/bundle"
STAB = BATCH3 / "POST_20261108_RAW_STAB_DIAG_V1"
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402,F401
SITE = BATCH3 / "POST_20261110_SITE241_V1"
sys.path.insert(0, str(SITE))
import site241_v1 as site  # noqa: E402

OLD_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
EVO_ROLES = "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data"
ROLE_DIRS = ("/a4_roles_d0_20261106_v1/", "/a4_roles_v0_20261106_v1/")
ROLE_ROOT = {"": site.ROOT, "evo": EVO_ROLES}[os.environ.get("BENCH_ROLES", "")]
BASE = site.ROOT + "/selftests"
REMOTE_PY = site.ROOT + "/env/sf_server_cu128/bin/python"
SHIM = ("#!/bin/sh\nexec /usr/bin/nvidia-smi -i %s \"$@\"\n" % site.GPU0_UUID).encode("ascii")


def rebase(value):
    """Every 243 root path -> the same relative path under the 241 root; nothing else changes."""
    if isinstance(value, dict):
        return {k: rebase(v) for k, v in value.items()}
    if isinstance(value, list):
        return [rebase(v) for v in value]
    if isinstance(value, str) and value.startswith(OLD_ROOT + "/"):
        rel = value[len(OLD_ROOT):]
        if ROLE_ROOT != site.ROOT and rel.startswith(ROLE_DIRS):
            return ROLE_ROOT + rel
        return site.ROOT + rel
    return value
NEW = {"a4_remote_stage_v17.py": HERE, "formal_training_boundary_v15.py": HERE, "formal_training_run_v15.py": HERE,
       "formal_diag_calibration_run_v1.py": HERE, "a4_detached_supervisor_v14.py": HERE,
       "stabilization_artifacts_v6.py": HERE, "server_bench241_v1.py": SITE,
       "formal_native_model_v4.py": STAB, "formal_s6_train_v6.py": STAB, "formal_s6_diag_record_v1.py": STAB}
OLD = ("a4_action_remote_v7.py", "a4_action_wire_v3.py", "a4_detached_process_v3.py", "a4_detached_supervisor_scan_v1.py",
       "formal_a4_calibration_plan_gate_v1.py", "formal_a4_calibration_plan_gate_v4.py",
       "formal_a4_calibration_plan_gate_v6.py", "formal_codec_train_v2.py", "formal_data_boundary_v3.py",
       "formal_data_boundary_v5.py", "formal_data_extract_v3.py", "formal_data_extract_v5.py", "formal_data_load_v3.py",
       "formal_data_load_v5.py", "formal_data_store_v5.py", "formal_data_supervisor_v3.py", "formal_native_model_v2.py",
       "formal_native_model_v3.py", "formal_nuplan_processor_v3.py", "formal_nuplan_source_v3.py",
       "formal_nuplan_sql_v3.py", "formal_prefix_artifacts_v3.py", "formal_s6_train_v2.py", "formal_time_grid_v3.py",
       "model_codec.py", "model_fourier.py", "model_state.py", "model_utils.py", "old_assets.json", "parents.csv",
       "phase_plan.json", "preregistration.json", "research_contract.md", "role_freeze.json")
CONTROLS = {"freeze": "role_freeze.json", "parents": "parents.csv", "contract": "research_contract.md",
            "preregistration": "preregistration.json", "old_assets": "old_assets.json"}
MODELS = {key: "model_" + key + ".py" for key in ("utils", "fourier", "state", "codec")}
ALL_RUNS = (("lraw1001", "L", "raw_waypoint"), ("qout1001", "Q", "output_only_frozen_D"))
MODES = {"single": ALL_RUNS[:1], "pair": ALL_RUNS, "steps": ALL_RUNS[:1], "pair_steps": ALL_RUNS}
MODE_UPDATES = {"single": 200, "pair": 200, "steps": 1920, "pair_steps": 1920}  # steps: a validation every 96 updates, for the step rate
RUNS = ALL_RUNS
RATES = {"B": 3e-4, "L": 1e-4, "Q": 3e-4}
RUN_SECONDS = 3600
BATCH_SECONDS = 2 * RUN_SECONDS + 600
LIMITS = {"seconds": RUN_SECONDS, "output_bytes": 46137344, "gpu_memory_cap_mib": 8192}
DIAG = {"recorder_byte_cap": 320 << 20, "diag_every": 50, "anomaly_norm": 100.0, "anomaly_gap": 10, "snapshot_every": 100}
TRAINING_FILES = ("formal_training_boundary_v15.py", "formal_training_run_v15.py", "formal_native_model_v2.py",
                  "formal_native_model_v3.py", "formal_native_model_v4.py", "formal_codec_train_v2.py",
                  "formal_s6_train_v2.py", "formal_s6_train_v6.py", "formal_s6_diag_record_v1.py",
                  "formal_prefix_artifacts_v3.py")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canon(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def build(label, runs_mode):
    root = BASE + "/bench241_" + label
    bundle, task = root + "/bundle", root + "/task"
    files = {}
    for name in OLD:
        files["bundle/" + name] = (OLD_BUNDLE / name).read_bytes()
    for name, folder in NEW.items():
        files["bundle/" + name] = (folder / name).read_bytes()
    shas = {name.split("/", 1)[1]: sha(raw) for name, raw in files.items()}
    import importlib.util
    spec_mod = importlib.util.spec_from_file_location("_stage17", HERE / "a4_remote_stage_v17.py")
    stage = importlib.util.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(stage)
    module_sha = {name: shas[name] for name in stage.REVIEWED}
    raw_request = rebase(json.loads((DEPLOY / "DEPLOY_DRAFTS_V5/raw/training_request.json").read_bytes()))
    raw_policy = rebase(json.loads((DEPLOY / "BINDINGS_V3/raw_task_policy.json").read_bytes()))
    raw_spec = rebase(json.loads((DEPLOY / "BINDINGS_V3/raw_task_spec.json").read_bytes()))
    files["shim/nvidia-smi"] = SHIM
    expires = (datetime.now(timezone.utc) + timedelta(hours=6)).replace(microsecond=0).isoformat()
    runs, heads = [], {}
    for run_id, variant, head in MODES[runs_mode]:
        output = task + "/runs/%s/training" % run_id
        request = dict(raw_request)
        request.update(
            attempt_id="bench241_%s_%s" % (label, run_id), calibration_stage="diagnostic",
            training={"kind": "s6", "head": head, "q": "full", "seed": 1001, "learning_rate": RATES[variant],
                      "updates": MODE_UPDATES[runs_mode], "device": "cuda:0", "shared_resource_timing": True,
                      "resume": False,
                      "codec_id": "codec-1", "diagnostic_variant": variant, "diagnostic_observation": True},
            diagnostic=dict(DIAG), diagnostic_observation=True, a4_designated=True, limits=dict(LIMITS),
            output_dir=output, training_code_sha256={n: shas[n] for n in TRAINING_FILES},
            calibration_code_sha256={"formal_diag_calibration_run_v1.py": shas["formal_diag_calibration_run_v1.py"]},
            model_sources={k: {"path": bundle + "/" + n, "sha256": shas[n]} for k, n in MODELS.items()})
        request_raw = canon(request)
        policy = json.loads(json.dumps(raw_policy))
        auth = policy["calibration_pilot"]
        auth.update(purpose="A4_stabilization_diagnostic_batch", request_sha256=sha(request_raw), limits=dict(LIMITS),
                    expires_at=expires, training_tool_sha256=request["training_code_sha256"],
                    calibration_tool_sha256=request["calibration_code_sha256"], authorized=True,
                    gpu_startup_queries_and_run_authorized=True)
        policy_raw = canon(policy)
        files["task/request_%s.json" % run_id] = request_raw
        files["task/policy_%s.json" % run_id] = policy_raw
        runs.append({"run_id": run_id, "policy": {"path": task + "/policy_%s.json" % run_id, "sha256": sha(policy_raw)},
                     "request": {"path": task + "/request_%s.json" % run_id, "sha256": sha(request_raw)},
                     "output_dir": output})
        heads[run_id] = head
    spec = {"schema": stage.SPEC_SCHEMA, "status": "READY_FOR_SEPARATE_USER_APPROVAL", "stage": "diag_batch",
            "not_confirmatory": True, "per_task_user_execution_authorized": True, "module_root": bundle,
            "module_sha256": module_sha, "plan": {"path": bundle + "/phase_plan.json", "sha256": shas["phase_plan.json"]},
            "predecessor": raw_spec["predecessor"], "reuse_conditions": raw_spec["reuse_conditions"],
            "shared": {k: {"path": bundle + "/" + n, "sha256": shas[n]} for k, n in CONTROLS.items()},
            "runs": runs, "run_heads": heads, "batch_output_dir": task + "/batch", "max_parallel": 3,
            "poll_seconds": 30, "max_admissions": 5, "a4_reuse_registration": "sanity test only; never A4"}
    spec_raw = canon(spec)
    files["task/task_spec.json"] = spec_raw
    manifest = "".join("%s  %s\n" % (sha(raw), name) for name, raw in sorted(files.items()))
    files["MANIFEST.sha256"] = manifest.encode("ascii")
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for name, raw in sorted(files.items()):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(raw), 0o644, 0
            tar.addfile(info, io.BytesIO(raw))
    return root, stream.getvalue(), sha(spec_raw), {n: sha(r) for n, r in files.items()}


def step(folder, record, name, argv, payload, timeout):
    started = datetime.now(timezone.utc).isoformat()
    try:
        done = subprocess.run(argv, input=payload, capture_output=True, timeout=timeout)
        code, out, err, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, out, err, error = None, exc.stdout or b"", exc.stderr or b"", "timeout"
    (folder / (name + "_stdout.txt")).write_bytes(out)
    (folder / (name + "_stderr.txt")).write_bytes(err)
    record["steps"].append({"name": name, "argv": [str(a) for a in argv], "exit_code": code, "error": error,
                            "payload_sha256": sha(payload) if payload else None, "started_at_utc": started,
                            "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                            "stdout_sha256": sha(out), "stderr_sha256": sha(err)})
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    return code, out


def start(label, probe_label, runs_mode):
    if not (re.fullmatch(r"[a-z0-9]{1,24}", label) and re.fullmatch(r"[A-Za-z0-9_]{1,40}", probe_label)):
        raise SystemExit("labels must be plain names")
    probe = SITE / "SITE241_CALLS" / probe_label
    inspection = json.loads((probe / "INSPECTION.json").read_bytes())
    if inspection.get("verdict") != "CLEAR" or inspection.get("stdout_sha256") != sha((probe / "stdout.txt").read_bytes()):
        raise SystemExit("probe inspection missing, not CLEAR, or for other bytes")
    folder = SITE / "BENCH" / label
    folder.mkdir(parents=True, exist_ok=False)
    root, tar, spec_sha, file_shas = build(label, runs_mode)
    record = {"label": label, "probe": probe_label, "remote_root": root, "role_root": ROLE_ROOT, "connections": "2 to start, 1 to read",
              "retry": False, "cleanup": False, "reconnect": False, "test_only_never_registered": True,
              "data": "real D0/V0, never B", "run_seconds": RUN_SECONDS, "batch_seconds": BATCH_SECONDS,
              "user_approval_verbatim": ["可以，现在241上面跑一个短基准，看看瓶颈在哪里，然后再敲定数据分别放在哪个盘。",
                                         "数据采用服务器之间直传（另一主线也是这样子的）。"],
              "host": site.HOST, "gpu": site.GPU0_UUID, "runs_mode": runs_mode,
              "tar_sha256": sha(tar), "spec_sha256": spec_sha, "files": file_shas, "steps": []}
    (folder / "UPLOADED_FILES.json").write_text(json.dumps(file_shas, indent=1, sort_keys=True), encoding="utf-8")
    upload = "/bin/sh -ec 'mkdir -p %s && mkdir %s && cd %s && tar -xf - && mkdir tmp'" % (BASE, root, root)
    code, _ = step(folder, record, "1_upload", site.argv(upload), tar, 300)
    if code != 0:
        print("UPLOAD_FAILED_NO_RETRY")
        return 2
    run = ("/bin/sh -c 'cd %(r)s || exit 97; sha256sum -c --quiet MANIFEST.sha256 || exit 98; "
           "chmod 755 shim/nvidia-smi; PATH=%(r)s/shim:/usr/bin:/bin CUDA_VISIBLE_DEVICES=%(g)s BENCH_UPDATES=%(u)d "
           "TMPDIR=%(r)s/tmp HOME=%(r)s/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 setsid nohup timeout -k 10 %(t)d "
           "%(py)s -I -B %(r)s/bundle/server_bench241_v1.py main %(r)s/task/task_spec.json %(s)s %(d)d "
           "> %(r)s/task/harness_stdout.txt 2> %(r)s/task/harness_stderr.txt < /dev/null & echo started=$!'"
           % {"r": root, "py": REMOTE_PY, "s": spec_sha, "t": BATCH_SECONDS + 600, "d": BATCH_SECONDS,
              "g": site.GPU0_UUID, "u": MODE_UPDATES[runs_mode]})
    code, out = step(folder, record, "2_start", site.argv(run), None, 120)
    record["status"] = "STARTED" if code == 0 and b"started=" in out else "START_FAILED"
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    print(record["status"], out.decode("utf-8", "replace")[-500:])
    return 0 if record["status"] == "STARTED" else 2


def read(label):
    if not re.fullmatch(r"[a-z0-9]{1,24}", label):
        raise SystemExit("label must be a plain name")
    folder = SITE / "BENCH" / label
    record = json.loads((folder / "METHOD_RECORD.json").read_bytes())
    root = record["remote_root"]
    n = sum(1 for s in record["steps"] if s["name"].startswith("3_read")) + 1
    cmd = ("/bin/sh -c 'cd %(r)s || exit 97; echo ===REPORT; cat task/BENCH_REPORT.json 2>/dev/null; "
           "echo ===SAMPLES; tail -n 400 task/BENCH_SAMPLES.jsonl 2>/dev/null; "
           "echo ===STATE; cat task/batch/batch_state.json 2>/dev/null; echo ===STDERR_TAIL; "
           "tail -c 8000 task/harness_stderr.txt; echo ===FILES; find task/runs -maxdepth 4 -printf \"%%p %%s\n\"'"
           % {"r": root})
    code, out = step(folder, record, "3_read%d" % n, site.argv(cmd), None, 120)
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    print(out.decode("utf-8", "replace")[-20000:])
    return 0 if code == 0 else 2


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "start" and len(sys.argv) == 5 and sys.argv[4] in MODES:
        sys.exit(start(sys.argv[2], sys.argv[3], sys.argv[4]))
    if mode == "read" and len(sys.argv) == 3:
        sys.exit(read(sys.argv[2]))
    raise SystemExit("usage: run_bench241_v1.py start <label> <probe_label> {single|pair} | read <label>")
