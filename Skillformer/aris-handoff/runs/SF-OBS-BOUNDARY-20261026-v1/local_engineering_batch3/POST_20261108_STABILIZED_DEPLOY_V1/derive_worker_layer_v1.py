"""Derive boundary v10, run v10 and calibration run v9 from the reviewed v9/v9/v8 sources.

Every replacement asserts it matches exactly once. The registered stabilization rule text
is read from the in-force preregistration (SHA pinned) and embedded as a Python literal.
"""
import hashlib
import json
import pprint
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "POST_20261107_RAW_REPLAY_DIAG_V1"
PREREG = HERE.parents[3] / "config" / "preregistration.json"
PREREG_SHA = "0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524"
KEYS = ("initialization", "nonfinite_step_handling", "updates_U", "validation")


def rep(text, old, new):
    assert text.count(old) == 1, ("expected one match", old[:90], text.count(old))
    return text.replace(old, new)


raw = PREREG.read_bytes()
assert hashlib.sha256(raw).hexdigest() == PREREG_SHA, "in-force preregistration differs"
decision = json.loads(raw)["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]
rules = {key: decision[key] for key in KEYS}
literal = pprint.pformat(rules, width=100, sort_dicts=True)

# ---- boundary v10 ----
b = (SRC / "formal_training_boundary_v9.py").read_text(encoding="utf-8")
b = rep(b, '"""R06 standard-library gate for the prospective nonfinite amendment.',
        '"""R06 standard-library gate for the registered stabilization amendment (v10).\n\n'
        'v10: exact check of the four registered stabilization keys (initialization, stable FP64\n'
        'norm fallback, prefix validation, prefix-based U); native model v3, trainer v5 and prefix\n'
        'persistence join the reviewed training closure; S6 jobs need an explicit prefix storage cap.')
b = rep(b, '''TRAINING_FILES = ("formal_training_boundary_v9.py", "formal_training_run_v9.py",
                  "formal_native_model_v2.py", "formal_codec_train_v2.py", "formal_s6_train_v2.py",
                  "formal_s6_train_v4.py")''',
        '''TRAINING_FILES = ("formal_training_boundary_v10.py", "formal_training_run_v10.py",
                  "formal_native_model_v2.py", "formal_native_model_v3.py", "formal_codec_train_v2.py",
                  "formal_s6_train_v2.py", "formal_s6_train_v5.py", "formal_prefix_artifacts_v1.py")''')
start = b.index("NONFINITE_RULE = {")
end = b.index("}\n", start) + 2
b = b[:start] + "STABILIZATION_RULES = " + literal + "\n" + b[end:]
b = rep(b, '''def require_nonfinite_alignment(prereg):
    train = prereg["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]
    require(train.get("nonfinite_step_handling") == NONFINITE_RULE,
            "exact nonfinite amendment is not registered")''',
        '''def require_stabilization_rules(prereg):
    train = prereg["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]
    require(all(train.get(key) == value for key, value in STABILIZATION_RULES.items()),
            "exact stabilization amendment is not registered")''')
b = rep(b, "    require_nonfinite_alignment(prereg)\n", "    require_stabilization_rules(prereg)\n")
# ---- run v10 ----
r = (SRC / "formal_training_run_v9.py").read_text(encoding="utf-8")
r = rep(r, '"""R06 authenticated codec-1 / formal S6 command entry; no real run authorized.',
        '"""R06 authenticated codec-1 / formal S6 command entry; no real run authorized.\n'
        'v10: trainer v5 with mandatory rescale log, per-validation prefix persistence and failure\n'
        'record (training/prefix/), all inside the task output root; prefix files have their own cap.')
r = rep(r, '''from formal_training_boundary_v9 import (read_training_controls, formal_gate, load_codec_checkpoint,
                                         check_budget, require_nonfinite_alignment)''',
        '''from formal_training_boundary_v10 import (read_training_controls, formal_gate, load_codec_checkpoint,
                                          check_budget, require_stabilization_rules)''')
r = rep(r, "    require_nonfinite_alignment(scope[\"prereg\"])\n", "    require_stabilization_rules(scope[\"prereg\"])\n")
r = rep(r, "    from formal_s6_train_v4 import train_s6\n",
        "    from formal_s6_train_v5 import train_s6\n    from formal_prefix_artifacts_v1 import PrefixWriter, read_prefix\n")
old_block = r[r.index('    zeroed_path = output / "gradient_norm_zeroed.jsonl"'):r.index("    check()\n    for rows, _ in datasets.values():")]
new_block = '''    log_path = output / "gradient_norm_rescaled.jsonl"
    log_state = {"bytes": 0, "count": 0}

    def record_rescaled(event):
        raw = canonical(event)
        check()
        require(log_state["bytes"] + len(raw) <= request["limits"]["output_bytes"],
                "training output budget exceeded")
        with log_path.open("xb" if log_state["count"] == 0 else "ab") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        log_state["bytes"] += len(raw)
        log_state["count"] += 1

    prefix_pin = None
    if spec["kind"] == "codec-1":
        state, result = train_codec(ns, d0_targets, v0_targets, spec["epochs"], device, check)
    else:
        output.mkdir(parents=True, exist_ok=False)
        identity = {"attempt_id": request["attempt_id"], "head": spec["head"], "q": spec["q"],
                    "seed": spec["seed"], "learning_rate": spec["learning_rate"], "updates": spec["updates"],
                    "interval": spec["updates"] // 20, "preregistration_sha256": scope["hashes"]["preregistration"],
                    "codec_sha256": None if codec is None else request["codec"]["sha256"]}
        prefix_root = output / "prefix"
        # Server-side only, never returned: two checkpoints during a replacement plus curve and record.
        prefix_cap = 2 * request["limits"]["output_bytes"] + (1 << 20)
        writer = PrefixWriter(prefix_root, identity, request["limits"]["output_bytes"])

        def on_validation(summary, best_state):
            check()
            writer.record(summary, best_state)
            used = sum(path.stat().st_size for path in prefix_root.iterdir())
            require(used <= prefix_cap, "prefix storage budget exceeded")

        try:
            state, result = train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check,
                                     record_rescaled=record_rescaled, on_validation=on_validation,
                                     on_failure=writer.record_failure)
        except BoundaryError as exc:
            raise BoundaryError(f"{exc} (gradient_norm_rescaled_count={log_state['count']})") from exc
        logged = b"".join(canonical(event) for event in result["gradient_norm_rescaled_steps"])
        require(result["gradient_norm_rescaled_count"] == log_state["count"]
                and len(logged) == log_state["bytes"] and (not logged or log_path.read_bytes() == logged),
                "gradient rescale log differs")
        result["gradient_norm_rescaled_log"] = {"name": log_path.name, "bytes": log_state["bytes"],
                                                 "sha256": digest(logged)} if logged else None
        curve, prefix_checkpoint = read_prefix(prefix_root, identity)
        require(curve["validations"] == result["validations"] and curve["best_update"] == result["best_update"]
                and curve["best_V0_ADE"] == result["best_V0_ADE"], "prefix curve differs from the training result")
        curve_raw = (prefix_root / "prefix_curve.json").read_bytes()
        prefix_pin = {"curve": {"name": "prefix/prefix_curve.json", "bytes": len(curve_raw),
                                "sha256": digest(curve_raw)},
                      "checkpoint": dict(curve["checkpoint"], name="prefix/" + curve["checkpoint"]["name"])}
'''
r = r.replace(old_block, new_block)
r = rep(r, '''    report = {"schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",''',
        '''    if prefix_pin is not None:
        require(prefix_pin["checkpoint"]["sha256"] == digest(checkpoint),
                "final checkpoint differs from the persisted best prefix checkpoint")
    report = {"schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",''')
r = rep(r, '''              "completion_condition": "parent success and child exit0; provenance is written last"}''',
        '''              "prefix": prefix_pin,
              "completion_condition": "parent success and child exit0; provenance is written last"}''')
r = rep(r, '''    artifact_bytes = len(checkpoint) + len(encoded) + zeroed_bytes''',
        '''    artifact_bytes = len(checkpoint) + len(encoded) + log_state["bytes"]''')
r = rep(r, '''    if zeroed_bytes == 0:
        output.mkdir(parents=True, exist_ok=False)
    (output / "checkpoint.pt").write_bytes(checkpoint)''',
        '''    if spec["kind"] == "codec-1":
        output.mkdir(parents=True, exist_ok=False)
    (output / "checkpoint.pt").write_bytes(checkpoint)''')
assert "zeroed" not in r, [line for line in r.splitlines() if "zeroed" in line]

# ---- calibration run v9 ----
c = (SRC / "formal_calibration_run_v8.py").read_text(encoding="utf-8")
c = rep(c, '"""R05 dedicated A4 calibration gate; contract sections 5/9/12 and A4 plan.',
        '"""R05 dedicated A4 calibration gate; contract sections 5/9/12 and A4 plan.\nv9: bound to boundary v10 / run v10 (registered stabilization amendment); gate logic unchanged.')
c = rep(c, "from formal_training_boundary_v9 import common_gate, read_training_controls, registered_constants\n"
           "from formal_training_run_v9 import accept_candidate, parser, training_worker\n",
        "from formal_training_boundary_v10 import common_gate, read_training_controls, registered_constants\n"
        "from formal_training_run_v10 import accept_candidate, parser, training_worker\n")
c = rep(c, 'CALIBRATION_FILE = "formal_calibration_run_v8.py"', 'CALIBRATION_FILE = "formal_calibration_run_v9.py"')

for name, text in (("formal_training_boundary_v10.py", b), ("formal_training_run_v10.py", r),
                   ("formal_calibration_run_v9.py", c)):
    out = HERE / name
    if out.exists() and "--force" not in sys.argv:
        raise SystemExit(name + " exists")
    with open(out, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    compile(text, name, "exec")
    print(name, hashlib.sha256(out.read_bytes()).hexdigest())
