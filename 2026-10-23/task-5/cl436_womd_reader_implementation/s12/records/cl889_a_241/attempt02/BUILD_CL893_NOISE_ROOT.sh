nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits
set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c2 -n7 "$py" -I -B - <<'PYEOF'
from pathlib import Path, PurePosixPath
from collections import Counter
import hashlib
import json
import os
import re
import stat
import sys

task = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
sys.path.insert(0, str(task / 'tools/exec'))
from cl888_rehearsal_capacity import RAM_FLOOR, check_write, site_observation
expected = {'ram_bytes': RAM_FLOOR, 'disk_bytes': 8500000000}
site = {'host': 'newslab-server-241', 'budget': expected, 'pending_stage_bytes': 0}
observed = site_observation(site)
print(json.dumps({'preflight': observed}, sort_keys=True), flush=True)
if observed['status'] != 'pass' or os.path.lexists(task / 'run') or os.path.lexists(task / 'ADMISSION.jsonl'):
    raise SystemExit('CL893 launch capacity or run identity')
stage = task / 'stage/STAGE_RECEIPT.json'
stage_raw = stage.read_bytes()
if hashlib.sha256(stage_raw).hexdigest() != 'bd61e138c988c60bde58853d6f28969940fd4321294b4469623567818a4cf1a0':
    raise SystemExit('CL893 staged receipt digest')
def digest(data):
    return hashlib.sha256(data).hexdigest()
def write(relative, doc):
    p = task / relative
    data = (json.dumps(doc, sort_keys=True, separators=(',', ':')) + '\n').encode()
    check_write(len(data))
    if p.resolve() != p or task not in p.parents:
        raise SystemExit('CL893 owned output path')
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    return {'path': str(p), 'sha256': digest(data)}
def verified(p, pin, kind):
    if not re.fullmatch('[0-9a-f]{64}', pin) or p.resolve(strict=True) != p:
        raise SystemExit('CL893 ' + kind + ' identity')
    fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, 'rb') as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise SystemExit('CL893 ' + kind + ' type')
        raw = stream.read()
    if digest(raw) != pin:
        raise SystemExit('CL893 ' + kind + ' digest mismatch')
    return raw
work = Path('/home/thsxw/cl131/cl308_womd_noise_w1/work')
partitions = {(m, i) for m, n in (('N1',4),('N1b',4),('N2',2)) for i in range(n)}
pins = {
    20261006: ('gates_wave1', '7d791fd8919039bde1728613bf69f70fb9d87d47195900a66a7504e5b5686c8f',
               '48dff7403e9a3895604281c71503143367da27a8372b10679c1b86653a67e7d8'),
    20261007: ('gates_wave1', '88735d965f8792a72d9c8828cf850a0814ea7988cb6ef42c5c00ded51345a423',
               '9069d6b8e87954bf30d196c0dbaaaa1eeb16612516d8c140426451ca37d90037'),
    20261008: ('gates', 'c77eac614fa07e3ed6f09f73b346fbae798df1b2252b70de3742506b76375395',
               'c2bb284b9b8b030148f6e09854872dd2933d26d7add8aa5ed92742b8adb91203')
}
sets, seals, audits = [], {}, {}
for seed, (gate, seal_sha, manifest_sha) in pins.items():
    sp = work / gate / f'SEED_SEAL_{seed}.json'
    mp = work / gate / f'SEED_MANIFEST_{seed}.jsonl'
    seal = json.loads(verified(sp, seal_sha, 'seed seal'))
    raw = verified(mp, manifest_sha, 'seed manifest')
    if (str(seal.get('seed')) != str(seed) or seal.get('passed') is not True
            or seal.get('stub') is not False or seal.get('truth_read') is not False
            or seal.get('manifest_sha256') != manifest_sha):
        raise SystemExit('CL893 seed seal does not bind the accepted manifest')
    metadata, seen, counts = {}, set(), Counter()
    for line in raw.splitlines():
        row = json.loads(line)
        m, i, name = row['method'], row['a'], row['path']
        p = PurePosixPath(name)
        if (str(row['seed']) != str(seed) or (m, i) not in partitions or name in seen
                or p.is_absolute() or '..' in p.parts or '\\' in name
                or p.parts[:3] != (str(seed), m, f'a{i}')
                or not re.fullmatch('[0-9a-f]{64}', row['sha256'])):
            raise SystemExit('CL893 manifest path or partition mismatch')
        seen.add(name)
        counts[row['kind']] += 1
        if row['kind'] in ('HEADER.json', 'INDEX.jsonl'):
            if p.parts != (str(seed), m, f'a{i}', row['kind']) or (m, i, row['kind']) in metadata:
                raise SystemExit('CL893 manifest metadata identity')
            metadata[m, i, row['kind']] = row['sha256']
    if len(seen) != seal['files'] or metadata.keys() != {(m,i,k) for m,i in partitions for k in ('HEADER.json','INDEX.jsonl')}:
        raise SystemExit('CL893 seed manifest count or coverage')
    for m,i in sorted(partitions):
        h, d = metadata[m,i,'HEADER.json'], metadata[m,i,'INDEX.jsonl']
        part = work / 'data' / str(seed) / m / f'a{i}'
        verified(part / 'HEADER.json', h, 'partition header')
        verified(part / 'INDEX.jsonl', d, 'partition index')
        sets.append({'seed': seed, 'method': m, 'a': i, 'header_sha256': h, 'index_sha256': d})
    seals[str(seed)] = seal_sha
    audits[str(seed)] = {'seal': {'path': str(sp), 'sha256': seal_sha},
                         'manifest': {'path': str(mp), 'sha256': manifest_sha}, 'counts': dict(counts)}
result = write('bindings/cl893/CL308_ROOT_30.json', {'purpose': 'CL893 authenticated producer root for A',
                                                     'seed_seals': seals, 'sets': sets})
receipt = write('bindings/cl893/NOISE_ROOT_RECEIPT.json', {'status': 'pass', 'root30': result,
                                                            'three_manifest_bindings': audits})
print(json.dumps({'status': 'pass', 'sets': len(sets), 'receipt': receipt, 'root': result,
                  'manifest_files': {seed: sum(row['counts'].values()) for seed, row in audits.items()}}, sort_keys=True))
PYEOF
