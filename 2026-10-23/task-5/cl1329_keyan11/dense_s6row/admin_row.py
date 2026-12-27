"""Administrative check of s6row-r1 (research 11, 2026-12-23).  Prints file names, digests and presence only: never a
count, rate, band, tier label or any other value of the row.
Checks: event and log folders hold exactly the expected files, all owner-only (owner_only.py); sha256(rowx.json) is
the accepted digest; b'ROW ' + rowx.json + b'\\n' is the logged stdout and its digest; request.sh equals request.txt
and the sent digest; stderr empty; meta rc 0; validate_row accepts; extraction, attempt, binding and source record.
Presence per item: for each seed and the pooled row, whether each field is present, hidden by the small-cell rule
(None) or suppressed (bands).  usage (from T5): python -I -B cl1329_keyan11/dense_s6row/admin_row.py <accepted sha256>"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

T = Path(r'D:\Codex\2026-10-23\task-5')
HERE = T / 'cl1329_keyan11/dense_s6row'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
accepted = sys.argv[1]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def module(path, key, pin):
    src = path.read_bytes()
    assert sha(src) == pin
    spec = importlib.util.spec_from_file_location(key, path)
    m = importlib.util.module_from_spec(spec)
    exec(compile(src, str(path), 'exec'), m.__dict__)
    return m


acl = module(T / 'cl1330_keyan10/t1/exit_custody/owner_only.py', 'acl_admin',
             '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064')
v = module(HERE / 'validate_row.py', 'validate_admin', 'df5769adbf53dc6a5f0f0f37d1d9e150178c553647f81ce64d38e92591ffcbc2')
rows = []


def line(name, observed, expected):
    rows.append((name, observed == expected, observed, expected))


E = HERE / 'DenseTNT-CL1330-T1-a01-s6row-r1'
L = LOG / '11237_10.4.42.241'
ev = sorted(p.name for p in E.iterdir())
lg = sorted(p.name for p in L.iterdir())
line('event files', ev, ['request.sh', 'rowx.json', 'sent'])
line('log files', lg, ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'])
private = []
for p, folder in [(E, True), (L, True)] + [(E / x, False) for x in ev] + [(L / x, False) for x in lg]:
    try:
        acl.private(p, folder)
        private.append(True)
    except Exception:
        private.append(False)
line('owner-only ACL on 2 folders and %d files' % (len(ev) + len(lg)), all(private), True)
body = (E / 'rowx.json').read_bytes()
meta = json.loads((L / 'meta.json').read_bytes())
req = (E / 'request.sh').read_bytes()
line('sha256(rowx.json)', sha(body), accepted)
line('stdout.txt equals ROW + rowx.json + newline', (L / 'stdout.txt').read_bytes() == b'ROW ' + body + b'\n', True)
line('meta stdout_sha256', meta['stdout_sha256'], sha(b'ROW ' + body + b'\n'))
line('meta rc', meta['rc'], 0)
line('stderr bytes', len((L / 'stderr.txt').read_bytes()), 0)
line('request.sh equals request.txt', req == (L / 'request.txt').read_bytes(), True)
line('sent equals sha256(request)', (E / 'sent').read_bytes().decode('ascii'), sha(req))
line('meta request_sha256 / n', [meta['request_sha256'], meta['n']], [sha(req), 11237])
r = json.loads(body)
g = r['groups']
line('validate_row accepts', v.accepted(g), True)
line('extraction / attempt / binding', [r['extraction'], r['attempt'], r['binding']],
     ['DenseTNT-CL1330-T1-a01-s6row-r1', 'DenseTNT-CL1330-T1-a01',
      'ca7768854f0a08164aa440d38d0eb15398ad830e32848429ae35764a7c0e292f'])
line('source record', {k: g['source'][k] for k in v.SOURCE}, v.SOURCE)


def have(x):
    return 'present' if x is not None else 'hidden'


def band(iv):
    if iv is None:
        return 'absent'
    return {m: ('suppressed' if x == {'suppressed': True} else ('present' if x['band'] is not None else 'none'))
            for m, x in iv.items()}


for name, okk, obs, exp in rows:
    print('%s | %s | observed %s | expected %s' % ('ok' if okk else 'MISMATCH', name, obs, exp))
print('times', meta['start'], meta['end'], '| request', sha(req), '| bytes', len(body))
for s in sorted(g['seeds']):
    x = g['seeds'][s]
    cells = {c: sorted(k for k, val in x['cells'][c].items() if val is None) for c in x['cells']}
    print('seed %s: tier %s; switched share %s; hidden fields per cell %s; donor sides %s; empty-pool count %s; '
          'bands %s; suppressed markers %d' % (
              s, have(x['tier']), have(x['switch_share']['value']), cells,
              {side: have(x['donor'][side]['TV']) for side in x['donor']}, have(x['scalars']['empty_pool_windows']),
              band(x['intervals']), len(x['suppressed'])))
p = g['pooled']
print('pooled: tier %s; seed qualifier %s; K range %s; hidden fields per cell %s; donor sides %s; bands %s; '
      'suppressed markers %d; label %s' % (
          have(p['tier']), have(p['seed_qualifier']), have(p['K_seed_range']),
          {c: sorted(k for k, val in p['cells'][c].items() if val is None) for c in p['cells']},
          {side: have(p['donor'][side]['TV']) for side in p['donor']}, band(p['intervals']), len(p['suppressed']),
          have(p['label'])))
print('RESULT: ' + ('PASS' if all(x[1] for x in rows) else 'FAIL'))
