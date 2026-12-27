"""compare1.py <parts A> <parts B>: two builds in two folders."""
import json, sys
from pathlib import Path
a, b = (json.loads(Path(p).read_bytes()) for p in sys.argv[1:3])
def bare(x, root):
    return {k: bare(v, root) for k, v in x.items()} if isinstance(x, dict) else [bare(v, root) for v in x] if isinstance(x, list) else x.replace(root, '<root>') if isinstance(x, str) else x
same = sum(b['files'].get(k) == h for k, h in a['files'].items())
print('folders different: observed %s expected True' % (a['folder'] != b['folder']))
print('files with the same digest: observed (%d, %d) expected (%d, %d)' % (same, len(b['files']), len(a['files']), len(a['files'])))
print('returned entries equal but for the folder: observed %s expected True' % (bare(a['parts'], a['folder']) == bare(b['parts'], b['folder'])))
ok = a['folder'] != b['folder'] and same == len(a['files']) == len(b['files']) and bare(a['parts'], a['folder']) == bare(b['parts'], b['folder'])
print('checks=3 failed=%s' % ('0' if ok else 'some'))
sys.exit(0 if ok else 1)
