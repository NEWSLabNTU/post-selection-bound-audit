"""P7. Inventory the safe input tree and admissible referenced source files."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_register import ROOT, TASK, Issue, entries, group, guard, read_inputs, ref, sha


def snapshot(root):
    files, excluded = {}, {}
    def walk(folder):
        for path in entries(root, folder):
            if path.is_dir():
                walk(path)
            elif path.is_file():
                files[ref(root, path)] = sha(path.read_bytes())
    walk(guard(root, "T5\\" + TASK + "\\sources"))
    rows, _, issues, _ = read_inputs(root)
    for i, row in enumerate(rows):
        name = row["source_path"]
        if name in files or name in excluded:
            continue
        try:
            path = guard(root, name)
            if group(row) != ("AutoBot", "nuPlan", "dev") or "header" in issues[i]:
                excluded[name] = "unadmitted row"
                continue
            files[name] = sha(path.read_bytes())
        except (Issue, FileNotFoundError) as e:
            excluded[name] = e.kind if isinstance(e, Issue) else "missing"
    return {"hashed": files, "excluded": excluded}


def changes(a, b):
    return [f"{kind} {key}: expected={a[kind].get(key)!r} observed={b[kind].get(key)!r}"
            for kind in a for key in sorted(set(a[kind]) | set(b[kind]))
            if a[kind].get(key) != b[kind].get(key)]


if __name__ == "__main__":
    print(json.dumps(snapshot(ROOT), ensure_ascii=False, indent=2, sort_keys=True))

