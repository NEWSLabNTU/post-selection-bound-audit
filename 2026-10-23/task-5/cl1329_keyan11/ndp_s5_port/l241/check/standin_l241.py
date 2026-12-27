"""PC stand-in for the p00 probe tooling (research 11, 2026-12-22).  Not a test of the package or of 241.
  python -I -B standin_l241.py <out folder name>
Builds stand-in roots named like the p00 root under ./<out>/, with the REAL package rec5.py, the draft
probe/child5.py and a stub code/entry5.py (records via rec5, then calls Bundle5.isolate_exactly, which the probe
wraps).  No Landlock on Windows, so every 'must be refused' check comes back allowed or as another error and the
lanes must end with 8; what is tested here is the probe's own mechanics:
  T1  three lanes at once: each writes 'probe' (14 checks) and 'probe_end' with peers_settled true, exits 8, and
      the stub's code after isolate_exactly (return 0) is never reached;
  T2  lane A again in the same root: the records refuse it, entry returns 2 (no probe line added);
  T3  probe raising (no peer lane, so no peer bucket): one 'probe_error' line, exit 9;
  T4  launcher: a copy of outer_probe.py with only OUTER_SHA set to a stand-in outer that makes the same Popen call
      as outer5.py; the started child is probe/child5.py, exit record rc 8;
  T5  launcher refuses a Popen call that differs from the expected one (no child, no exit record).
Prints one line per test and RESULT: PASS only if all five hold."""
import hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
L241 = HERE.parent
REC5 = L241.parent / 'nl04' / 'code' / 'rec5.py'
NAME = 'cl1330_ndp_s5_E9-S5-125705-p00'
PY = sys.executable

STUB = r'''
import os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
if not hasattr(os, 'sched_getaffinity'):
    os.sched_getaffinity = lambda pid: {0}
LANES = __LANES__
class Bundle5:
    def __init__(self):
        self.opened = False
    def isolate_exactly(self, paths):
        self.opened = True
        return True
    def peak_bytes(self):
        return 1
def run(root, grant, package, lane, dry=False):
    import rec5
    rec = rec5.Recorder(root, lane, LANES, 'ctx')
    try:
        rec.prepare()
    except BaseException:
        return 2
    b = Bundle5()
    need = b.isolate_exactly(('x',))
    rec.log('after_isolate_reached')
    return 0
'''

OUTER_STANDIN = r'''
import json, os, subprocess, sys, time
from pathlib import Path
root, grant, package, lane = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
exit_file = root / 'admin' / (lane + '.exit.json')
fd = os.open(exit_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
child_out = open(root / 'admin' / (lane + '.child.txt'), 'xb')
args = [sys.executable, '-I', '-B', str(root / 'code/entry5.py'), str(root), grant, package, lane]
if os.environ.get('STANDIN_BAD') == '1':
    args = args[:2] + args[3:]
p = subprocess.Popen(args, cwd=str(root), stdin=subprocess.DEVNULL, stdout=child_out, stderr=subprocess.STDOUT)
rc = p.wait()
child_out.close()
os.write(fd, (json.dumps(dict(lane=lane, rc=rc), sort_keys=True) + '\n').encode())
os.close(fd)
'''


def make_root(base, lanes):
    root = base / NAME
    for d in ('code', 'admin', 'restricted/packets', 'probe'):
        (root / d).mkdir(parents=True)
    shutil.copyfile(REC5, root / 'code' / 'rec5.py')
    (root / 'code' / 'entry5.py').write_text(STUB.replace('__LANES__', repr(lanes)), encoding='utf-8')
    shutil.copyfile(L241 / 'probe' / 'child5.py', root / 'probe' / 'child5.py')
    return root


def lines(root, lane):
    p = root / 'admin' / (lane + '.log.jsonl')
    return [json.loads(x) for x in p.read_text(encoding='utf-8').splitlines()] if p.exists() else []


