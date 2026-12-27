"""CL1180: SUMS (files the runner checks) and bundle_NN.tgz for 243. Usage: make_bundle.py <NN>   new files only"""
import gzip, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; files = sorted([*(H / 'code').glob('*.py'), *(H / 'code').glob('*.json'), *(H / 'shards').glob('*'), *(H / 'lists').glob('*.txt')]); rel = lambda p: p.relative_to(H).as_posix()
sums = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel(p)}\n' for p in files).encode(); (H / f'outputs/SUMS_{sys.argv[1]}').open('xb').write(sums)
raw = io.BytesIO()
with tarfile.open(fileobj=raw, mode='w') as t:
    for name, data in [(rel(p), p.read_bytes()) for p in files] + [('SUMS', sums)]: i = tarfile.TarInfo(name); i.size = len(data); i.mode = 0o644; t.addfile(i, io.BytesIO(data))
b = gzip.compress(raw.getvalue(), mtime=0); (H / f'outputs/bundle_{sys.argv[1]}.tgz').open('xb').write(b); print('bundle', len(b), hashlib.sha256(b).hexdigest(), 'files', len(files), 'SUMS', hashlib.sha256(sums).hexdigest())
