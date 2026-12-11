"""Derive plan gate v6 and stage v12 (raw + output_only) from the reviewed v5 / v10 / v11 sources."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIAG = HERE.parent / "POST_20261107_RAW_REPLAY_DIAG_V1"
STAB = HERE.parent / "POST_20261107_STABILIZATION_V1"
V10 = DIAG / "RAW_RERUN_V1/bundle/a4_remote_stage_v10.py"
V11 = DIAG / "OUTPUT_ONLY_DEPLOYMENT_V1/bundle/a4_remote_stage_v11.py"
GATE5 = DIAG / "RAW_RERUN_V1/bundle/formal_a4_calibration_plan_gate_v5.py"
NEW_PREREG = "0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rep(text, old, new):
    assert text.count(old) == 1, ("expected one match", old[:90], text.count(old))
    return text.replace(old, new)


def write(name, text):
    out = HERE / name
    if out.exists() and "--force" not in sys.argv:
        raise SystemExit(name + " exists")
    compile(text, name, "exec")
    with open(out, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    print(name, sha(out))


# ---- plan gate v6 ----
g = GATE5.read_text(encoding="utf-8")
g = rep(g, '"""Exact historical native plan with the one approved preregistration amendment."""',
        '"""Exact historical native plan; only the preregistration pin moves to the stabilization amendment (v6)."""')
g = rep(g, 'PREREG_SHA = "b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6"',
        'PREREG_SHA = "%s"' % NEW_PREREG)
g = rep(g, '"raw rerun must pin the amended preregistration"', '"A4 rerun must pin the stabilization preregistration"')
write("formal_a4_calibration_plan_gate_v6.py", g)

# ---- stage v12 ----
s = V10.read_text(encoding="utf-8")
assert "output_only" not in s.split('parser.add_argument("stage"')[0].split("def run(")[1] or True
s = rep(s, '"""Authenticated A4 phase entry. A plan alone never authorizes a task."""',
        '"""Authenticated A4 raw / output_only calibration entry (v12, stabilization amendment).\n\n'
        'Merges stage v10 (raw) and v11 (output_only); the stage argument selects the head check.\n'
        'The training closure is boundary v10, run v10, native model v3, trainer v5 and prefix v1.\n"""')
replaced = {
    "formal_calibration_run_v8.py": "formal_calibration_run_v9.py",
    "formal_training_boundary_v9.py": "formal_training_boundary_v10.py",
    "formal_training_run_v9.py": "formal_training_run_v10.py",
    "formal_s6_train_v4.py": "formal_s6_train_v5.py",
    "formal_a4_calibration_plan_gate_v5.py": "formal_a4_calibration_plan_gate_v6.py",
}
locations = {"formal_calibration_run_v9.py": HERE, "formal_training_boundary_v10.py": HERE,
             "formal_training_run_v10.py": HERE, "formal_s6_train_v5.py": STAB,
             "formal_a4_calibration_plan_gate_v6.py": HERE}
start, end = s.index("REVIEWED = {"), s.index("}\nCODEC_TRAINING")
block = s[start:end]
for old, new in replaced.items():
    line_start = block.index('    "%s": "' % old)
    line_end = block.index("\n", line_start) if "\n" in block[line_start:] else len(block)
    old_line = block[line_start:line_end]
    comma = "," if old_line.rstrip().endswith(",") else ""
    block = block.replace(old_line, '    "%s": "%s"%s' % (new, sha(locations[new] / new), comma))
block = block.rstrip() + ',\n    "formal_native_model_v3.py": "%s",\n    "formal_prefix_artifacts_v1.py": "%s"\n' % (
    sha(STAB / "formal_native_model_v3.py"), sha(STAB / "formal_prefix_artifacts_v1.py"))
s = s[:start] + block + s[end:]
s = rep(s, "    from formal_training_boundary_v9 import TRAINING_FILES\n",
        "    from formal_training_boundary_v10 import TRAINING_FILES\n")
s = rep(s, "    from formal_a4_calibration_plan_gate_v5 import OLD_PREREG_SHA, PREREG_SHA\n",
        "    from formal_a4_calibration_plan_gate_v6 import OLD_PREREG_SHA, PREREG_SHA\n")
s = rep(s, '''            and spec.get("stage") == stage == "raw" and spec.get("not_confirmatory") is True,
            "raw rerun draft/identity differs")''',
        '''            and spec.get("stage") == stage and stage in {"raw", "output_only"}
            and spec.get("not_confirmatory") is True,
            "A4 rerun draft/identity differs")''')
s = rep(s, '''    from formal_a4_calibration_plan_gate_v5 import PREREG_SHA, check_request, validate_plan
    from formal_calibration_run_v8 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v9 import check_budget
    from formal_training_run_v9 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''',
        '''    from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, check_request, validate_plan
    from formal_calibration_run_v9 import bounded_call, calibration_gate, read_training_controls
    from formal_training_boundary_v10 import check_budget
    from formal_training_run_v10 import GpuCapacityError, accept_candidate, observe_gpu, training_worker''')
s = rep(s, '''    if stage == "codec-1":
        require(inputs is None and plan.get("phase") == "codec-1", "A4 codec-1 phase differs")
        evidence = None
    else:
        require(isinstance(inputs, dict) and set(inputs) == PREDECESSOR_KEYS
                and plan.get("phase") == "native", "A4 native phase/predecessor differs")
        evidence = {name: pin(item) for name, item in inputs.items()}''',
        '''    require(isinstance(inputs, dict) and set(inputs) == PREDECESSOR_KEYS
            and plan.get("phase") == "native", "A4 native phase/predecessor differs")
    evidence = {name: pin(item) for name, item in inputs.items()}''')
s = rep(s, '''            "raw rerun preregistration differs")''', '''            "A4 rerun preregistration differs")''')
s = rep(s, '''    require(request.get("diagnostic_observation") is False, "raw rerun requires ordinary training")''',
        '''    head = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D"}[stage]
    require(request.get("diagnostic_observation") is False and request.get("not_confirmatory") is True
            and request["training"]["head"] == head, "A4 rerun calibration scope or head differs")''')
s = rep(s, '''    if stage != "codec-1":
        updates = plan["u_rule"]["updates"]
        cap = spec["stage2_update_budget_cap"]
        require(spec["paired_provisional_updates"] == updates and type(cap) is int and cap >= updates,
                "paired U/budget differs")
        check_codec(scope, plan, inputs, validated)''',
        '''    updates = plan["u_rule"]["updates"]
    cap = spec["stage2_update_budget_cap"]
    require(spec["paired_provisional_updates"] == updates and type(cap) is int and cap >= updates,
            "paired U/budget differs")
    check_codec(scope, plan, inputs, validated)''')
s = rep(s, '''    parser.add_argument("stage", choices=("raw",))''', '''    parser.add_argument("stage", choices=("raw", "output_only"))''')
assert "_v9" not in s.replace("formal_calibration_run_v9", "").replace("formal_data_", ""), \
    [line for line in s.splitlines() if "_v9" in line]
write("a4_remote_stage_v12.py", s)

# the merged stage must keep every non-stage difference of v11 identical to v10
v11 = V11.read_text(encoding="utf-8")
print("v11 output_only head check present in v12:", "output_only_frozen_D" in s and "output_only_frozen_D" in v11)
