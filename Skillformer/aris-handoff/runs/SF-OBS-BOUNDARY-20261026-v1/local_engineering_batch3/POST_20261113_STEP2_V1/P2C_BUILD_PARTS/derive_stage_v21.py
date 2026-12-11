"""Derive a4_remote_stage_v21.py from the frozen a4_remote_stage_v20.py (asserted replacements).
PACKAGE2C_ENF_DESIGN_V3.md section 4 (design PASS CODEX_REVIEW_ATTEMPT26). The closure pins of the two E-nf modules are
computed here from the P2C and P2B files, so re-run this script after any change to them.
usage: python -I -B derive_stage_v21.py <a4_remote_stage_v20.py> <P2B folder> <P2C folder> <out a4_remote_stage_v21.py>
"""
import hashlib
import sys
from pathlib import Path

V20 = "2227e6a26cd8df5e342ed337db43ff2d81096110af297ad51bf242d907c46fe6"
src, p2b, p2c, dst = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V20, "not the frozen stage v20"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


swap('# -*- coding: utf-8 -*-\n"""Authenticated entry for batch E (stage v20',
     '''# -*- coding: utf-8 -*-
"""Stage v21: stage v20 plus the E-nf purpose (package 2c, 2026-11-14; PACKAGE2C_ENF_DESIGN_V3.md section 4, design
PASS CODEX_REVIEW_ATTEMPT26). Derived from the frozen stage v20 (2227e6a2...) by P2C_BUILD_PARTS/derive_stage_v21.py.
Stage v20 stays frozen and in use for batch E; v21 is used only for E-nf. Changes, and nothing else:
- closure: adds formal_enf_eval_v1.py and enf_count_v1.py;
- purpose enf_readonly_eval: exactly one run "enf" at max_parallel 1, no continuation; check_batch_enf / run_scope_enf
  gate it with formal_enf_eval_v1.enf_gate (no training block, no codec-1 check, no recorder, D6 or E-det rule);
  the spec's plan pin equals the request's e_plan pin and its predecessor is null;
  run_one calls supervise_and_accept_enf; a non-zero child exit is OTHER_FAILURE without reading training artifacts;
- E purposes behave exactly as in v20.

v20 text follows.

Authenticated entry for batch E (stage v20''')
anchor = '    "eng_gates_v3.py": "'
i = t.index(anchor)
j = t.index('",\n', i) + 3
assert t.count(anchor) == 1
t = t[:j] + ('    "formal_enf_eval_v1.py": "%s",\n    "enf_count_v1.py": "%s",\n'
             % (sha(p2c / "formal_enf_eval_v1.py"), sha(p2b / "enf_count_v1.py"))) + t[j:]
swap('PURPOSES = (PURPOSE_E,)  # v20: the calibration purpose stays with stage v19\n'
     'PLAN_SCHEMA_OF = {PURPOSE_E: "skillformer_e_plan_v3"}',
     'PURPOSE_ENF = "enf_readonly_eval"  # v21\n'
     'PURPOSES = (PURPOSE_E, PURPOSE_ENF)  # the calibration purpose stays with stage v19\n'
     'PLAN_SCHEMA_OF = {PURPOSE_E: "skillformer_e_plan_v3", PURPOSE_ENF: "skillformer_e_plan_v3"}')