def child(root, lane):
    return subprocess.Popen([PY, '-I', '-B', str(root / 'probe' / 'child5.py'), str(root), 'g', 'p', lane],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def main(out):
    base = HERE / out
    assert not base.exists()
    lanes3 = {'A': (1, 4, 5, 6, 7, 8, 9), 'B': (2, 10, 11, 12, 13, 14, 15), 'C': (3, 16, 17, 18, 19, 0)}
    res = {}
    # T1
    root = make_root(base / 't1', lanes3)
    t0 = time.monotonic()
    ps = {L: child(root, L) for L in 'ABC'}
    rcs = {L: p.wait(timeout=600) for L, p in ps.items()}
    outs = {L: ps[L].stdout.read().decode('utf-8', 'replace')[-300:] for L in ps}
    ok1 = all(rc == 8 for rc in rcs.values())
    for L in 'ABC':
        ev = [x['t'] for x in lines(root, L)]
        pr = [x for x in lines(root, L) if x['t'] == 'probe']
        pe = [x for x in lines(root, L) if x['t'] == 'probe_end']
        ok1 = ok1 and ev == ['probe', 'probe_end'] and len(pr[0]['checks']) == 14 and pe[0]['peers_settled'] is True
        ok1 = ok1 and pr[0]['peers_ready'] is True and pr[0]['ok'] is False
    res['T1'] = dict(ok=ok1, rcs=rcs, seconds=round(time.monotonic() - t0, 1),
                     checks_A=[c[:3] for c in [x for x in lines(root, 'A') if x['t'] == 'probe'][0]['checks']],
                     tails={L: outs[L] for L in outs if outs[L]})
    # T2
    before = (root / 'admin' / 'A.log.jsonl').read_bytes()
    p = child(root, 'A')
    rc = p.wait(timeout=120)
    res['T2'] = dict(ok=rc == 2 and (root / 'admin' / 'A.log.jsonl').read_bytes() == before, rc=rc)
    # T3
    root3 = make_root(base / 't3', {'A': tuple(range(20))})
    p = child(root3, 'A')
    rc = p.wait(timeout=120)
    ev = [x['t'] for x in lines(root3, 'A')]
    res['T3'] = dict(ok=rc == 9 and ev == ['probe_error'], rc=rc, events=ev)
    # T4 and T5
    outer_src = OUTER_STANDIN.encode('utf-8')
    probe_src = (L241 / 'probe' / 'outer_probe.py').read_text(encoding='utf-8')
    real_sha = '3f9f711c46c1e502edca8c2c018b3b97fd89b425e0c589586a29928c744354dc'
    assert probe_src.count(real_sha) == 1
    for tag, bad in (('T4', '0'), ('T5', '1')):
        r = make_root(base / tag.lower(), lanes3)
        (r / 'code' / 'outer5.py').write_bytes(outer_src)
        (r / 'probe' / 'outer_probe.py').write_text(
            probe_src.replace(real_sha, hashlib.sha256(outer_src).hexdigest()), encoding='utf-8')
        env = dict(os.environ, STANDIN_BAD=bad)
        ps = {L: subprocess.Popen([PY, '-I', '-B', str(r / 'probe' / 'outer_probe.py'), str(r), 'g', 'p', L],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env) for L in 'ABC'}
        rcs = {L: q.wait(timeout=600) for L, q in ps.items()}
        tail = ps['A'].stdout.read().decode('utf-8', 'replace')[-200:]
        if bad == '0':
            ex = {L: json.loads((r / 'admin' / (L + '.exit.json')).read_text()) for L in 'ABC'}
            ok = all(rcs[L] == 0 and ex[L]['rc'] == 8 and [x['t'] for x in lines(r, L)] == ['probe', 'probe_end']
                     for L in 'ABC')
            res[tag] = dict(ok=ok, launcher_rcs=rcs, exit_rcs={L: ex[L]['rc'] for L in ex})
        else:
            ok = all(rc != 0 for rc in rcs.values()) and not any(lines(r, L) for L in 'ABC') and \
                'AssertionError' in tail
            res[tag] = dict(ok=ok, launcher_rcs=rcs, exit_records=sorted(p.name for p in (r / 'admin').glob('*.exit.json')),
                            tail=tail[-120:])
    for k, v in res.items():
        print(k, json.dumps(v, sort_keys=True))
    print('RESULT: PASS' if all(v['ok'] for v in res.values()) else 'RESULT: FAIL')


if __name__ == '__main__':
    main(sys.argv[1])
