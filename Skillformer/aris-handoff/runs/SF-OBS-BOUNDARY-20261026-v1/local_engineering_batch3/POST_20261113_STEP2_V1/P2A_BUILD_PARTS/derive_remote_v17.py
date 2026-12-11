"""Derive a4_detached_remote_v17.py from the reviewed 241 remote v16 by exact, asserted replacements
(PACKAGE2_DESIGN_ADDENDUM_V2 sections 2, 3.2, 3.3; design PASS CODEX_REVIEW_ATTEMPT14). Binary I/O, LF kept.
usage: python -I -B derive_remote_v17.py <remote_v16.py> <out remote_v17.py>
"""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_bytes().decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('''- readback collects the same files as v15 (a lost acknowledgement is recovered from the returned receipt).
"""''', '''- readback collects the same files as v15 (a lost acknowledgement is recovered from the returned receipt).
v17 (step-2 profile, package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 2, 3.2, 3.3; design PASS CODEX_REVIEW_ATTEMPT14):
serves only `stage2_batch` with supervisor v16. Differences from v16:
- launch: controls are task_spec.json, optional continuation.json and one policy_<run>.json plus request_<run>.json
  per run (1 to 23 runs, names paired exactly); the watchdog starts `<bundle>/a4_detached_supervisor_v16.py`;
- task-readback (stage 1) returns, per run, only the completion receipt (when present), the per-admission GPU
  observations and child logs, each bound to the supervisor's pins; the other evidence files, the provenance, the
  checkpoint and the recorder snapshot stay on the server as pins (stage 1 never judges gates; design C7);
- new action task-evidence-readback (C7, read-only): for a terminal batch whose result SHA the plan names, returns
  exactly the requested run files, each a path in artifacts v8 RETURNED_PATHS and pinned by the supervisor (size and
  SHA equal), gzip+base64 under its own cap; checkpoints, prefix checkpoints, snapshots and completion.json are never
  returned (D7: snapshot reads need their own approval). It writes nothing, takes no census and changes no state.
Nothing of the diag_rerun roster, time cap or classification is inherited (V10.1 section 2 sharing boundary).
"""''')
swap('import a4_detached_supervisor_v15 as sup\n', 'import a4_detached_supervisor_v16 as sup\n')
swap('''from stabilization_artifacts_v6 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_PROVENANCE_CAP,
                                        FAILURE_RECORD_CAP, HEADS, LOG_PATH, PRODUCTS, PROVENANCE_PATH)''',
     '''from stabilization_artifacts_v8 import (CURVE_CAP, CURVE_PATH, FAILURE_LOG_CAP, FAILURE_PATH, FAILURE_PROVENANCE_CAP,
                                        FAILURE_RECORD_CAP, HEADS, LOG_PATH, PRODUCTS, PROVENANCE_PATH, RETURNED_PATHS,
                                        STEPS_PATH, DIAG_PATH, TRUNCATED_PATH)''')
swap('BATCH = "diag_rerun"\n', 'BATCH = "stage2_batch"\nMAX_RUNS = 23\n')
swap('''BATCH_RUN_FILES = {"training/completion.json": META_CAP,
                   "training/gradient_norm_rescaled.jsonl": 64 << 20, "training/prefix/prefix_curve.json": CURVE_CAP,
                   "training/prefix/failure_record.json": FAILURE_RECORD_CAP,
                   "training/diagnostics/steps.jsonl": RECORDER_CAP, "training/diagnostics/diagnostics.jsonl": RECORDER_CAP,
                   "training/diagnostics/TRUNCATED.json": META_CAP}''',
     '''BATCH_RUN_FILES = {"training/completion.json": META_CAP}  # v17 stage 1: only the receipt; the rest is C7's
EVIDENCE_CAPS = {CURVE_PATH: CURVE_CAP, FAILURE_PATH: FAILURE_RECORD_CAP, LOG_PATH: 64 << 20,
                 PROVENANCE_PATH: PROVENANCE_RAW_CAP, STEPS_PATH: RECORDER_CAP, DIAG_PATH: RECORDER_CAP,
                 TRUNCATED_PATH: META_CAP}  # exactly artifacts v8 RETURNED_PATHS
EVIDENCE_SCHEMA = "skillformer_s2_evidence_readback_v1"''')
swap('''def batch_controls(files):
    names = set(files)
    proc.require("task_spec.json" in names and len(names) == 3
                 and all(n == "task_spec.json" or re.fullmatch(r"(policy|request)_[a-z0-9_]{1,40}\\.json", n)
                         for n in names), "diagnostic batch controls differ")''',
     '''def batch_controls(files):
    names = set(files) - {"task_spec.json", "continuation.json"}
    runs = {re.fullmatch(r"(policy|request)_([a-z0-9_]{1,40})\\.json", n) for n in names}
    proc.require("task_spec.json" in files and None not in runs, "step-2 batch control names differ")
    ids = {m.group(2) for m in runs}
    proc.require(1 <= len(ids) <= MAX_RUNS and names == {"%s_%s.json" % (k, r) for r in ids for k in ("policy", "request")},
                 "step-2 batch controls are not one policy and one request per run")''')
