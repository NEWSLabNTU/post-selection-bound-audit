"""CL465: recompute CL447's sha256_manifest (d_parent.py:32, relative path + NUL + bytes, sorted) and per-file SHA-256."""
import hashlib, json, sys
from pathlib import Path
root = Path(sys.argv[1])
h = hashlib.sha256(); files = {}
for path in sorted(p for p in root.rglob('*') if p.is_file()):
    h.update(path.relative_to(root).as_posix().encode('utf-8') + b'\0')
    f = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block); f.update(block)
    files[path.relative_to(root).as_posix()] = f.hexdigest()
print(json.dumps({'root': str(root), 'manifest_sha256': h.hexdigest(), 'files': files}))
