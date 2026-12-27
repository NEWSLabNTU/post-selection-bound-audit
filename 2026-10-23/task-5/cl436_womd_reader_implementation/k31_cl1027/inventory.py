"""CL1027 offline inventory. Read only named dispatch dependencies and candidate Python code."""
import ast
import hashlib
import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / "records"
OUT.mkdir(exist_ok=True)
T5 = OUT.parents[2]
D = T5 / "cl1027_k31_womd_reader_line"
doc = D / "DISPATCH_CL1027_K31_WOMD_READER_LINE.md"
receipt = (D / ("CLAIMS_" + doc.stem + ".txt")).read_text("utf-8-sig")
def sha(data):
    return hashlib.sha256(data).hexdigest()

def compare(name, observed, expected):
    print(name, "observed", observed, "expected", expected)
    if observed != expected:
        raise ValueError(name)

compare("receipt", receipt.splitlines()[-1], "RESULT: PASS")
compare("dispatch", sha(doc.read_bytes()), re.search(r"after fill: (\w{64})", receipt)[1])
paths = {}
for row in doc.read_text("utf-8-sig").splitlines():
    if not re.match(r"C\d+ \| \w+ \| T5", row):
        continue
    key, kind, name, value, *rest = row.split(" | ")
    paths[key] = path = T5 / name[3:]
    data = path.read_bytes()
    print(key, name, sha(data))
    if rest:
        compare(key, json.loads(rest[0][9:]) in data.decode("utf-8-sig").splitlines()[int(value)-1], True)
    else:
        compare(key, sha(data), value)

dev = paths["C02"].parents[1]
pattern = re.compile(r"autobot|womd|cl250|cl436|site|s1\b|seed|registered|checkpoint|spec|/mnt|/home|/tmp|[a-f0-9]{64}|(?:\b14\b|\b15\b)", re.I)
with (OUT / "dev35_ast.tsv").open("x", encoding="utf-8") as out:
    print("file\tline\tfunction\tnode\tmatched_source", file=out)
    for path in sorted(dev.rglob("*.py")):
        if "SEALED" in str(path).upper():
            continue
        text = path.read_text("utf-8-sig")
        tree = ast.parse(text)
        parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
        lines = text.splitlines()
        for node in sorted(ast.walk(tree), key=lambda n: getattr(n, "lineno", 0)):
            if not isinstance(node, (ast.Constant, ast.Name, ast.Attribute)):
                continue
            v = node.value if isinstance(node, ast.Constant) else getattr(node, "id", getattr(node, "attr", ""))
            if not (pattern.search(str(v)) or v in (14, 15, 20261006, 20261007, 20261008, 5858, 5867, 2505514)):
                continue
            scope = parents.get(node)
            while scope and not isinstance(scope, (ast.FunctionDef, ast.ClassDef)):
                scope = parents.get(scope)
            print(path.relative_to(dev), node.lineno, getattr(scope,"name","module"), type(node).__name__,
                  lines[node.lineno-1].strip(), sep="\t", file=out)
print("AST inventory", sha((OUT / "dev35_ast.tsv").read_bytes()))
