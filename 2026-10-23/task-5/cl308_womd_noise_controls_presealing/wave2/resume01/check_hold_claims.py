"""The claims the two hold-script reviews left unverified.  Offline; criteria written before the remote reading.

usage: check_hold_claims.py FETCH_OUTPUT     (a saved output of fetch_hold_state.py, in records/)
  - admission.py and sandbox.sh on 241 are the manifest's, and neither mentions STOP nor sends a signal;
    the only YIELD write in admission.py follows the training and disk reasons, never a STOP file;
  - the string that makes s87 refuse (exit 5) is absent from the live stages.log, and stage.sh writes that shape;
  - the hold file is absent and the status directory is writable, so a create would not fail for those reasons;
  - pos and seal test STOP before writing anything; accept does not test it (disclosed effects).
Exit 1 on any difference.
"""
import hashlib
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R, C = W / 'records', W.parent
raw = (R / sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
P = {'admission.py': C / 'wave1' / 'code' / 'admission.py', 'sandbox.sh': C / 'wave2_plan' / 'proposed' / 'sandbox.sh',
     'stage.sh': C / 'wave1' / 'code' / 'stage.sh', 'cl308_gpu.py': C / 'wave1' / 'code' / 'cl308_gpu.py'}
src = {k: p.read_text(encoding='utf-8').replace('\r', '') for k, p in P.items()}
results = []


def check(name, got, want):
    results.append(got == want)
    print('%s %s%s' % ('PASS' if got == want else 'DIFFERENT', name, '' if got == want else ' got %r want %r' % (got, want)))


d = dict(re.findall(r'^D (\S+) ([0-9a-f]{64})$', raw, re.M))
for k, p in P.items():
    check('local %s = manifest' % k, hashlib.sha256(p.read_bytes()).hexdigest(), manifest[k])
for k in ('admission.py', 'sandbox.sh'):
    check('%s on 241 = manifest' % k, d.get(k), manifest[k])
    check('%s has no STOP' % k, 'STOP' in src[k], False)
    check('%s sends no signal' % k, re.findall(r'os\.kill|killpg|send_signal|\bkill\b', src[k]), [])
a = src['admission.py']
check('reasons for YIELD: training, /home only', re.findall(r"reasons\.append\('(\S+)", a.split("if kind == 'monitor':")[1]),
      ['training', '/home'])
check('YIELD is written only under those reasons', a.count("open(S + '/YIELD'"), 1)
check('stage.sh writes the refused shape', 'echo "$(date -Ins) $NAME start mode=$MODE" >> "$S/stages.log"' in src['stage.sh'], True)


def body(fn):
    return src['cl308_gpu.py'].split('\ndef %s(' % fn)[1].split('\ndef ')[0]


check('pos: require comes before any write',
      0 < body('cmd_pos').find('require(') < min(body('cmd_pos').find('makedirs'), body('cmd_pos').find('append_line')), True)
check('seal: require comes before any write', 0 < body('cmd_seal').find('require(') < body('cmd_seal').find('write'), True)
check('accept: no require', 'require(' in body('cmd_accept'), False)
check('live seal-start lines', re.findall(r'^SEAL_START_LINES (\d+) rc=(\d+)$', raw, re.M), [('0', '1')])
check('hold absent', re.findall(r'^HOLD (\w+)', raw, re.M), ['absent'])
check('status directory writable', re.findall(r'^STATUS_DIR (\S+)$', raw, re.M), ['writable'])
check('no STOP or YIELD', re.findall(r'^STOPS (\d+)$', raw, re.M), ['0'])
print('checks %d, different %d' % (len(results), results.count(False)))
print('not compared: bwrap itself; a real create in that directory (none is made); the transport of s87 (not sent)')
sys.exit(0 if all(results) else 1)
