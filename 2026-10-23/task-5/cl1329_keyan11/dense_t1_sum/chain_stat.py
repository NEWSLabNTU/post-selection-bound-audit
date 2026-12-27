"""PC walk of the actual call chain on synthetic data for the status export (research 11, 2026-12-22).
As chain_sum2.py (run once 19:0x, RESULT PASS), for receive_stat.py: calls the real receive_stat.receive_once with
real order/pin checks, real owner_only.py (whoami identity, owner-only DACL on a new exclusive folder, handle holds),
real module loads by digest, real render, real files, index append, response verify and validate_stat, real put of
the accepted bytes. Stand-ins, and nothing else:
  * the event folder and the ssh_log folder are new scratch folders under walk_stat_<tag>/ (the real ones are
    untouched); a byte copy of ssh_log.py sits beside the scratch ssh_log so its pin check stays real;
  * the 24-fingerprint file and the configuration are the synthetic ones of synthetic_sum2.py;
  * the ssh transport: the exact here-document Python of the rendered request runs in memory against the fake Linux
    with the synthetic files of synthetic_stat.py. No network, no remote interpreter.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/chain_stat.py <tag>"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import synthetic_stat as st
syn = st.syn
pc = st.pc
W = HERE / ('walk_stat_' + sys.argv[1])
W.mkdir()
(W / 'phase_b').mkdir()
LOG = W / 'phase_b' / 'ssh_log'
LOG.mkdir()
(LOG / 'index.jsonl').write_bytes(b'')
(W / 'phase_b' / 'ssh_log.py').write_bytes((pc.LOG.parent / 'ssh_log.py').read_bytes())
EVENT = W / 'DenseTNT-CL1330-T1-a01-statx-walk'
REAL_POINTS = pc.MAIN / 'records/DENSE_FOUR_POINTS24_01.json'
real_checked = pc.checked
calls = []
KEYS = ('statx', 'statx_validate', 'statx_acl')


def checked(path, pin):
    if path == REAL_POINTS:
        assert pin == syn.FP
        return syn.RAW
    return real_checked(path, pin)


def transport(cmd, input, capture_output, timeout):
    assert cmd[-2] == 'thsxw@10.4.42.241' and cmd[-1] == 'bash --noprofile --norc -s' and capture_output and timeout == 160
    calls.append(hashlib.sha256(input).hexdigest())
    rc, so = st.run(st.BLOBS, script=input)
    return NS(returncode=rc, stdout=so, stderr=b'')


def fresh():
    for k in KEYS:
        sys.modules.pop(k, None)          # receive_stat.load refuses a key already present


flags = dict.fromkeys(pc.FLAGS, True)  # stand-in facts for this synthetic walk only
rows = []
with patch.object(pc, 'EVENT', EVENT), patch.object(pc, 'LOG', LOG), patch.object(pc, 'FP', syn.FP), \
        patch.object(pc, 'checked', checked), patch.object(pc, 'configuration', lambda f: syn.CFG), \
        patch.object(pc, 'subprocess', NS(run=transport, TimeoutExpired=pc.subprocess.TimeoutExpired)):
    fresh()
    off = pc.offline()
    rows.append('offline render: request %s bytes %s binding %s' % (off.get('request_sha256'), off.get('bytes'),
                                                                     off.get('binding')))
    fresh()
    held = pc.receive_once(request_sha256='0' * 64, preconditions=flags)
    rows.append('wrong request digest: %s, event folder created: %s' % (held, EVENT.exists()))
    fresh()
    got = pc.receive_once(request_sha256=off['request_sha256'], preconditions=flags)
    rows.append('first call: ' + json.dumps({k: got.get(k) for k in ('n', 'rc', 'accepted', 'bytes', 'binding', 'hold')}))
    fresh()
    again = pc.receive_once(request_sha256=off['request_sha256'], preconditions=flags)
    rows.append('second call: %s' % again)
    acl = sys.modules['statx_acl']
    names = sorted(p.name for p in EVENT.iterdir())
    logdir = LOG / ('0001_' + pc.HOST)
    lnames = sorted(p.name for p in logdir.iterdir())
    for p in [EVENT, logdir]:
        acl.private(p, True)
    for p in [EVENT / n for n in names] + [logdir / n for n in lnames]:
        acl.private(p, False)
    stdout = (logdir / 'stdout.txt').read_bytes()
    accepted = (EVENT / 'statx.json').read_bytes()
    ok = (off.get('request_sha256') == calls[0] and held == {'hold': 'custody'} and len(calls) == 1 and
          got.get('rc') == 0 and got.get('accepted') == hashlib.sha256(accepted).hexdigest() and
          stdout == b'STAT ' + accepted + b'\n' and again == {'hold': 'custody'} and
          names == ['request.sh', 'sent', 'statx.json'] and
          lnames == ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'] and
          (EVENT / 'request.sh').read_bytes() == (logdir / 'request.txt').read_bytes() and
          hashlib.sha256((EVENT / 'request.sh').read_bytes()).hexdigest() == calls[0] and
          len((LOG / 'index.jsonl').read_text('utf8').splitlines()) == 1 and syn.CANARY.encode() not in accepted)
    rows.append('event folder: %s; log folder: %s; owner-only ACL on all of them: checked' % (names, lnames))
    rows.append('transport calls: %d (request %s)' % (len(calls), calls[0] if calls else None))
    rows.append('RESULT: ' + ('PASS' if ok else 'FAIL'))
print('\n'.join(rows))
sys.exit(0 if ok else 1)
