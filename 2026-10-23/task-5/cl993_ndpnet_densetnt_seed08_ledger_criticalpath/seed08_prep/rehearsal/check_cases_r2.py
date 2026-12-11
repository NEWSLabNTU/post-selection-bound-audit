"""Check the outputs of run_cases.sh against the expectations fixed in ACCEPTANCE_PLAN_SEED08_NDP08 (rows P1-P9, X1-X3, H).
Usage: python -B check_cases.py <case output dir>
Prints one line per check (observed / expected), a line per case and RESULT PASS only if all 19 cases are present and
every check holds. Also applies the P7 and P9 record checks to single-field mutated copies of the c01 records, which must
be flagged.
"""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREP = HERE.parent
OUTD = Path(sys.argv[1])
R = '/home/thsxw/ndpnet_womd_prep_20261202'
C = '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final'
S = '/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store'
G0 = 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'
G1 = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
CASES = ['c01', 'c02', 'c03', 'c04', 'c05', 'c06', 'c07', 'c08', 'c09', 'c10', 'c10b', 'c11', 'c12', 'c13', 'c14', 'c15',
         'c16', 'c17', 'c18']
WAITER_SHA = hashlib.sha256((PREP / 'launcher/ndp08_waiter.py').read_bytes()).hexdigest()
FX = HERE / 'fixture_r2'
EXPECTED_HASHED = sum((FX / n).stat().st_size for n in ('train_seed.py', 'train_womd.py', 'womd_data.py',
                                                        'full_build_receipt.json', 'order_20261008.jsonl')) \
    + (PREP / 'launcher/run_seed08.sh').stat().st_size
rows = []


def check(case, name, observed, expected, ok=None):
    ok = (observed == expected) if ok is None else ok
    rows.append((case, ok))
    print(f'{"OK  " if ok else "FAIL"} {case} {name}: observed {str(observed)[:300]!s} | expected {str(expected)[:200]!s}')


def ts(s):
    s = re.sub(r'(\.\d{6})\d+', r'\1', s.strip())
    return datetime.datetime.fromisoformat(s).timestamp()


def read(cd, name):
    p = cd / name
    return p.read_text(encoding='utf-8', errors='replace') if p.exists() else None


def events(cd):
    t = read(cd, 'waiter.log')
    return None if t is None else [json.loads(x) for x in t.splitlines() if x.strip()]


def names(evs):
    return [e['event'] for e in evs or []]


def first(evs, name):
    hit = [e for e in evs or [] if e['event'] == name]
    return hit[0] if hit else None


def exit_code(evs):
    e = first(evs, 'EXIT')
    return None if e is None else e['code']


def driver_time(cd, text):
    hit = [x for x in (read(cd, 'driver.log') or '').splitlines() if text in x]
    return ts(hit[-1].split()[0]) if hit else None


def in_order(evs, seq):
    pos = [names(evs).index(n) if n in names(evs) else -1 for n in seq]
    return all(p >= 0 for p in pos) and pos == sorted(pos)


def resources_problems(evs):
    out = []
    for stage in ('deploy', 'start'):
        hit = [e for e in evs if e['event'] == 'RESOURCES' and e.get('stage') == stage]
        if len(hit) != 1:
            out.append(f'RESOURCES {stage}: {len(hit)} records')
            continue
        e = hit[0]
        if set(e['available_bytes']) != {'/', '/home', '/mnt/renegade'} or not all(isinstance(v, int) for v in e['available_bytes'].values()):
            out.append(f'{stage} available_bytes {e["available_bytes"]}')
        if set(e['meminfo_kB']) != {'MemTotal', 'MemAvailable', 'SwapFree'}:
            out.append(f'{stage} meminfo {e["meminfo_kB"]}')
        if not isinstance(e['cpu_count'], int) or len(e['gpu']) != 2:
            out.append(f'{stage} cpu {e["cpu_count"]} gpu {e["gpu"]}')
    return out


