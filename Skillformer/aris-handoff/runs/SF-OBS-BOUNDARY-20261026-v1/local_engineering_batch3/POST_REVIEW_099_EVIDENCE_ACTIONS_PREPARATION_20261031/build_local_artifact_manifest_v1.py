"""Build a canonical SHA manifest for this local preparation directory."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "LOCAL_ARTIFACT_MANIFEST_V1.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


rows = []
for path in sorted(ROOT.rglob("*"), key=lambda item: item.as_posix()):
    if (not path.is_file() or path == OUTPUT or "__pycache__" in path.parts
            or any(part.startswith("tmp") for part in path.relative_to(ROOT).parts)):
        continue
    relative = path.relative_to(ROOT).as_posix()
    kind = "command_record_not_code" if path.suffix == ".sh" else "artifact"
    rows.append({"path": relative, "bytes": path.stat().st_size,
                 "sha256": digest(path), "kind": kind})
manifest = {
    "schema": "skillformer_post_review_099_local_artifact_manifest_v1",
    "root": str(ROOT), "files": rows, "file_count": len(rows),
    "server_contact": False, "self_review_performed": False,
}
OUTPUT.write_bytes((json.dumps(manifest, sort_keys=True, ensure_ascii=True,
                               separators=(",", ":")) + "\n").encode("utf-8"))
print("files=%d sha256=%s" % (len(rows), digest(OUTPUT)))
