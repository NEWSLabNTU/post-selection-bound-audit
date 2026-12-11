import ast
from pathlib import Path


root = Path(__file__).resolve().parent
source = root / "benchmark_read_only_r3.py"
tree = ast.parse(source.read_text(encoding="utf-8"))
for line in (root / "records" / "readback_assembly.txt").read_text(encoding="utf-8").splitlines():
    if line.startswith("r3 file-mutation call set"):
        print("FIRST_ASSEMBLY_OUTPUT", line)
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "remove":
        print(f"SOURCE {source}:{node.lineno} CALL {ast.unparse(node)} RECEIVER {ast.unparse(node.func.value)}")
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "pending" for t in node.targets):
        print(f"SOURCE {source}:{node.lineno} ASSIGNMENT {ast.unparse(node)}")