def evidence_problems(listing, train_log, sup_log):
    out = []
    for f in ('./20261008.log', './20261008.pid', './20261008/gpu_memory.jsonl', './20261008/training_config.json',
              './supervisor.log', './supervisor.pid', './identity.log', './tmp', './cache/torch', './cache/mpl'):
        if not any(x.split()[0] == f for x in listing.splitlines()):
            out.append(f'missing {f}')
    if 'ADAMW_UPDATED' not in train_log:
        out.append('no ADAMW_UPDATED in 20261008.log')
    if not re.search(r'^SEED_COMPLETE ', sup_log, re.M):
        out.append('no SEED_COMPLETE in supervisor.log')
    return out


def common(case, cd, evs, waiter_ran=True):
    if waiter_ran:
        check(case, 'every waiter.log line has time and event', all('time' in e and 'event' in e for e in evs), True)
        ws = first(evs, 'WAITER_START') or {}
        check(case, 'WAITER_START pid/start_ticks/boot recorded', all(ws.get(k) for k in ('pid', 'start_ticks', 'boot')), True)
        check(case, 'waiter bytes = delivered launcher/ndp08_waiter.py', ws.get('waiter_sha256'), WAITER_SHA)
    before = set((read(cd, 'protected_before.txt') or '').splitlines())
    after = set((read(cd, 'protected_after.txt') or '').splitlines())
    changed = sorted((before ^ after))
    check(case, 'formal_06_07 and serial_20261006_20261007: only the driver-written 07 receipt differs',
          [x for x in changed if 'formal_20261007.complete.json' not in x], [])
    fakes = (read(cd, 'fakes_after.txt') or '').split()
    check(case, 'stand-in running processes not signalled', [x for x in fakes if x == 'gone'], [])


def absent(case, cd):
    check(case, 'formal_08 not created', (read(cd, 'formal_08_listing.txt') or '').strip(), 'ABSENT')


def refused(case, cd, evs, code, event, text):
    check(case, 'exit code', exit_code(evs), code)
    e = first(evs, event)
    check(case, f'{event} names "{text}"', e is not None and text in json.dumps(e), True)
    check(case, 'no STARTED', 'STARTED' in names(evs), False)
    absent(case, cd)


def started(case, cd, evs, train='SEED_COMPLETE'):
    check(case, 'exit code', exit_code(evs), 0)
    check(case, 'STARTED recorded', 'STARTED' in names(evs), True)
    sup = read(cd, 'formal_08_supervisor.log') or ''
    check(case, f'runner reached {train}', bool(re.search(rf'^{train} ', sup, re.M)), True)


