"""PC walk of the actual call chain on synthetic data for the supplementary joint reading (research 11, 2026-12-22).
r2 of chain_join.py: receive_join_r2 (joinx_r2, validate_join_r2), case runner synthetic_join_r5.py on gen05 (seed.json
written by the registered private()).
As chain_stat.py (run once, RESULT PASS), for receive_join.py: calls the real receive_join.receive_once with the real
order/pin checks, real owner_only.py (whoami identity, owner-only DACL on a new exclusive folder, handle holds), real
module loads by digest, the real addendum bytes, real render, real files, index append, response verify and
validate_join, real put of the accepted bytes. Stand-ins, and nothing else:
  * the event folder and the ssh_log folder are new scratch folders under walk_join_<tag>/ (the real ones are
    untouched); a byte copy of ssh_log.py sits beside the scratch ssh_log so its pin check stays real;
  * the 24-fingerprint file and the configuration are the synthetic ones of synthetic_sum2.py;
  * the ssh transport: the exact here-document Python of the rendered request runs in a fresh interpreter through
    synthetic_join_r3.py's case runner (case 'ok') on a fresh copy of the synthetic layout gen02; no network;
  * validate_join.SUPP, after its real load by digest, is set to that case's stand-in folder (the folder the
    synthetic run reports in record.folder).
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/join_supp/chain_join.py <tag>"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import synthetic_sum2 as syn  # noqa: E402
import receive_join_r2 as pc  # noqa: E402

W = HERE / ('walk_join_r2_' + sys.argv[1])
W.mkdir()
(W / 'phase_b').mkdir()
LOG = W / 'phase_b' / 'ssh_log'
LOG.mkdir()
(LOG / 'index.jsonl').write_bytes(b'')
(W / 'phase_b' / 'ssh_log.py').write_bytes((pc.LOG.parent / 'ssh_log.py').read_bytes())
EVENT = W / 'DenseTNT-CL1330-T1-a01-joinx-r2-walk'
CASE = W / 'case'
STAND_IN = str(CASE / 'home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2')
REAL_POINTS = pc.MAIN / 'records/DENSE_FOUR_POINTS24_01.json'
real_checked, real_load = pc.checked, pc.load
calls = []
KEYS = ('joinx', 'joinx_validate', 'joinx_acl')


def checked(path, pin):
    if path == REAL_POINTS:
        assert pin == syn.FP
        return syn.RAW
    return real_checked(path, pin)


def load(path, key, digest):
    m = real_load(path, key, digest)
    if key == 'joinx_validate':
        m.SUPP = STAND_IN
    return m


def transport(cmd, input, capture_output, timeout):
    assert cmd[-2] == 'thsxw@10.4.42.241' and cmd[-1] == 'bash --noprofile --norc -s' and capture_output and \
        timeout == 160
    calls.append(hashlib.sha256(input).hexdigest())
    script = W / ('transport_%d.sh' % len(calls))
    script.write_bytes(input)
    CASE.mkdir()
    p = subprocess.run([sys.executable, '-I', '-B', str(HERE / 'synthetic_join_r5.py'), 'case', 'ok', str(CASE),
                        str(script)], capture_output=True, timeout=600)
    line = [ln for ln in p.stdout.decode('utf8').splitlines() if ln.startswith('CASE ')]
    assert p.returncode == 0 and len(line) == 1
    r = json.loads(line[0][5:])
    return NS(returncode=r['rc'], stdout=r['stdout'].encode('ascii'), stderr=b'')


def fresh():
    for k in KEYS:
        sys.modules.pop(k, None)          # receive_join.load refuses a key already present


flags = dict.fromkeys(pc.FLAGS, True)  # stand-in facts for this synthetic walk only
rows = []
with patch.object(pc, 'EVENT', EVENT), patch.object(pc, 'LOG', LOG), patch.object(pc, 'FP', syn.FP), \
        patch.object(pc, 'checked', checked), patch.object(pc, 'load', load), \
        patch.object(pc, 'configuration', lambda f: syn.CFG), \
        patch.object(pc, 'subprocess', NS(run=transport, TimeoutExpired=pc.subprocess.TimeoutExpired)):
    fresh()
    off = pc.offline()
    rows.append('offline render: request %s bytes %s binding %s' % (off.get('request_sha256'), off.get('bytes'),
                                                                     off.get('binding')))
    fresh()
    bad_flags = dict(flags, code_precheck=False)
    held0 = pc.receive_once(request_sha256=off['request_sha256'], preconditions=bad_flags)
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
    acl = sys.modules['joinx_acl']
    names = sorted(p.name for p in EVENT.iterdir())
    logdir = LOG / ('0001_' + pc.HOST)
    lnames = sorted(p.name for p in logdir.iterdir())
    for p in [EVENT, logdir]:
        acl.private(p, True)
    for p in [EVENT / n for n in names] + [logdir / n for n in lnames]:
        acl.private(p, False)
    stdout = (logdir / 'stdout.txt').read_bytes()
    accepted = (EVENT / 'joinx.json').read_bytes()
    ok = (off.get('request_sha256') == calls[0] and held0 == held == {'hold': 'custody'} and len(calls) == 1 and
          got.get('rc') == 0 and got.get('accepted') == hashlib.sha256(accepted).hexdigest() and
          stdout == b'JOIN ' + accepted + b'\n' and again == {'hold': 'custody'} and
          names == ['joinx.json', 'request.sh', 'sent'] and
          lnames == ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'] and
          (EVENT / 'request.sh').read_bytes() == (logdir / 'request.txt').read_bytes() and
          hashlib.sha256((EVENT / 'request.sh').read_bytes()).hexdigest() == calls[0] and
          len((LOG / 'index.jsonl').read_text('utf8').splitlines()) == 1 and syn.CANARY.encode() not in accepted and
          json.loads(accepted)['binding'] == got.get('binding') == off.get('binding'))
    rows.append('event folder: %s; log folder: %s; owner-only ACL on all of them: checked' % (names, lnames))
    rows.append('transport calls: %d (request %s)' % (len(calls), calls[0] if calls else None))
    rows.append('RESULT: ' + ('PASS' if ok else 'FAIL'))
print('\n'.join(rows))
sys.exit(0 if ok else 1)
