"""CL528: unpack the fetched fixtures into a NEW directory under records, checking each against the SHA that something pins.
usage: python -I s11_unpack_fetch_v1.py FETCH_RECORD NEW_DIR_NAME
Compared: five files against the pins of checker / deploy script; the files that the gate config binds, against the gate config's own maps.
Not compared (no pin exists): the other configs and the g0001 records; their SHA is printed."""
import base64
import gzip
import hashlib
import io
import json
import pathlib
import re
import sys
import tarfile

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
raw = gzip.decompress(base64.b64decode(t.split('BEGIN_TAR\n', 1)[1].split('END_TAR', 1)[0].replace('\n', '')))
root = H / 'records' / sys.argv[2]
root.mkdir()
got = {}
with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
    for m in tar.getmembers():
        parts = pathlib.PurePosixPath(m.name).parts
        assert m.isfile() and not m.name.startswith('/') and '..' not in parts and parts[:2] == ('home', 'thsxw'), m.name
        data = tar.extractfile(m).read()
        p = root.joinpath(*parts)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, 'xb') as f:
            f.write(data)
        got['/' + m.name] = hashlib.sha256(data).hexdigest()
W = '/home/thsxw/wf_train/'
want = {W + a: b for a, b in (
    ('daemon_state.json', 'd1e5a613afe3a6af65b2753d17dfeffebb80b300762db8600cdae3af87ee4e8a'),
    ('frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json', '6afccd1c62bb0be031c5b5b73ce5f009eb35412d64a87624fb07e27e7070514c'),
    ('configs/approved_env_exceptions_142.json', '65cb6ef88a9764423499e543d3ff85fdb31a21c818a8b40d0d2a9d56ad8d9ec2'))}
checker = (H / 'remote/launch_preconditions_v1.py').read_text(encoding='utf-8')
for rel, sha in re.findall(r"\('([\w./-]+\.json)', '([0-9a-f]{64})'\)", checker):
    want[W + rel] = sha
gate = {k: v['value'] for k, v in json.loads((root / (W + 'configs/gate2b_s1_pin.json').lstrip('/')).read_text(encoding='utf-8'))['fields'].items()}
for base, mapping in ((gate['site_pth_bindings']['purelib'], gate['site_pth_bindings']['files']),
                      (gate['site_pth_bindings']['purelib'], gate['bound_import_sha256']),
                      (gate['unitraj_root'], gate['bound_source_sha256'])):
    for rel, sha in mapping.items():
        want['%s/%s' % (base, rel)] = sha
for k in ('upstream_config_yaml', 'method_yaml'):
    want[gate[k]['path']] = gate[k]['sha256']
bad = [p for p, s in want.items() if got.get(p) != s]
for p in sorted(got):
    print('%s %s %s' % ('DIFF' if p in bad else 'SAME' if p in want else 'NOPIN', got[p], p))
print('UNPACKED files=%d compared=%d differences=%d %s' % (len(got), len(want), len(bad), bad))
raise SystemExit(1 if bad else 0)
