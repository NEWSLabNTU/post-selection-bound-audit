"""parent41.step('prelabel') with 1 GB available, for a release that is not made-up: are the three passes started?  mem.py <package>"""
import sys, tempfile
from pathlib import Path
from types import SimpleNamespace as NS
pkg = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(pkg / 'code')]
import parent41 as p
asked, started = [], []
p.c.available_gb = lambda: asked.append(1) or 1.
p.start = lambda r, name, *a: started.append(name) or name
p.finish = lambda r, x: 0
r = NS(path=lambda k, s: Path(tempfile.gettempdir()) / 'verify_free_there_is_no_such_file')
for mode in ('real', 'made-up'):
    asked.clear(); started.clear()
    try:
        got = p.step(r, NS(mode=mode, free=True, sha='0' * 64), 'prelabel', ('x', 'y'))
    except Exception as e:
        got = '%s: %s' % (type(e).__name__, e)
    print(mode, '| result', got, '| started', started, '| asked for memory', len(asked), 'times')
