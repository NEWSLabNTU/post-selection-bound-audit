"""CL1167 section 2 on 243: the entry and source files the run imports have the digests of the 118 run (expected.json). Usage: python -B check_sources243.py <expected.json> <243 evalprep folder>. Exit 0 all equal, 2 not."""
import hashlib, json, sys
from pathlib import Path
exp, A = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]); P = '/home/thsxw/ndp_hours118_20261211/'
pairs = {A / k[len(P):]: v for k, v in exp['absolute'].items() if k.startswith(P)}; bad = [str(p) for p, v in pairs.items() if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != v]
extra = sorted(str(q) for q in (A / 'sources/ndpnet').rglob('*.py') if q not in pairs)
p, v = next(iter(pairs.items())); neg = hashlib.sha256(p.read_bytes() + b'\n').hexdigest() != v
print('SOURCES files', len(pairs), 'different or missing', len(bad), *bad, 'python files not in the list', len(extra), *extra, 'one byte more:', 'fails as required' if neg else 'DID NOT FAIL', flush=True); sys.exit(0 if pairs and not bad and neg else 2)
