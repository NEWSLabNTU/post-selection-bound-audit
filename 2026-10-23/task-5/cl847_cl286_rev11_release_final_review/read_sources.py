"""Save numbered local text for inspection. Never import the reviewed source."""
import re
from step0 import dispatch, here, root

paths = {key: root / path for key, path in re.findall(
    r"^(C\d+) \| (?:line|sha) \| T5\\([^|]+?) \|", dispatch.read_text(encoding="utf-8-sig"), re.M)}
for key, path in [("T", "cl286_truth.py"), ("R", "cl286_roles.py"), ("A", "cl286_analysis.py")]:
    paths[key] = paths["C28"].with_name(path)
for key, path in paths.items():
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    out = here / "records" / (key + ".txt")
    with out.open("x", encoding="utf-8") as f:
        for i, line in enumerate(lines, 1):
            print(f"{i:4} {line}", file=f)
    print(key, path.relative_to(root), len(lines))
