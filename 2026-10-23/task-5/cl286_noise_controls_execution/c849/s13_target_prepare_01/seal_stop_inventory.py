"""Record exact bytes of the stopped S13 delivery after the final scope snapshot."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
out = root / "STOP_INVENTORY.json"
rows = []
for path in sorted(root.rglob("*")):
    if path.is_file() and path != out:
        data = path.read_bytes()
        rows.append({"path": path.relative_to(root).as_posix(), "bytes": len(data),
                     "sha256": hashlib.sha256(data).hexdigest()})
with out.open("x", encoding="utf-8") as handle:
    json.dump(rows, handle, indent=2)
print("Inventoried", len(rows), "files")
