"""Rehearsal on 133 of the recovery side of the launch chain (CPU, stand-ins). Usage: python3 -B rehearse_recover133.py
The unmodified chain133_08.py runs twice at once with the same lock: the old configuration still waiting on the broken NAS
folder (stand-in case P2 from 118) and the recovery configuration on the recovered folder. Stand-in launch and progress
scripts; the real card is only queried with nvidia-smi. Writes under N/dryrun/recover_rehearsal_01 and one rate1h_rehearsal folder."""
import json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = json.loads((HERE / 'reh_template.json').read_text())
N = Path('/var/tmp/thsxw_dense08_root_20261211'); S = N / 'server_waiter'
L, NAS = HERE / 'cases', Path(T['nas_rehearsal_root'])
L.mkdir()
(N / 'dryrun/rate1h_rehearsal_R1').mkdir(exist_ok=False)
base = json.loads((S / 'chain133_reh_C1.json').read_text())
ok = []


def check(name, good, detail=''):
    ok.append(bool(good)); print('PASS' if good else 'FAIL', name, detail, flush=True)


def cfg(tag, handoff, root, cap_after):
    r = L / root; r.mkdir(exist_ok=True)
    c = dict(base, name=tag, log=str(L / (tag + '.log')), handoff_dir=str(handoff), checkpoint_dir=str(r / 'checkpoints'),
             lock_dir=str(r / 'launch08.lock'), runtime_dir=str(r / 'runtime_standin'), interval_s=1, cap_after_s=cap_after,
             launch_args=[str(r / 'runtime_standin'), str(r / 'LAUNCH_COUNT.txt')], read_args=[str(r / 'read_state.txt')],
             rate_target_dir=str(N / 'dryrun/rate1h_rehearsal_R1'))
    (L / (tag + '.json')).write_text(json.dumps(c, indent=2))
    return L / (tag + '.json')


def start(c):
    return subprocess.Popen([sys.executable, '-B', str(S / 'chain133_08.py'), str(c)], stdin=subprocess.DEVNULL)


log = lambda t: (L / (t + '.log')).read_text()
count = lambda r: len((L / r / 'LAUNCH_COUNT.txt').read_text().splitlines()) if (L / r / 'LAUNCH_COUNT.txt').exists() else 0
old = start(cfg('old', NAS / 'P2/orig', 'A', 35)); time.sleep(3)
new = start(cfg('new', NAS / 'P2/final', 'A', 60))
rn, ro = new.wait(timeout=200), old.wait(timeout=200)
check('A1 recovery chain launches once while the old chain waits', rn == 0 and count('A') == 1 and ' LAUNCHED ' in log('new') and ' FIRST_PROGRESS ' in log('new')
      and ' EXIT 0 DONE' in log('new'), 'exit %s count %s' % (rn, count('A')))
check('A2 the old chain never launches and ends by its cap', ro == 6 and 'WAIT handoff absent' in log('old') and ' LOCK ' not in log('old') and ' EXIT 6 CAP' in log('old'), 'exit %s' % ro)
r = start(cfg('again', NAS / 'P2/final', 'A', 60)).wait(timeout=200)
check('N1 lock exists: no second launch', r == 7 and count('A') == 1 and ' LAUNCHED ' not in log('again'), 'exit %s count %s' % (r, count('A')))
r = start(cfg('norec', NAS / 'N3/final', 'B', 4)).wait(timeout=200)
check('N2 recovery refused on 118 (no folder): no launch', r == 6 and count('B') == 0 and not (L / 'B/launch08.lock').exists(), 'exit %s' % r)
w = json.loads((NAS / 'P2/final/handoff.json').read_text())
check('A3 the launched weight is the recovered one (real size)', (L / 'A/checkpoints/last.pt').stat().st_size == w['weight_bytes'] == T['real_weight_bytes'])
real = [str(p) for p in (N / 'launch08.lock', N / 'runtime/full_densetnt_20261008', N / 'ledger_densetnt_20261008', N / 'RATE_1H.json') if p.exists()]
check('X1 real 08 paths absent (before the real launch)', not real, str(real))
print('RESULT', 'PASS' if all(ok) else 'FAIL', len(ok), 'checks')
sys.exit(0 if all(ok) else 1)
