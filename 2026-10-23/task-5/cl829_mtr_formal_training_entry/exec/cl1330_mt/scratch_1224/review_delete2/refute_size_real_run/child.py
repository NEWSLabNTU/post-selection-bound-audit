"""delete_copy.py by main() on one made-up world, its own standard output, nothing patched but the five constants. child.py <world>"""
import importlib.util
import json
import sys
from hashlib import sha256
from pathlib import Path
W = Path(__file__).resolve().parent / sys.argv[1]
S = W.parent.parent / 'delete_copy.py'
spec = importlib.util.spec_from_file_location('under_test', S)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
c = json.loads((W / 'const.json').read_text('utf-8'))
m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = c['BASE'], c['KEPT'], c['KEPT_SHA'], c['RECEIPT']
m.ENTRIES = [tuple(x) for x in c['ENTRIES']]
sys.exit(m.main(['delete', sha256(S.read_bytes()).hexdigest(), str(W / 'word.txt')]))
