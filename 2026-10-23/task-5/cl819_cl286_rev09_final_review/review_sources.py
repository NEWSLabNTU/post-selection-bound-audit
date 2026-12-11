"""Number authorized source lines and inventory every changed hunk. Never import the reviewed package."""
import ast
import difflib
import re
from review_inputs import DISPATCH, FILES, NEW, OLD, OUT, ROOT

RECORDS = OUT / "records"


def lines(path):
    return path.read_text(encoding="utf-8-sig").splitlines()


def record(name, contents):
    with (RECORDS / name).open("x", encoding="utf-8") as stream:
        stream.write("\n".join(contents) + "\n")


def numbered(path):
    return [str(path.relative_to(ROOT))] + [f"{i:4}  {s}" for i, s in enumerate(lines(path), 1)]


def symbols(source, name):
    if not name.endswith(".py"):
        return []
    tree = ast.parse("\n".join(source))
    return [(n.lineno, n.end_lineno, n.name) for n in ast.walk(tree)
            if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef))]


def label(syms, start, stop):
    return ",".join(k for a, b, k in syms if a <= stop and b >= start) or "module/config"


def main():
    changes = []
    patch = []
    for name in FILES:
        a, b = lines(OLD / name), lines(NEW / name)
        old_syms, new_syms = symbols(a, name), symbols(b, name)
        for op, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op != "equal":
                changes.append(f"{name} {op} OLD {i+1}..{j} {label(old_syms, i+1, j)} NEW {m+1}..{n} {label(new_syms, m+1, n)}")
        patch.extend(difflib.unified_diff(a, b, "03/" + name, "09/" + name, lineterm=""))
        for prefix, base in (("old", OLD), ("new", NEW)):
            record(prefix + "_" + name.replace("/", "_") + ".txt", numbered(base / name))
    for name in ("release_revision01.py", "verify_release_revision01.py"):
        record(name + ".txt", numbered(NEW / "tests" / name))
    for row in lines(DISPATCH):
        if re.match(r"^C\d+ \| ", row):
            key, kind, name, val = row.split(" | ", 3)
            path = ROOT / name[3:]
            if key in ("C01", "C04") or path.suffix == ".md":
                record(key + ".txt", numbered(path))
    record("hunks.txt", changes)
    record("code.diff", patch)
    print("Compared ten specified file pairs.", len(changes), "changed line blocks. Numbered evidence saved.")


if __name__ == "__main__":
    main()
