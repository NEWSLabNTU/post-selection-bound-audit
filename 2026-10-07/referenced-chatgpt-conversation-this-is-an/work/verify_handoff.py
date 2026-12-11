import ast
from pathlib import Path
import re
root = Path("outputs/research_handoff")
for file in sorted((root / "code").glob("*.py")):
    tree = ast.parse(file.read_text(encoding="utf-8"), filename=str(file), feature_version=(3, 9))
    print("Python3.9 syntax OK:", file.name)
doc = (root / "SkillFormer_研究交接包.md").read_text(encoding="utf-8")
readme = (root / "README_执行清单.md").read_text(encoding="utf-8")
for name in sorted(set(re.findall(r"\brun_[a-z0-9_]+\.py", readme))):
    assert (root / "code" / name).is_file(), name
v3 = (root / "code" / "run_coverage_multiseed_v3.py").read_text(encoding="utf-8")
gate = (root / "code" / "run_coverage_base_gate.py").read_text(encoding="utf-8")
assert "nn.LayerNorm(184)" in v3 and "bias=False" in v3
assert "selected_close" not in v3 and "incoming_close" not in v3
assert "return 2.0 * bce + rank" in v3
assert "SEEDS = [20261006]" in gate and 'VARIANTS = ["BASE"]' in gate
assert "GATE: PASS" in gate and "tol = 2e-6" in gate
assert "PAIRED COVERAGE - BASE" not in gate
for name in ["norm", "fc1", "fc2", "fc3", "extra"]:
    assert re.search(r"self\." + name + r"\s*=", v3)
assert v3.index("self.fc3 =") < v3.index("self.extra =")
for content in [doc, readme]:
    assert content.count("~~~") % 2 == 0
    assert "\ufffd" not in content
    assert not re.search(r":chatgpt-content-reference|turn\d+(?:search|view)", content)
assert "+0.000684" in doc and "+0.008164" in doc and "+0.009315" in doc
expected = [0.009859, -0.005279, 0.010794, 0.019691, 0.005756]
print("Gate expected mean:", sum(expected) / 5)
print("Markdown/readme links, fences, code identities and required values: OK")
print("Main document characters:", len(doc))

