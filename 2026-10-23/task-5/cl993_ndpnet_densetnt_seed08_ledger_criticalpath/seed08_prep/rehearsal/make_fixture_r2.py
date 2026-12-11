"""Deterministic stand-in files for the NDPNet 08 waiter rehearsal, written on the PC (LF only), plus their digests.

Usage: python -B make_fixture.py <read118 record> <out folder (new)>
- train_womd.py and womd_data.py: byte copies of the PC files (train_womd.py = the bound ac61fa77...).
- train_seed.py: stand-in text (the stand-in venv python ignores it); order_20261008.jsonl: stand-in text.
- stores/<root_id>.sqlite x 100 with the real root ids from the read118 record; full_build_receipt.json lists them.
- last.pt: stand-in bytes for the DenseTNT 07 weight.
- digests.json: path on the stand-in tree -> sha256, for make_config.py --rehearsal-digests.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
NDP = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/ndpnet/formal'
rec, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir()
(out / 'stores').mkdir()
j = json.loads(next(x for x in rec.read_text(encoding='utf-8').splitlines() if x.startswith('READ118 '))[len('READ118 '):])


def put(name, data):
    p = out / name
    p.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


shutil.copyfile(NDP / 'train_womd.py', out / 'train_womd.py')
shutil.copyfile(NDP / 'womd_data.py', out / 'womd_data.py')
put('train_seed.py', b'# stand-in train_seed.py for the NDPNet 08 waiter rehearsal\n')
put('order_20261008.jsonl', b''.join(b'{"row": %d}\n' % i for i in range(1000)))
shards = []
for i, (root_id, *_rest) in enumerate(j['stores']):
    data = (f'stand-in store {root_id}\n' * (10 + i)).encode()
    shards.append(dict(root_id=root_id, bytes=len(data), sha256=put(f'stores/{root_id}.sqlite', data)))
put('full_build_receipt.json', (json.dumps(dict(shards=shards, note='rehearsal stand-in'), sort_keys=True) + '\n').encode())
put('last.pt', b'stand-in DenseTNT 20261007 weight\n' * 100)
R = '/home/thsxw/ndpnet_womd_prep_20261202'
C = '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final'
sha = lambda n: hashlib.sha256((out / n).read_bytes()).hexdigest()  # noqa: E731
digests = {f'{R}/two_seed_launcher/train_seed.py': sha('train_seed.py'), f'{R}/ndpnet/formal/train_womd.py': sha('train_womd.py'),
           f'{R}/ndpnet/formal/womd_data.py': sha('womd_data.py'), f'{R}/full_build_receipt.json': sha('full_build_receipt.json'),
           f'{C}/order_20261008.jsonl': sha('order_20261008.jsonl')}
with open(out / 'digests.json', 'x', encoding='utf-8', newline='\n') as f:  # r2: Path.write_text(newline=) needs Python 3.10; PC has 3.9.13
    f.write(json.dumps(digests, indent=1, sort_keys=True) + '\n')
print(json.dumps(digests, indent=1))
print('stores', len(shards), 'store bytes', sum(s['bytes'] for s in shards), 'last.pt sha', sha('last.pt'))
