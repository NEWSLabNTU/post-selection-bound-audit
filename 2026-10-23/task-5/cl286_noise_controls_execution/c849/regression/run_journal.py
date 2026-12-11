"""Use the unchanged CL827 assertions and production AST for all three revisions."""
import ast
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
base = here.parent.parent
baseline = base / "amendment04_revision11_candidate/amendment04"
candidate = base / "amendment04_revision12_candidate/amendment04"
unit = runpy.run_path(str(baseline / "tests/test_exit_evidence_revision11.py"))
exercise = unit["exercise"]
original_loader = unit["production"]


def production(source):
    namespace = original_loader(source)
    if source != candidate:
        return namespace
    path = source / "cl286_truth.py"
    tree = ast.parse(path.read_bytes())
    tree.body = [
        node for node in tree.body if getattr(node, "name", "") in
        ("require_role_capacity", "CapacityRefusal")
        or (isinstance(node, ast.Assign) and any(
            getattr(target, "id", "") == "ROLE_WRITE_RESERVE" for target in node.targets))
    ]
    assert len(tree.body) == 3
    exec(compile(tree, str(path), "exec"), namespace)
    return namespace


exercise.__globals__["production"] = production
for rev, source in ((10, base/"amendment04_revision10_candidate/amendment04"),
                    (11, baseline), (12, candidate)):
    for code in (1, 0):
        print(f"Source revision {rev}, exit {code}", flush=True)
        exercise(source, here/"records"/f"journal_rev{rev}_exit{code}", min(rev, 11), code)
