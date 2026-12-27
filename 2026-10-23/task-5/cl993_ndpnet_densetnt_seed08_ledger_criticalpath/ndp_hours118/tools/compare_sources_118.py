"""Compare the NDPNet source digests read on 118 (s7_check118_03 record, '=== sha' section, paths relative to
/home/thsxw/ndpnet_womd_prep_20261202) with the 133 preparation manifest (prep133/manifest.txt, first line JSON,
'files' keys 'sources/ndpnet/...' and 'sources/shared/...'), and the entry files inside prep133/sources.tar with the
manifest's 'entry/...' digests.

Usage: python -B compare_sources_118.py <manifest.txt> <118 record> <sources.tar> <out.txt>   (refuses to overwrite)
"""
import hashlib
import json
import sys
import tarfile
from pathlib import Path

manifest_path, record_path, tar_path, out = (Path(x) for x in sys.argv[1:5])
manifest = json.loads(manifest_path.read_text(encoding='utf-8').splitlines()[0])['files']
want = {k[len('sources/'):]: v for k, v in manifest.items() if k.startswith(('sources/ndpnet/', 'sources/shared/'))}
lines = record_path.read_text(encoding='utf-8').splitlines()
start = lines.index('=== sha (same suffix set as the 133 manifest)') + 1
got = {}
for x in lines[start:]:
    if x.startswith('==='):
        break
    digest, path = x.split(None, 1)
    got[path.strip()] = digest
res = [f'manifest ndpnet+shared files {len(want)}; 118 files {len(got)}']
same = sorted(p for p in want if got.get(p) == want[p])
differ = sorted(p for p in want if p in got and got[p] != want[p])
only_133 = sorted(set(want) - set(got))
only_118 = sorted(set(got) - set(want))
res += [f'equal {len(same)}', f'differ {len(differ)} {differ}', f'only in 133 manifest {len(only_133)} {only_133}',
        f'only on 118 {len(only_118)} {only_118}']
entry_names = ['entry/shared_actions.py', 'entry/registered_pool.py', 'entry/scenario_descriptor_set.pb', 'entry/womd_roster.py']
with tarfile.open(tar_path) as t:
    for name in entry_names:
        data = t.extractfile(name).read()
        d = hashlib.sha256(data).hexdigest()
        res.append(f'tar {name} {len(data)} B {d} manifest {"EQUAL" if manifest.get(name) == d else "DIFFERS " + str(manifest.get(name))}')
res.append('RESULT ' + ('SOURCES_EQUAL' if not differ and not only_133 else 'SOURCES_NOT_EQUAL'))
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(res) + '\n')
print('\n'.join(res))
