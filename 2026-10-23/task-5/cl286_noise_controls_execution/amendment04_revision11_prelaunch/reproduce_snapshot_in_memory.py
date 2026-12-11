"""Recompute the complete snapshot with the pinned generator using a memory output sink."""
import hashlib
import io
import json
from pathlib import Path
from unittest.mock import patch

here = Path(__file__).resolve().parent
snapshot = here / "SOURCE_REVIEW_CANDIDATE_REV11.json"
generator = here / "assemble_release11_snapshot_copy.py"
record = json.loads((here / "SNAPSHOT_GENERATION_RECORD.json").read_bytes())
assert hashlib.sha256(generator.read_bytes()).hexdigest() == record["hashes"][str(generator)]
prefix, boundary, _ = generator.read_bytes().partition(b"old_doc=B/")
assert boundary
actual_open = Path.open
captured = []

class SnapshotSink(io.StringIO):
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            captured.append(self.getvalue().encode("utf-8"))
        return super().__exit__(exc_type, exc_value, traceback)

def redirect(path, mode="r", *args, **kwargs):
    if path == snapshot:
        assert mode == "x" and kwargs == {"encoding": "utf-8", "newline": "\n"}
        return SnapshotSink(newline="\n")
    assert mode in ("r", "rb"), (path, mode)
    return actual_open(path, mode, *args, **kwargs)

with patch.object(Path, "open", redirect):
    exec(compile(prefix, str(generator), "exec"), {"__file__": str(generator), "__name__": "__main__"})
assert captured == [snapshot.read_bytes()]
print("snapshot byte-for-byte matched", len(captured[0]), hashlib.sha256(captured[0]).hexdigest())
