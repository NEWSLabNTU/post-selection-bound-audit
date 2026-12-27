"""File exact per-process records from the completed CL1157 wrapper stdout."""
import hashlib, json
from decimal import Decimal
from pathlib import Path

r=Path(__file__).resolve().parent/'records'
source=Path('cl131_post_seed2_tools/phase_b/ssh_log/7614_10.4.42.241')
raw=(source/'stdout.txt').read_bytes()
meta=json.loads((source/'meta.json').read_bytes())
assert meta['rc']==0 and hashlib.sha256(raw).hexdigest()==meta['stdout_sha256']
seconds=Decimal(0)
for seed in ('20261006','20261007','20261008'):
    start=raw.index(('BEGIN '+seed+' ').encode())
    end=raw.index(('SEED_RC '+seed+' 0\n').encode(),start)
    chunk=raw[start:end]
    expected,= [x.split()[0] for x in raw.decode().splitlines() if x.endswith('  records/'+seed+'.txt')]
    observed=hashlib.sha256(chunk).hexdigest()
    print(seed,'expected',expected,'observed',observed)
    assert observed==expected
    rows=chunk.decode().splitlines()
    for line in rows:
        if line.startswith('{'):
            result=json.loads(line)
            assert result['expected']==result['observed']
        if line.startswith(('A1 stream wall','PASS','TIMING')):
            print(line)
    seconds+=Decimal(rows[-1].split()[3])
    with (r/(seed+'.txt')).open('xb') as f:
        f.write(chunk)
print('sum wall seconds',seconds)
