import sys
from pathlib import Path
q = Path(sys.argv[1]) / 'code'
def one(name, a, b):
    p = q / name; t = p.read_bytes().decode()
    assert t.count(a) == 1, (name, t.count(a))
    p.write_bytes(t.replace(a, b).encode())
one('prelabel41.py', "label_source='none, closed' if rel.free else 'asked, not opened', **apart", "label_source='none, closed' if rel.free else 'asked, not opened', unrecorded=dict(z.unrecorded), **apart")
one('prelabel41.py', "state='accepted', seconds=out['seconds'], peak_mb=out['peak_mb'])", "state='accepted', seconds=out['seconds'], peak_mb=out['peak_mb'], unrecorded=out['unrecorded'])")
one('parent41.py', "not r.path('PRELABEL', s).exists()]\n", "not r.path('PRELABEL', s).exists()]\n        need(rel.mode == 'made-up' or c.available_gb() >= 6. * len(todo) + 4., 'memory')\n")