for case in CASES:
    cd = OUTD / case
    if not cd.is_dir():
        check(case, 'case output present', False, True)
        continue
    evs = events(cd)
    if case == 'c01':
        common(case, cd, evs)
        started(case, cd, evs)
        check(case, 'event order', in_order(evs, ['WAITER_START', 'IDENTITY_AT_DEPLOY_OK', 'RESOURCES', 'WAITING_RECEIPT',
                                                   'RECEIPT_OK', 'GPU1_FREE', 'IDENTITY_OK', 'STARTED', 'EXIT']), True)
        rp = resources_problems(evs)
        check(case, 'P7 resources at deploy and start', rp, [])
        mutated = [e for e in evs if not (e['event'] == 'RESOURCES' and e.get('stage') == 'start')]
        check(case, 'P7 must-fail: start record removed is flagged', bool(resources_problems(mutated)), True)
        idok = first(evs, 'IDENTITY_OK') or {}
        check(case, 'P8 identity: stores 100', idok.get('stores'), 100)
        check(case, 'P8 identity: bytes hashed = bound files + runner', idok.get('bytes_hashed'), EXPECTED_HASHED)
        check(case, 'P8 identity: duration recorded', isinstance(idok.get('seconds'), float), True)
        log = read(cd, 'formal_08_20261008.log') or ''
        env = dict(x[4:].split('=', 1) for x in log.splitlines() if x.startswith('ENV '))
        want = dict(CUDA_VISIBLE_DEVICES=G1, TMPDIR=f'{R}/formal_08/tmp', XDG_CACHE_HOME=f'{R}/formal_08/cache',
                    TORCH_HOME=f'{R}/formal_08/cache/torch', MPLCONFIGDIR=f'{R}/formal_08/cache/mpl',
                    PYTHONPATH=f'{R}/deps', OMP_NUM_THREADS='1', PWD=R)
        check(case, 'P2/P5 training process environment (deploy shell had CUDA_VISIBLE_DEVICES=GPU0)', env, want)
        argv = [x for x in log.splitlines() if x.startswith('ARGV ')]
        check(case, 'P1 training argv', argv, [f'ARGV -u {R}/two_seed_launcher/train_seed.py {S} {C} 20261008 '
                                               f'{R}/formal_08/20261008 --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu'])
        dep = read(cd, 'deploy.out') or ''
        check(case, 'X1 deploy digest gate: three OK lines', len(re.findall(r': OK$', dep, re.M)), 3)
        listing = read(cd, 'formal_08_listing.txt') or ''
        sup = read(cd, 'formal_08_supervisor.log') or ''
        check(case, 'P9 evidence placement', evidence_problems(listing, log, sup), [])
        check(case, 'P9 must-fail: 20261008.log without ADAMW_UPDATED is flagged',
              bool(evidence_problems(listing, log.replace('ADAMW_UPDATED', 'X'), sup)), True)
        idl = json.loads((read(cd, 'formal_08_identity.log') or '{}').splitlines()[0] or '{}')
        cfg = json.loads((HERE / 'rehearsal_config.json').read_text())
        check(case, 'formal_08/identity.log seed, card and digests', (idl.get('seed'), idl.get('gpu'), idl.get('sha256')),
              (20261008, G1, cfg['sha256']))
    elif case == 'c02':
        common(case, cd, evs)
        refused(case, cd, evs, 2, 'REFUSED_IDENTITY_AT_DEPLOY', 'order_20261008.jsonl')
        check(case, 'never waited', 'WAITING_RECEIPT' in names(evs), False)
    elif case == 'c03':
        common(case, cd, evs)
        refused(case, cd, evs, 5, 'IDENTITY_OR_GUARD_FAIL', 'store training-')
        check(case, 'receipt had passed', 'RECEIPT_OK' in names(evs), True)
    elif case == 'c04':
        common(case, cd, evs)
        refused(case, cd, evs, 2, 'REFUSED_IDENTITY_AT_DEPLOY', 'train_womd.py')
    elif case == 'c05':
        common(case, cd, evs)
        refused(case, cd, evs, 2, 'REFUSED_GPU_NOT_GPU1', G0)
    elif case == 'c06':
        common(case, cd, evs)
        refused(case, cd, evs, 4, 'SUPERVISOR_ENDED_WITHOUT_RECEIPT', 'start_ticks')
    elif case == 'c07':
        common(case, cd, evs)
        refused(case, cd, evs, 3, 'RECEIPT_FAIL', 'adam_max_step: 727319')
    elif case == 'c08':
        common(case, cd, evs, waiter_ran=False)
        dep = read(cd, 'deploy.out') or ''
        check(case, 'deploy refused', ('REFUSED' in dep, 'DEPLOY_EXIT 1' in dep), (True, True))
        check(case, 'no launcher directory', (read(cd, 'launcher_dir.txt') or '').strip(), 'absent')
        check(case, 'formal_08 left as it was (empty)', len((read(cd, 'formal_08_listing.txt') or '').splitlines()), 1)
    elif case == 'c09':
        common(case, cd, evs)
        refused(case, cd, evs, 2, 'REFUSED_GUARD', 'seed 20261008 process running')
    elif case == 'c10':
        common(case, cd, evs)
        started(case, cd, evs)
        check(case, 'deploying process group killed', driver_time(cd, 'DEPLOY_KILLED') is not None, True)
        check(case, 'waiter alive after the kill', driver_time(cd, 'WAITER_ALIVE_AFTER_KILL yes') is not None, True)
    elif case == 'c10b':
        common(case, cd, evs)
        check(case, 'waiter killed with the deploying group', driver_time(cd, 'WAITER_ALIVE_AFTER_KILL no') is not None, True)
        check(case, 'no EXIT, no STARTED', ('EXIT' in names(evs), 'STARTED' in names(evs)), (False, False))
        absent(case, cd)
    elif case == 'c11':
        common(case, cd, evs)
        started(case, cd, evs)
        check(case, 'order RECEIPT_OK < GPU1_BUSY < GPU1_FREE < STARTED',
              in_order(evs, ['RECEIPT_OK', 'GPU1_BUSY', 'GPU1_FREE', 'STARTED']), True)
        check(case, 'not started while GPU1 busy', driver_time(cd, 'NOT_STARTED_WHILE_BUSY yes') is not None, True)
        st = first(evs, 'STARTED')
        freed = driver_time(cd, 'GPU1 free (worker ended)')
        check(case, 'STARTED after GPU1 was freed', st is not None and freed is not None and ts(st['time']) > freed, True)
    elif case == 'c12':
        common(case, cd, evs)
        started(case, cd, evs)
        check(case, 'no supervisor-ended refusal', 'SUPERVISOR_ENDED_WITHOUT_RECEIPT' in names(evs), False)
        check(case, 'protected trees identical (receipt predates the snapshot)',
              set((read(cd, 'protected_before.txt') or '').splitlines()) == set((read(cd, 'protected_after.txt') or '').splitlines()), True)
    elif case == 'c13':
        common(case, cd, evs)
        started(case, cd, evs)
        ok = first(evs, 'RECEIPT_OK')
        written = driver_time(cd, 'receipt empty_then_good written')
        check(case, 'RECEIPT_OK only after the content was written', ok is not None and written is not None
              and ts(ok['time']) >= written - 1.0, True)
        check(case, 'no RECEIPT_FAIL', 'RECEIPT_FAIL' in names(evs), False)
    elif case == 'c14':
        common(case, cd, evs)
        started(case, cd, evs)
        check(case, 'order GPU1_FREE < PRE_STEP_START < PRE_STEP_END < IDENTITY_OK < STARTED',
              in_order(evs, ['GPU1_FREE', 'PRE_STEP_START', 'PRE_STEP_END', 'IDENTITY_OK', 'STARTED']), True)
        e = first(evs, 'PRE_STEP_END') or {}
        check(case, 'pre-step rc 0 and output kept', (e.get('rc'), 'PRE_STEP_RAN' in e.get('stdout_tail', '')), (0, True))
    elif case == 'c15':
        common(case, cd, evs)
        refused(case, cd, evs, 6, 'PRE_STEP_DIGEST_MISMATCH', '0000000000')
    elif case == 'c16':
        common(case, cd, evs)
        started(case, cd, evs)
        a, b = first(evs, 'PRE_STEP_START'), first(evs, 'PRE_STEP_TIMEOUT')
        dt = None if not (a and b) else round(ts(b['time']) - ts(a['time']), 2)
        check(case, 'pre-step stopped at its 3 s bound', dt, '2.5..10', ok=dt is not None and 2.5 <= dt <= 10)
    elif case == 'c17':
        common(case, cd, evs)
        started(case, cd, evs, train='FAILED_SEED')
        sup = read(cd, 'formal_08_supervisor.log') or ''
        check(case, 'FAILED_SEED 20261008 1 and no SEED_COMPLETE',
              ('FAILED_SEED 20261008 1' in sup, 'SEED_COMPLETE' in sup), (True, False))
    elif case == 'c18':
        common(case, cd, evs, waiter_ran=False)
        dep = read(cd, 'deploy.out') or ''
        check(case, 'digest check failed and nothing launched',
              ('FAILED' in dep, 'WAITER_LAUNCHED' in dep, 'DEPLOY_EXIT 0' in dep, evs is None), (True, False, False, True))
        absent(case, cd)
by_case = {}
for case, ok in rows:
    by_case.setdefault(case, []).append(ok)
for case in CASES:
    res = by_case.get(case, [False])
    print(f'CASE {case}: {"AS EXPECTED" if all(res) else "NOT AS EXPECTED"} ({sum(res)}/{len(res)} checks)')
print(f'cases present {sum((OUTD / c).is_dir() for c in CASES)}/{len(CASES)}; checks {sum(ok for _, ok in rows)}/{len(rows)}')
print('RESULT', 'PASS' if all(ok for _, ok in rows) and all((OUTD / c).is_dir() for c in CASES) else 'FAIL')
