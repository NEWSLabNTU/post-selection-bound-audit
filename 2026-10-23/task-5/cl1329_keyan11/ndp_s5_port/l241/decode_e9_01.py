"""Own tool (research 11, 2026-12-24): decode the E9.json fetched by fetch_e9_01.sh from its ssh_log record.

Checks the record (host, rc 0, empty stderr, stdout digest as recorded), takes the single base64 line between the
markers, decodes it, and requires the size and SHA-256 to equal both the header line of the same record and the
values receive5.py accepted (2,235,869 bytes, ac384d0f...).  Writes the bytes once to restricted_pc/E9.json beside this
script (refuses to overwrite).  Prints sizes and digests only, never content.
Usage: python decode_e9_01.py <ssh_log number>
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
LOG = HOME.parents[2] / 'cl131_post_seed2_tools/phase_b/ssh_log'
E9_BYTES = 2235869
E9_SHA = 'ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27'
EMPTY = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'


def need(ok, why):
    if not ok:
        raise SystemExit('STOP ' + why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


n = int(sys.argv[1])
folder = LOG / ('%d_10.4.42.241' % n)
m = json.loads((folder / 'meta.json').read_bytes())
need(m['n'] == n and m['rc'] == 0 and m['stderr_sha256'] == EMPTY, 'record')
raw = (folder / 'stdout.txt').read_bytes()
need(sha(raw) == m['stdout_sha256'], 'stdout digest')
lines = raw.decode('ascii').split('\n')
head = [x for x in lines if x.startswith('E9 ')]
need(len(head) == 1 and head[0] == 'E9 %d %s' % (E9_BYTES, E9_SHA), 'header line')
a, b = lines.index('BEGIN_B64'), lines.index('END_B64')
need(b == a + 2 and lines.count('BEGIN_B64') == lines.count('END_B64') == 1, 'markers')
blob = base64.b64decode(lines[a + 1], validate=True)
need(len(blob) == E9_BYTES and sha(blob) == E9_SHA, 'decoded bytes')
out = HOME / 'restricted_pc' / 'E9.json'
out.parent.mkdir(exist_ok=True)
need(not out.exists(), 'target exists')
with open(out, 'xb') as f:
    f.write(blob)
need(sha(out.read_bytes()) == E9_SHA, 'written bytes')
print('E9_PC', out, len(blob), sha(blob), 'record', n, 'stdout', m['stdout_sha256'])
