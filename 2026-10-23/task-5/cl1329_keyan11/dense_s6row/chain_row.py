"""PC walk of the actual call chain of the S6 whole-row extraction on invented data (research 11, 2026-12-23).
As chain_join_r2.py (run once, RESULT PASS), for receive_row.py: calls the real receive_row.receive_once with the real
order and pin checks, real owner_only.py (identity, owner-only ACL on a new exclusive folder, handle holds), real
module loads by digest, real render, real files, index append, response verify and validate_row, real put of the
accepted bytes.  Stand-ins, and nothing else:
  * the event folder and the ssh_log folder are new scratch folders under walk_row_<tag>/ (the real ones are untouched);
    a byte copy of ssh_log.py sits beside the scratch ssh_log so its pin check stays real;
  * the ssh transport: the exact here-document Python of the rendered request runs in a fresh interpreter through
    synthetic_row.py's case runner (case 'ok') on a new invented folder; no network;
  * validate_row.SOURCE, after its real load by digest, carries the invented files' two digests.
usage (from T5): python -I -B cl1329_keyan11/dense_s6row/chain_row.py <tag>"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import synthetic_row as syn  # noqa: E402
import receive_row as pc  # noqa: E402

W = HERE / ('walk_row_' + sys.argv[1])
W.mkdir()
(W / 'phase_b').mkdir()
LOG = W / 'phase_b' / 'ssh_log'
LOG.mkdir()
(LOG / 'index.jsonl').write_bytes(b'')
(W / 'phase_b' / 'ssh_log.py').write_bytes((pc.LOG.parent / 'ssh_log.py').read_bytes())
EVENT = W / 'DenseTNT-CL1330-T1-a01-s6row-r1-walk'
with tempfile.TemporaryDirectory(dir=str(W)) as tmp:
    RES_PIN, REC_PIN, _ = syn.build(Path(tmp), 'ok')
real_load = pc.load
calls = []
KEYS = ('rowx', 'rowx_validate', 'rowx_acl')


def load(path, key, digest):
    m = real_load(path, key, digest)
    if key == 'rowx_validate':
        m.SOURCE = dict(m.SOURCE, result_sha256=RES_PIN, record_sha256=REC_PIN)
    return m


def transport(cmd, input, capture_output, timeout):
    assert cmd[-2] == 'thsxw@10.4.42.241' and cmd[-1] == 'bash --noprofile --norc -s' and capture_output and \
        timeout == 160
    calls.append(hashlib.sha256(input).hexdigest())
    script = W / ('transport_%d.sh' % len(calls))
    script.write_bytes(input)
    case = W / 'case'
    case.mkdir()
    p = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'synthetic_row.py'), 'case', 'ok', str(case),
                        str(script)], capture_output=True, timeout=600)
    line = [ln for ln in p.stdout.decode('utf8').splitlines() if ln.startswith('CASE ')]
    assert p.returncode == 0 and len(line) == 1
    r = json.loads(line[0][5:])
    assert r['result_pin'] == RES_PIN and r['record_pin'] == REC_PIN
    return NS(returncode=r['rc'], stdout=r['stdout'].encode('ascii'), stderr=b'')


def fresh():
    for k in KEYS:
        sys.modules.pop(k, None)          # receive_row.load refuses a key already present


flags = dict.fromkeys(pc.FLAGS, True)  # stand-in facts for this synthetic walk only
rows = []
with patch.object(pc, 'EVENT', EVENT), patch.object(pc, 'LOG', LOG), patch.object(pc, 'load', load), \
        patch.object(pc, 'subprocess', NS(run=transport, TimeoutExpired=pc.subprocess.TimeoutExpired)):
    fresh()
    off = pc.offline()
    rows.append('offline render: request %s bytes %s binding %s' % (off.get('request_sha256'), off.get('bytes'),
                                                                     off.get('binding')))
    fresh()
    held0 = pc.receive_once(request_sha256=off['request_sha256'], preconditions=dict(flags, precheck=False))
    fresh()
    held = pc.receive_once(request_sha256='0' * 64, preconditions=flags)
    rows.append('precondition false: %s; wrong request digest: %s; event folder created: %s' % (
        held0, held, EVENT.exists()))
    fresh()
    got = pc.receive_once(request_sha256=off['request_sha256'], preconditions=flags)
    rows.append('first call: ' + json.dumps({k: got.get(k) for k in ('n', 'rc', 'accepted', 'bytes', 'binding',
                                                                       'hold')}))
    fresh()
    again = pc.receive_once(request_sha256=off['request_sha256'], preconditions=flags)
    rows.append('second call: %s' % again)
    acl = sys.modules['rowx_acl']
    names = sorted(p.name for p in EVENT.iterdir())
    logdir = LOG / ('0001_' + pc.HOST)
    lnames = sorted(p.name for p in logdir.iterdir())
    for p in [EVENT, logdir]:
        acl.private(p, True)
    for p in [EVENT / n for n in names] + [logdir / n for n in lnames]:
        acl.private(p, False)
    stdout = (logdir / 'stdout.txt').read_bytes()
    accepted = (EVENT / 'rowx.json').read_bytes()
    ok = (off.get('request_sha256') == calls[0] and held0 == held == {'hold': 'custody'} and len(calls) == 1 and
          got.get('rc') == 0 and got.get('accepted') == hashlib.sha256(accepted).hexdigest() and
          stdout == b'ROW ' + accepted + b'\n' and again == {'hold': 'custody'} and
          names == ['request.sh', 'rowx.json', 'sent'] and
          lnames == ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'] and
          (EVENT / 'request.sh').read_bytes() == (logdir / 'request.txt').read_bytes() and
          hashlib.sha256((EVENT / 'request.sh').read_bytes()).hexdigest() == calls[0] and
          len((LOG / 'index.jsonl').read_text('utf8').splitlines()) == 1 and
          json.loads(accepted)['binding'] == got.get('binding') == off.get('binding'))
    rows.append('event folder: %s; log folder: %s; owner-only ACL on all of them: checked' % (names, lnames))
    rows.append('transport calls: %d (request %s)' % (len(calls), calls[0] if calls else None))
    rows.append('RESULT: ' + ('PASS' if ok else 'FAIL'))
print('\n'.join(rows))
sys.exit(0 if ok else 1)