swap('''def run_scope(spec, index):
    """Gate one run of the batch through entry v2; returns (scope, run entry). Never reads arrays or uses the GPU
    (boundary v17's recorder choke point runs inside the gate)."""
''', '''def run_scope_enf(spec, index):
    """v21: gate the single E-nf run through formal_enf_eval_v1.enf_gate (no training block, no codec-1 check)."""
    from formal_a4_calibration_plan_gate_v6 import PREREG_SHA
    from formal_enf_eval_v1 import enf_gate
    from formal_training_boundary_v17 import read_training_controls
    runs = spec["runs"]
    require(isinstance(runs, list) and len(runs) == 1 and index == 0, "an E-nf batch holds exactly one run")
    entry = runs[0]
    require(isinstance(entry, dict) and set(entry) == RUN_KEYS and entry["run_id"] == "enf", "E-nf run entry differs")
    require(isinstance(spec["shared"], dict) and set(spec["shared"]) == SHARED_KEYS, "shared control fields differ")
    controls = dict(spec["shared"], policy=entry["policy"], request=entry["request"])
    entries = {name: (Path(item["path"]), item["sha256"]) for name, item in controls.items()}
    extra = {name: entries.pop(name) for name in ("preregistration", "old_assets")}
    data, hashes = read_training_controls(entries, extra)
    require(hashes["preregistration"] == PREREG_SHA, "preregistration differs")
    scope = enf_gate(data, hashes, Path(entry["output_dir"]))
    require(scope["request"]["attempt_id"].endswith("enf") and scope["request"]["device"] == "cuda:0",
            "E-nf run identity or device differs")
    require(spec["predecessor"] is None and spec["plan"] == scope["request"]["e_plan"],
            "an E-nf spec pins the request's E plan and no codec predecessor")
    return scope, entry


def check_batch_enf(spec):
    """v21: the E-nf batch: one run "enf", max_parallel 1, no continuation; returns the batch info."""
    runs = spec["runs"]
    require(isinstance(runs, list) and len(runs) == 1 and isinstance(runs[0], dict) and runs[0].get("run_id") == "enf"
            and spec.get("max_parallel") == 1 and spec.get("continuation") is None,
            "an E-nf batch is one run 'enf' at max_parallel 1 without continuation")
    require(type(spec.get("poll_seconds")) is int and 30 <= spec["poll_seconds"] <= 600
            and type(spec.get("max_admissions")) is int and 1 <= spec["max_admissions"] <= MAX_ADMISSIONS,
            "scheduler controls differ")
    batch_out = Path(spec["batch_output_dir"])
    require(batch_out.is_absolute(), "batch output directory must be absolute")
    scope, entry = run_scope_enf(spec, 0)
    output = Path(entry["output_dir"])
    require(output.name == "training" and output.parent.name == "enf"
            and batch_out not in output.parents and output not in batch_out.parents,
            "the E-nf output directory must be <run root>/enf/training, apart from the batch directory")
    request, auth = scope["request"], scope["auth"]
    expiry = datetime.fromisoformat(auth["expires_at"])
    require(expiry.tzinfo is not None, "authorization expiry carries no timezone")
    identity = {"kind": "enf", "attempt_id": request["attempt_id"], "training": None, "codec": None,
                "preregistration_sha256": scope["hashes"]["preregistration"], "seconds": request["limits"]["seconds"],
                "expires_at": expiry.isoformat(), "recorder": None, "output_dir": str(output),
                "e_identity": {"kind": "enf", "e_plan_sha256": scope["plan_sha256"]}}
    return {"cap": request["limits"]["gpu_memory_cap_mib"], "purpose": PURPOSE_ENF,
            "plan_sha256": scope["plan_sha256"], "segment": "ENF", "q_lock_sha256": scope["lock_sha256"],
            "edet": None, "identities": {"enf": identity}, "continuation_sha256": None}


def run_scope(spec, index):
    """Gate one run of the batch through entry v2; returns (scope, run entry). Never reads arrays or uses the GPU
    (boundary v17's recorder choke point runs inside the gate)."""
    if spec.get("purpose") == PURPOSE_ENF:  # v21
        return run_scope_enf(spec, index)
''')
swap('''    load_closure(spec)
    import e_roster_v2 as roster
    from formal_training_boundary_v17 import RECORDER_BLOCK
    runs = spec["runs"]''', '''    load_closure(spec)
    if spec["purpose"] == PURPOSE_ENF:  # v21
        return check_batch_enf(spec)
    import e_roster_v2 as roster
    from formal_training_boundary_v17 import RECORDER_BLOCK
    runs = spec["runs"]''')
swap('''        accepted = supervise_and_accept(scope, deadline)''',
     '''        if spec["purpose"] == PURPOSE_ENF:  # v21
            from formal_enf_eval_v1 import supervise_and_accept_enf
            accepted = supervise_and_accept_enf(scope, deadline)
        else:
            accepted = supervise_and_accept(scope, deadline)''')
swap('''    reason. Retry and OOM tiers are not decided here (eng_gates_v2 on the returned evidence)."""
    out = Path(output_dir)''', '''    reason. Retry and OOM tiers are not decided here (eng_gates_v2 on the returned evidence)."""
    if identity.get("kind") == "enf":  # v21: E-nf writes no training artifacts
        return "OTHER_FAILURE", {"record": "ENF", "training_dir_exists": Path(output_dir).exists()}
    out = Path(output_dir)''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
