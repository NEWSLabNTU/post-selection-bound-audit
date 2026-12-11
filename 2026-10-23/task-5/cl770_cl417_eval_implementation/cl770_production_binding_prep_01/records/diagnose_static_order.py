import ast
from pathlib import Path
root = Path(__file__).resolve().parents[1]
tree = ast.parse((root / "verify_static.py").read_text(encoding="utf-8"))
for node in ast.walk(tree):
    if isinstance(node, ast.Assign) and any(ast.unparse(target) in ("NEW", "(model, phase, parent, contract)") for target in node.targets):
        print(ast.unparse(node))
for name in ("formal_contract.py", "formal_model.py", "formal_phases.py", "production_entry.py"):
    text = (root / name).read_text(encoding="utf-8")
    print(name, tuple(point for point in ("def model(", "def run_arm(", "def parent(", "def approved_site(") if point in text))
