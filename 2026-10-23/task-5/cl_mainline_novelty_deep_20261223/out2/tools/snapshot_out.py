# -*- coding: utf-8 -*-
"""Record path, size and SHA-256 of every file under out\ (the delivered folder) before any work, so that property 6 can be checked at the end."""
import hashlib, json, os, sys, datetime
ROOT = 'D:/Codex/2026-10-23/task-5/cl_mainline_novelty_deep_20261223/out'
dst = sys.argv[1]
if os.path.exists(dst): sys.exit('exists: ' + dst)
rows = {}
for d, _, fs in os.walk(ROOT):
    for f in fs:
        p = os.path.join(d, f); b = open(p, 'rb').read()
        rows[os.path.relpath(p, ROOT).replace('\\', '/')] = [len(b), hashlib.sha256(b).hexdigest()]
json.dump({'time': datetime.datetime.now().isoformat(timespec='seconds'), 'root': ROOT, 'files': rows}, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('files', len(rows), 'bytes', sum(v[0] for v in rows.values()), dst)