swap('''            full = snapshot(root, rel + "training/provenance.json", PROVENANCE_RAW_CAP, deadline)
            if full is not None:
                files[PROVENANCE_SUMMARY] = gz_artifact(provenance_summary(full))
''', '')
swap('''            expected = {**pins["files"], **pins["gpu_evidence"], **pins["child_logs"]}
            expected.pop("training/checkpoint.pt", None)
            full_pin = expected.pop("training/provenance.json", None)
            returned = {name: {"size_bytes": item["size_bytes"], "sha256": item["sha256"]} for name, item in files.items()
                        if name != PROVENANCE_SUMMARY}
            proc.require(returned == expected, "run evidence differs from the supervisor's pins: " + run_id)
            if full_pin is not None:
                import gzip
                summary = json.loads(gzip.decompress(base64.b64decode(files[PROVENANCE_SUMMARY]["gzip_b64"])))
                proc.require(summary["full_provenance_sha256"] == full_pin["sha256"]
                             and summary["full_provenance_bytes"] == full_pin["size_bytes"],
                             "provenance summary differs from the pinned provenance: " + run_id)
            else:
                proc.require(PROVENANCE_SUMMARY not in files, "unpinned provenance returned: " + run_id)''',
     '''            expected = {**{k: v for k, v in pins["files"].items() if k in BATCH_RUN_FILES}, **pins["gpu_evidence"],
                        **pins["child_logs"]}
            returned = {name: {"size_bytes": item["size_bytes"], "sha256": item["sha256"]} for name, item in files.items()}
            proc.require(returned == expected, "run evidence differs from the supervisor's pins: " + run_id)''')
swap('''    cmd = [base.REMOTE_PYTHON, "-I", "-B", str(bundle / "a4_detached_supervisor_v15.py"),''',
     '''    cmd = [base.REMOTE_PYTHON, "-I", "-B", str(bundle / "a4_detached_supervisor_v16.py"),''')
swap('''def preflight_nonstart(target, deadline):''', '''def evidence_readback(config, deadline):
    """C7 (v17): read-only return of requested, supervisor-pinned RETURNED_PATHS files of a terminal batch."""
    target = config["target"]
    root = base.own_root(target["remote_root"])
    base.plain_directory(root)
    launch_doc, launch_sha = document(root, "launch.json", META_CAP, deadline)
    proc.require(launch_doc is not None and launch_doc["stage"] == BATCH and launch_sha == config["launch_sha256"],
                 "evidence readback: launch identity differs")
    bind(launch_doc, target)
    state, _ = document(root, "state.json", META_CAP, deadline)
    proc.require(state is not None and state["status"] == "COMPLETE", "evidence readback needs a COMPLETE batch state")
    bind(state, target)
    terminal, terminal_sha = document(root, "result.json", config["task_return_bytes"], deadline)
    proc.require(terminal is not None and terminal_sha == state["result_sha256"] == config["terminal_sha256"]
                 and terminal["task"]["status"] == "BATCH_TERMINAL", "evidence readback: terminal result differs")
    pinned = terminal["task"]["details"]["runs"]
    request = config["evidence_files"]
    proc.require(isinstance(request, dict) and request and set(request) <= set(pinned), "evidence request rows differ")
    runs, total = {}, 0
    for run_id, names in sorted(request.items()):
        proc.require(isinstance(names, list) and names and len(set(names)) == len(names)
                     and set(names) <= set(RETURNED_PATHS), "evidence request names a path outside RETURNED_PATHS")
        files = {}
        for name in names:
            pin = pinned[run_id]["files"].get(name)
            proc.require(pin is not None and pin["size_bytes"] <= EVIDENCE_CAPS[name],
                         "requested evidence is not pinned or exceeds its cap: %s %s" % (run_id, name))
            raw = snapshot(root, "runs/" + run_id + "/" + name, EVIDENCE_CAPS[name], deadline)
            proc.require(raw is not None and len(raw) == pin["size_bytes"] and digest(raw) == pin["sha256"],
                         "evidence differs from its pin: %s %s" % (run_id, name))
            files[name] = gz_artifact(raw)
            total += len(files[name]["gzip_b64"])
            proc.require(total <= config["return_bytes"], "evidence exceeds the return cap")
        runs[run_id] = files
    return {"outcome": "EVIDENCE_RETURNED", "evidence_schema": EVIDENCE_SCHEMA, "terminal_sha256": terminal_sha,
            "launch_sha256": launch_sha, "run_evidence": runs}


def preflight_nonstart(target, deadline):''')
swap('''        elif exit_code == 0:
            proc.require(config["action"] == "task-readback", "unsupported detached action")
            response.update(readback(config, deadline))''',
     '''        elif exit_code == 0 and config["action"] == "task-evidence-readback":
            response.update(evidence_readback(config, deadline))
        elif exit_code == 0:
            proc.require(config["action"] == "task-readback", "unsupported detached action")
            response.update(readback(config, deadline))''')
dst.write_bytes(t.encode("utf-8"))
print("derived", dst)
