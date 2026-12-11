"""CL436 supplement 12: unpack files that a fetch script of this supplement printed, from the ssh wrapper's log.

usage: f01_unpack.py LOG_NUMBER NAME        e.g. 1707 dev32_s1        writes s12/records/NAME/ (new), never overwrites

Verifies: the log's stdout against the digest in its meta.json, rc 0, every member against the digest computed on 241,
member names relative and inside the new directory.
"""
import base64
import gzip
import hashlib
import io
import json
import pathlib
import re
import sys
import tarfile

S = pathlib.Path(__file__).resolve().parent.parent
T5 = S.parents[1]
LOG = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / ('%04d_10.4.42.241' % int(sys.argv[1]))
OUT = S / 'records' / sys.argv[2]


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


meta = json.loads((LOG / 'meta.json').read_text(encoding='utf-8'))
raw = (LOG / 'stdout.txt').read_bytes()
need(meta['rc'] == 0, 'remote rc %r' % (meta['rc'],))
need(hashlib.sha256(raw).hexdigest() == meta['stdout_sha256'], 'logged stdout digest')
text = raw.decode('utf-8', 'replace').replace('\r\n', '\n')


def section(name):
    m = re.search(r'== %s_BEGIN\n(.*?)\n?== %s_END' % (name, name), text, re.S)
    need(m is not None, 'section absent: ' + name)
    return m.group(1).strip()


want = {m.group(2): m.group(1) for m in re.finditer(r'^([0-9a-f]{64}) [ *](.+)$', section('FILE_SHA'), re.M)}
with tarfile.open(fileobj=io.BytesIO(gzip.decompress(base64.b64decode(section('B64'))))) as t:
    got = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
bad = sorted(k for k in set(want) | set(got)
             if k not in want or k not in got or hashlib.sha256(got[k]).hexdigest() != want[k])
print('log', LOG.name, '| request', meta['request_sha256'], '| stdout', meta['stdout_sha256'])
print('files compared with the digests computed on 241:', len(want), '| different', len(bad), bad[:10])
need(not bad, 'fetched files differ')
need(not OUT.exists(), 'output exists')
for rel in got:
    parts = pathlib.PurePosixPath(rel).parts
    need(not rel.startswith('/') and '..' not in parts and ':' not in rel, 'member name ' + rel)
OUT.mkdir()
for rel in sorted(got):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'xb') as f:
        f.write(got[rel])
    print(want[rel], 's12/records/%s/%s' % (OUT.name, rel))
