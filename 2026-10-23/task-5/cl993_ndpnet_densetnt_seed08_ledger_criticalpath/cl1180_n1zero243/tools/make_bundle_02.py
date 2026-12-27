"""CL1180: SUMS_NN over all program files and a bundle with SUMS and only the files named. Usage: make_bundle_02.py <NN> <file> ...   new files only"""
import gzip, hashlib, io, sys, tarfile
from pathlib import Path
H = Path(__file__).resolve().parents[1]; files = sorted([*(H / 'code').glob('*.py'), *(H / 'code').glob('*.json'), *(H / 'shards').glob('*'), *(H / 'lists').glob('*.txt')]); rel = lambda p: p.relative_to(H).as_posix(); NN, new = sys.argv[1], sys.argv[2:]
assert set(new) <= {rel(p) for p in files}; sums = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel(p)}\n' for p in files).encode(); (H / f'outputs/SUMS_{NN}').open('xb').write(sums); raw = io.BytesIO()
with tarfile.open(fileobj=raw, mode='w') as t:
    for name, data in [(n, (H / n).read_bytes()) for n in new] + [(f'SUMS_{NN}', sums)]: i = tarfile.TarInfo(name); i.size = len(data); i.mode = 0o644; t.addfile(i, io.BytesIO(data))
b = gzip.compress(raw.getvalue(), mtime=0); (H / f'outputs/bundle_{NN}.tgz').open('xb').write(b); print('bundle', len(b), hashlib.sha256(b).hexdigest(), 'new', new, 'SUMS', hashlib.sha256(sums).hexdigest())
