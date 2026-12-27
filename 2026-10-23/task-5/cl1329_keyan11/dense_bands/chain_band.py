"""PC walk of the actual call chain of the pooled-band extraction on invented data, all three models (research 11,
2026-12-23).  As chain_row.py (run once, RESULT PASS) for receive_band.py: calls the real receive_band.receive_once with
the real order and pin checks, real owner_only.py (identity, owner-only ACL on a new exclusive folder, handle holds),
real module loads by digest, real render, real files, index append, response verify and validate_band, real put of the
accepted bytes.  Stand-ins, and nothing else:
  * the event folders and the ssh_log folder are new scratch folders under walk_band_<tag>/ (the real ones are
    untouched); a byte copy of ssh_log.py sits beside the scratch ssh_log so its pin check stays real;
  * the ssh transport: the exact here-document Python of the rendered request runs in a fresh interpreter through
    synthetic_bands.py's case runner (case 'ok') on a new invented folder; no network.
usage (from T5): python -I -B cl1329_keyan11/dense_bands/chain_band.py <tag>"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import receive_band as pc  # noqa: E402

W = HERE / ('walk_band_' + sys.argv[1])
W.mkdir()
(W / 'phase_b').mkdir()
LOG = W / 'phase_b' / 'ssh_log'
LOG.mkdir()
(LOG / 'index.jsonl').write_bytes(b'')
(W / 'phase_b' / 'ssh_log.py').write_bytes((pc.LOG.parent / 'ssh_log.py').read_bytes())
calls = []
current = {}


def event(model):
    return W / ('%s-bandx-r1-walk' % pc.PARTS[model][2])


def transport(cmd, input, capture_output, timeout):
    assert cmd[-2] == 'thsxw@10.4.42.241' and cmd[-1] == 'bash --noprofile --norc -s' and capture_output and \
        timeout == 1800
    calls.append(hashlib.sha256(input).hexdigest())
    script = W / ('transport_%d.sh' % len(calls))
    script.write_bytes(input)
    case = W / ('case_%d' % len(calls))
    case.mkdir()
    p = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'synthetic_bands.py'), 'case', current['model'], 'ok',
                        str(case), str(script)], capture_output=True, timeout=900)
    line = [ln for ln in p.stdout.decode('utf8').splitlines() if ln.startswith('CASE ')]
    assert p.returncode == 0 and len(line) == 1
    r = json.loads(line[0][5:])
    return NS(returncode=r['rc'], stdout=r['stdout'].encode('ascii'), stderr=b'')


def fresh():
    for k in list(sys.modules):
        if k.startswith('bandx_'):
            sys.modules.pop(k)          # receive_band.load refuses a key already present


flags = dict.fromkeys(pc.FLAGS, True)  # stand-in facts for this synthetic walk only
rows = []
allok = True
with patch.object(pc, 'event', event), patch.object(pc, 'LOG', LOG), \
        patch.object(pc, 'subprocess', NS(run=transport, TimeoutExpired=pc.subprocess.TimeoutExpired)):
    for i, model in enumerate(('dt', 'ab', 'wf')):
        current['model'] = model
        fresh()
        off = pc.offline(model)
        rows.append('%s offline render: request %s bytes %s binding %s' % (
            model, off.get('request_sha256'), off.get('bytes'), off.get('binding')))
        fresh()
        held0 = pc.receive_once(model=model, request_sha256=off['request_sha256'],
                                preconditions=dict(flags, precheck=False))
        fresh()
        held = pc.receive_once(model=model, request_sha256='0' * 64, preconditions=flags)
        rows.append('%s precondition false: %s; wrong request digest: %s; event folder created: %s' % (
            model, held0, held, event(model).exists()))
        fresh()
        got = pc.receive_once(model=model, request_sha256=off['request_sha256'], preconditions=flags)
        rows.append('%s first call: %s' % (model, json.dumps({k: got.get(k) for k in (
            'n', 'rc', 'accepted', 'bytes', 'binding', 'hold')})))
        fresh()
        again = pc.receive_once(model=model, request_sha256=off['request_sha256'], preconditions=flags)
        rows.append('%s second call: %s' % (model, again))
        acl = sys.modules['bandx_acl']
        E = event(model)
        names = sorted(p.name for p in E.iterdir())
        logdir = LOG / ('%04d_%s' % (i + 1, pc.HOST))
        lnames = sorted(p.name for p in logdir.iterdir())
        for p in [E, logdir]:
            acl.private(p, True)
        for p in [E / n for n in names] + [logdir / n for n in lnames]:
            acl.private(p, False)
        stdout = (logdir / 'stdout.txt').read_bytes()
        accepted = (E / 'bandx.json').read_bytes()
        ok = (off.get('request_sha256') == calls[i] and held0 == held == {'hold': 'custody'} and len(calls) == i + 1 and
              got.get('rc') == 0 and got.get('accepted') == hashlib.sha256(accepted).hexdigest() and
              stdout == b'BAND ' + accepted + b'\n' and again == {'hold': 'custody'} and
              names == ['bandx.json', 'request.sh', 'sent'] and
              lnames == ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'] and
              (E / 'request.sh').read_bytes() == (logdir / 'request.txt').read_bytes() and
              hashlib.sha256((E / 'request.sh').read_bytes()).hexdigest() == calls[i] and
              len((LOG / 'index.jsonl').read_text('utf8').splitlines()) == i + 1 and
              json.loads(accepted)['binding'] == got.get('binding') == off.get('binding'))
        allok &= ok
        rows.append('%s event folder: %s; log folder: %s; owner-only ACL on all of them: checked; %s' % (
            model, names, lnames, 'PASS' if ok else 'FAIL'))
    rows.append('transport calls: %d (%s)' % (len(calls), calls))
    rows.append('RESULT: ' + ('PASS' if allok else 'FAIL'))
print('\n'.join(rows))
sys.exit(0 if allok else 1)
