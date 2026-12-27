"""PC. The conditions of RELEASE_WF_NUPLAN_FORMAL_20261222.md as changed by addenda 01 and 02, then the formal run.
usage: python launch_formal.py WALK_PUMP.json FORMAL_PUMP.json [start]
Reads the stored results of the finished part of the walk (addendum 02), checks that every program is still
the one of acceptance plan r5 with phase142.py as the only exception,
measures free space and the formal roots now. Any item that is not as expected ends here, before the first write.
Without `start` it only checks."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXEC = HERE.parent
sys.path.insert(0, str(HERE))
import pump

W, F = pump.Pump(sys.argv[1]), pump.Pump(sys.argv[2])
REL = EXEC.parent / 'RELEASE_WF_NUPLAN_FORMAL_20261222.md'
SIGNED = 'aba1054e247b06a80b17e628e02cfd1410dba16d7e9d45d7c88b6a5972d96e9e'
PLAN = EXEC / 'ACCEPTANCE_PLAN_r5.md'
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
bad = []


def row(name, seen, want):
    ok = seen == want
    print('%s %s observed=%s expected=%s' % ('PASS' if ok else 'FAIL', name, seen, want), flush=True)
    if not ok:
        bad.append(name)


def text(p):
    raw = Path(p).read_bytes()
    return raw.decode('utf-16' if raw[:2] == b'\xff\xfe' else 'utf-8-sig', 'replace')


def last(p):
    p = Path(p)
    return [x for x in text(p).splitlines() if x.strip()][-1].strip() if p.is_file() else 'no file'


def answer(p):
    return json.loads([x[5:] for x in text(p).splitlines() if x.startswith('JSON ')][0])


row('release text', H(REL), 'e2f1950fd85f4171dd37d7e27f7e9a9466014c3a349cfc6e83c831e0682ac9a2')
for n, h in (('01', '5f133ba25f7f9cf1eb5eeba4aeb259254d7ad4d9d2e96f926beb77900d18a158'),
             ('02', '9c2a3e3f7ba1b7938fce30a86d352381977f118dd69630794053aa5b49e3a321')):
    row('addendum ' + n, H(EXEC.parent / ('RELEASE_ADDENDUM_%s_WF_NUPLAN_20261222.md' % n)), h)
row('signed fields', H(F.c['release']), SIGNED)
# 1. outage fix with a check that can fail
now = H(HERE / 'drive.py')
a, b = answer(EXEC / 'records/outage/new_180.txt'), answer(EXEC / 'records/outage/old_180.txt')
row('1 outage 180 s, drive.py as it is now', [a['drive_sha256'] == now, a['ends'], a['content_equal']],
    [True, dict(receiver='finished', sender='finished'), True])
row('1 the old drive.py hangs', [b['drive_sha256'] != now, 'finished' in b['ends'].values(), b['content_equal']], [True, False, False])
row('1 outbound leg and resend drill', last(EXEC / 'records/walk01/drill_resend_r2.txt'), 'second leg ok: True')
# 2. the part of the walk that is finished, and the two tests of the new phase142.py
row('2 walk: outbound leg, forward 06, return 06', last(W.req / 'accept_part.txt'), 'RESULT PASS')
row('2 the chain waits without a trace', last(W.req / 'card_wait.txt'), 'RESULT PASS')
row('2 the memory block stays', last(W.req / 'card_hold.txt'), 'RESULT PASS')
row('2 must fail, channel', last(W.req / 'neg_channel_newdrive.txt'), 'RESULT PASS')
row('plan r5', H(PLAN), 'a65d41be56848edf5106415ad0358521b2e34969e8c9a53f75f079c88f342a38')
old = {w[1][10:]: w[0] for w in (x.split() for x in text(PLAN).splitlines()) if len(w) == 2 and w[1].startswith('exec/prog/')}
row('2 programs that differ from plan r5', sorted(k for k, v in old.items() if H(HERE / k) != v), ['phase142.py'])
code = "cd %s/service && sha256sum *.py wfsvc/*.py 2>/dev/null\n"
for h in ('142', '241'):
    out = W.until(h, code % W.c['root'][h] + 'echo LISTED\n', 'walked', 'LISTED')
    seen = {w[1]: w[0] for w in (x.split() for x in out.splitlines()) if len(w) == 2 and len(w[0]) == 64}
    want = {k[8:]: hashlib.sha256(v).hexdigest() for k, v in F.files(h).items() if k.startswith('service/') and k.endswith('.py')}
    row('2 programs on %s are the walked ones' % h, {k: seen.get(k) for k in want} == want, True)
# 3. free space and the roots, now
for h, where in (('142', '/tmp3'), ('241', '/home')):
    out = F.until(h, "echo FREE $(df -B1 --output=avail %s | tail -n 1)\n" % where, 'free', 'FREE')
    free = int([x for x in out.splitlines() if x.startswith('FREE')][0].split()[1])
    print('  free on', h, where, '%.0f GB' % (free / 1e9))
    row('3 more than 150 GB on %s %s' % (h, where), free > 150 * 10 ** 9, True)
r = subprocess.run([sys.executable, str(EXEC / 'checks/preflight_formal_pc.py'), sys.argv[2], F.c['release']],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
row('formal roots', [x for x in r.stdout.decode().splitlines() if x.strip()][-1].strip(), 'RESULT PASS')
print('hours per leg', F.c['hours'])
print(time.strftime('%F %T'), 'RESULT', 'PASS' if not bad else 'FAIL ' + '; '.join(bad), flush=True)
if bad:
    sys.exit(1)
if sys.argv[3:] == ['start']:
    F.deploy('142')
    F.deploy('241')
    sys.exit(subprocess.call([sys.executable, '-u', str(HERE / 'run_all.py'), sys.argv[2]]))
