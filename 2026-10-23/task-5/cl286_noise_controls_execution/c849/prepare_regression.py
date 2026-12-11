"""Rebind inherited synthetic checks to fresh CL849 roots, keeping their predicates."""
from pathlib import Path
import difflib
import hashlib
import json


HERE = Path(__file__).resolve().parent
BASE = HERE.parent
OLD = BASE / "cl827_matrix_s1"
NEW = HERE / "regression"
NEW.mkdir(exist_ok=False)
(NEW / "records").mkdir()
origins = {}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, source, edits):
    text = source.read_text(encoding="utf-8")
    revised = text
    for before, after in edits:
        assert before in revised, (name, before)
        revised = revised.replace(before, after)
    dest = NEW / name
    dest.write_bytes(revised.encode())
    patch = difflib.unified_diff(text.splitlines(True), revised.splitlines(True),
                                 str(source), str(dest))
    (NEW / (name + ".diff")).write_bytes("".join(patch).encode())
    origins[name] = {"source": str(source), "source_sha256": sha(source), "output_sha256": sha(dest)}


base = ("B=C.parent", "B=C.parent.parent")
candidate = ("amendment04_revision11_candidate", "amendment04_revision12_candidate")
matrix = ("Path('/tmp/cl286_rev11_cl827_matrix_s1_20261201_01')", "(C/'matrix_cases')")
faults = ("Path('/tmp/cl286_rev11_cl827_faults_s1_20261201_01')", "(C/'fault_cases')")
save("run_local_matrix.py", OLD/"run_local_matrix.py", [
    base, matrix, ("('rev11','distinct')]", "('rev11','distinct'),('rev12','old'),('rev12','distinct')]")
])
save("local_matrix_case.py", OLD/"local_matrix_case.py", [
    ("BASE=C.parent", "BASE=C.parent.parent"),
    ("'rev10','rev11'", "'rev10','rev11','rev12'"),
    ("'rev11':'amendment04_revision11_candidate/amendment04'", "'rev11':'amendment04_revision11_candidate/amendment04','rev12':'amendment04_revision12_candidate/amendment04'")
])
for ref in ("08", "10", "11"):
    name = "compare_rev" + ref + "_rev12"
    source = OLD / ("compare_rev" + ("10" if ref=="11" else ref) + "_rev11.py")
    old_ref = "10" if ref == "11" else ref
    save(name+".py", source, [
        base, matrix, candidate, ("rev11", "rev12"), ("rev"+old_ref,"rev"+ref)
    ])
    (NEW/"records"/name).mkdir()
save("run_local_faults.py", OLD/"run_local_faults.py", [faults])
save("local_fault_case.py", OLD/"local_fault_case.py", [base, candidate])
save("receipt_test6.py", OLD/"receipt_test6.py", [base, candidate])
plan = json.loads((OLD/"TEST_PLAN.json").read_bytes())
plan["matrix"] += ["rev12/old PASS 89 and invariant spawn paths", "rev12/distinct PASS 89 and invariant spawn paths"]
plan["fresh_wsl_tmp"] = "Inside c849/regression/matrix_cases and fault_cases"
plan["registered_comparison_12"] = "Exact same 15 payloads and same report normalization as inherited, using rev08, rev10 and rev11 against rev12. Keep continuation assertions unchanged."
plan["run_order"] = ["child_exit_24", "journal_two_generations", "run_local_matrix.py",
                     "compare_rev08_rev12.py","compare_rev10_rev12.py","compare_rev11_rev12.py",
                     "run_local_faults.py","receipt_test6.py"]
plan["new_source_scope"] = "CL849 r2 + S1 + S2"
(NEW/"TEST_PLAN.json").write_bytes((json.dumps(plan, indent=2)+"\n").encode())
(NEW/"origins.json").write_bytes((json.dumps(origins, indent=2)+"\n").encode())
