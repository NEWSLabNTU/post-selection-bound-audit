"""CL123: DELIVERY_MANIFEST_CL123.sha256 over every file under cl123_seed2_139_prep except the manifest itself (sha256sum format, '*' binary
marker, '/' separators, sorted).  python -B tools/make_manifest.py"""
import hashlib
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'DELIVERY_MANIFEST_CL123.sha256'
rows = []
for base, dirs, files in os.walk(HERE):
    dirs[:] = sorted(d for d in dirs if d != '__pycache__')
    for f in sorted(files):
        rel = os.path.relpath(os.path.join(base, f), HERE).replace('\\', '/')
        if rel == NAME:
            continue
        h = hashlib.sha256()
        with open(os.path.join(base, f), 'rb') as handle:
            for block in iter(lambda: handle.read(1 << 20), b''):
                h.update(block)
        rows.append('%s *%s\n' % (h.hexdigest(), rel))
rows.sort(key=lambda r: r.split(' *', 1)[1])
with open(os.path.join(HERE, NAME), 'x', encoding='utf-8', newline='\n') as handle:
    handle.writelines(rows)
print(len(rows), 'entries')
