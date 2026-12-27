"""Stand-in test of the files made by make_set.py on the PC: file carrying, waiting for memory, continuation, stops, diagnosis, release files.
usage: python -B test_set.py SET_DIR TAG LEDGER_PROGRAM.py BASH_EXE WORK_DIR(new) [CARRIED]          Nothing touches a server or a card."""
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CARRIED = int(sys.argv[6]) if len(sys.argv) > 6 else 0          # files of this seed that are new on the server
S, TAG, PROG, BASH, W = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve(), sys.argv[4], Path(sys.argv[5]).resolve()
W.mkdir(parents=True)
sha = lambda b: hashlib.sha256(b).hexdigest()
ok = []
RP, RE = '/home/thsxw/mtr_eval_118_20261212/prod_r1', '/home/thsxw/mtr_eval_118_20261212'
LAB = '/home/thsxw/labdrive_home/mtr_formal/nuplan/'
RPY = '/home/thsxw/cl820/cl823/venv/bin/python'
CHECKS, PROD, DIAG = 'checks_gpu1_%s_w2' % TAG, 'prod_%s_gpu1' % TAG, 'diag_64_%s_w2' % TAG


ORDER = [x.split() for x in (S / 'jobs' / CHECKS / 'ORDER.txt').read_text().splitlines()]
PAIRS = [x.split() for x in (S / 'jobs' / CHECKS / 'PAIRS.txt').read_text().splitlines()]
NEW, MIB = [x[0] for x in ORDER], {x[0]: x[2] for x in ORDER}


def check(name, good, note=''):
    ok.append(bool(good))
    print('PASS' if good else 'FAIL', name, note)


posix = lambda p: subprocess.run([BASH, '-c', 'cygpath -u "$1"', 'x', str(p)], capture_output=True, text=True).stdout.strip()


def sh(path, *a):
    return subprocess.run([BASH, '--noprofile', '--norc', posix(path)] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace')


def local(text, root):
    """The script with the server folders moved below root, the program replaced by the stub and the pauses taken out."""
    r = posix(root)
    for a, b in (('PY=' + RPY, 'PY="bash %s/stub.sh"' % r), (RP, r + '/prod_r1'), (RE, r), (LAB, r + '/lab/'), (RPY, 'bash %s/stub.sh' % r)):
        text = text.replace(a, b)
    return re.sub(r'(?m)^(\s*)sleep (60|10|100)\b', r'\1sleep 0', text).replace('PAUSE=60', 'PAUSE=0').replace('flock -n 9 ||', 'true ||').replace('sleep 10;', 'sleep 0;').replace('sleep 60;', 'sleep 0;').replace('nice -n 10 ', '')


# the stub stands for every python call: a list of exit codes for supervise, 0 for the others, and it writes what the next step looks for
STUB = r'''#!/bin/bash
R=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
A="$*"
echo "$PYTHONHASHSEED|$CUDA_VISIBLE_DEVICES|$A" >> $R/calls
case "$A" in
 *supervise*) N=$(( $(cat $R/count 2>/dev/null || echo 0) + 1 )); echo $N > $R/count; RC=$(sed -n "${N}p" $R/codes); RC=${RC:-0}
   J=$(echo "$A" | sed 's/.*--job [^ ]*\/\([^ /]*\)\.json .*/\1/'); if [ $RC = 0 ]; then for D in lab/eval_4090_checks_20261212 lab/ledgers_4090_20261212; do mkdir -p $R/$D/$J; echo x > $R/$D/$J/LEDGER.jsonl; done; fi; exit $RC;;
 *count_over*) cat $R/over 2>/dev/null || echo 3;;
 *diag_float64_*) N=$(( $(cat $R/dcount 2>/dev/null || echo 0) + 1 )); echo $N > $R/dcount; RC=$(sed -n "${N}p" $R/dcodes 2>/dev/null); exit ${RC:-0};;
 *judge_k4*) if [ -f $R/k4 ] || [ ! -f "$(echo "$A" | sed 's/.*judge_k4.py \([^ ]*\) .*/\1/;s/K4f.json/K4f.rc/')" ]; then exit 1; fi; echo x > "${A##* }"; exit 0;;
 *full_compare_r2*) exit $(cat $R/full 2>/dev/null || echo 0);;
 *listed_count*) cat $R/listed 2>/dev/null || echo 7 3;;
 *readback_ledger*) exit $(cat $R/rb 2>/dev/null || echo 0);;
 *judge_float64*) exit $(cat $R/judge 2>/dev/null || echo 0);;
esac
exit 0
'''


def site(name, codes, **more):
    root = W / name
    for d in ('payload', 'prod_r1/payload', 'prod_r1/tools', 'prod_r1/log', 'prod_r1/jobs', 'prod_r1/chain_r3/tools', 'lab/eval_4090_checks_20261212'):
        (root / d).mkdir(parents=True)
    (root / 'stub.sh').write_bytes(STUB.encode())
    (root / 'codes').write_bytes(('\n'.join(map(str, codes)) + '\n').encode())
    for k, v in more.items():
        (root / k).write_bytes((str(v) + '\n').encode())
    for x in ('cert_off', 'formal_batch64'):
        if 'gpu1_%s_%s' % (x, TAG) in NEW:
            continue
        d = root / 'lab/eval_4090_checks_20261212' / ('gpu1_%s_%s' % (x, TAG))
        d.mkdir()
        (d / 'LEDGER.jsonl').write_bytes(b'x\n')
    return root


def unpack(root, which):              # noqa
    """Only the part of a start script that makes folders and writes files."""
    text = (S / 'start' / which).read_text(encoding='utf-8')
    body = text[text.index('\nmkdir ', text.index('test ! -e ctl/')) if 'mkdir -p release' not in text else text.index('\nmkdir -p release'):text.index('\nsetsid ')]
    f = root / ('unpack_%s' % which)
    f.write_bytes(('set -eu\nP=%s/prod_r1\ncd $P\n%s\n' % (posix(root), body)).encode())
    return sh(f)


def run(root, script, *a):
    f = root / Path(script).name
    text = local((root / 'prod_r1' / script).read_text(encoding='utf-8'), root)
    f.write_bytes(text.encode())
    return sh(f, *a)


calls = lambda root: (root / 'calls').read_text(encoding='utf-8').splitlines()

seed = json.loads(PROG.parents[1].joinpath('jobs', 'gpu1_formal_off_%s.json' % TAG).read_text(encoding='utf-8'))['seed']
LOCK, PATTERN = threading.Lock(), {}


def fill(root, which):
    """What unpack leaves, copied from one site where it ran."""
    with LOCK:
        if which not in PATTERN:
            t = site('pattern_' + which[:-3], [])
            if unpack(t, which).returncode:
                raise SystemExit('pattern ' + which)
            PATTERN[which] = t
    shutil.copytree(PATTERN[which] / 'prod_r1', root / 'prod_r1', dirs_exist_ok=True)


def checks():
    r = site('checks_good', [4, 4, 0, 0, 0])
    p = unpack(r, 'START_CHECKS_%s.sh' % TAG.upper())
    check('check files land with their digests', p.returncode == 0 and 'FILES_OK %d' % (3 + len(NEW) + 7 + 4 + CARRIED) in p.stdout, p.stdout.strip()[-60:] + p.stderr[-200:])
    p2 = unpack(r, 'START_CHECKS_%s.sh' % TAG.upper())
    check('a second send stops', p2.returncode != 0)
    p = run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS)
    c = calls(r)
    sup = [x for x in c if 'supervise' in x]
    check('two memory refusals are waited for, then every job runs once', len(sup) == 2 + len(NEW) and p.stdout.count(' rc 0') == len(NEW) + len(PAIRS), '%d supervise calls' % len(sup))
    check('seed, card and increment reach every job', all(x.startswith('%d|GPU-911e7491' % seed) and x.endswith('--gpu-increment-mib ' + MIB[re.search(r'/([^/ ]+)\.json ', x).group(1)]) for x in sup) and [re.search(r'/([^/ ]+)\.json ', x).group(1) for x in sup] == [NEW[0]] * 2 + NEW)
    check('the three pairs are compared', all(any(' %s' % k == x[-len(k) - 1:] and 'compare_ledgers.py pair' in x for x in c) for k in ('K6b', 'K5', 'K6a')) and sum('compare_ledgers.py originals' in x for x in c) == len(PAIRS) - 3)
    p = run(r, DIAG + '/run_diag_%s.sh' % TAG)
    check('three diagnoses, all judged', p.stdout.count('JUDGE_EXIT 0') == 3 and 'DIAG_ALL_END bad 0' in p.stdout, p.stderr[-200:])


def case(n):
    if n == 0:
        r = site('checks_failed_worker', [3, 0, 0])
        fill(r, 'START_CHECKS_%s.sh' % TAG.upper())
        p = run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS)
        check('a failed job keeps its exit code', 'gpu1_future128_%s rc 3' % TAG in p.stdout and (r / 'prod_r1/log' / CHECKS / ('gpu1_future128_%s.rc' % TAG)).read_text().strip() == '3')
    if n == 1:
        r = site('checks_off_missing', [0, 3, 0])
        fill(r, 'START_CHECKS_%s.sh' % TAG.upper())
        run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS)
        p = run(r, DIAG + '/run_diag_%s.sh' % TAG)
        check('pairs without a ledger are not judged', p.stdout.count('NOT_COMPARED') == 3 and 'bad 1' in p.stdout)
    if n == 2:
        r = site('criterion_fails', [0, 0, 0], judge=1)
        fill(r, 'START_CHECKS_%s.sh' % TAG.upper())
        run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS)
        p = run(r, DIAG + '/run_diag_%s.sh' % TAG)
        check('a failed criterion is reported', p.stdout.count('JUDGE_EXIT 1') == 3 and 'bad 1' in p.stdout)
    if n == 3:
        r = site('nothing_over', [0, 0, 0], over=0)
        fill(r, 'START_CHECKS_%s.sh' % TAG.upper())
        run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS)
        p = run(r, DIAG + '/run_diag_%s.sh' % TAG)
        check('no action above the line, no diagnosis', p.stdout.count('NOTHING_OVER') == 3 and not any('diag_float64' in x for x in calls(r)))
    if n == 4:
        r = site('diag_waits', [0, 0, 0], dcodes='4\n4\n0')
        fill(r, 'START_CHECKS_%s.sh' % TAG.upper())
        run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS)
        p = run(r, DIAG + '/run_diag_%s.sh' % TAG)
        check('the diagnosis waits for memory', 'K6b DIAG_EXIT 0 try 3' in p.stdout and 'bad 0' in p.stdout)


POOL = ThreadPoolExecutor(20)
CHECK_CASES = [POOL.submit(checks)] + [POOL.submit(case, n) for n in range(5)]

# production
order = (S / 'jobs' / PROD / 'ORDER.txt').read_text().split('\n')[0].split()
PRODS = (('prod_both', [0, 0], 'CHAIN_COMPLETE', 2), ('prod_wait', [4, 4, 4, 0, 4, 0], 'CHAIN_COMPLETE', 6), ('prod_continue', [3, 3, 0, 0], 'CHAIN_COMPLETE', 4),
                             ('prod_three_failures', [3, 3, 3, 0], 'CHAIN_STOPPED', 3), ('prod_refused', [2, 0], 'CHAIN_STOPPED', 1))


def prod(name, codes, want, n):
    r = site(name, codes)
    p = unpack(r, 'START_PROD_%s.sh' % TAG.upper()) if name == 'prod_both' else fill(r, 'START_PROD_%s.sh' % TAG.upper())
    if name == 'prod_both':
        check('production files land with their digests', p.returncode == 0 and 'FILES_OK 19' in p.stdout, p.stderr[-200:])
    p = run(r, 'tools/chain_prod_%s.sh' % TAG, PROD, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
    c = [x for x in calls(r) if 'supervise' in x]
    check('chain ' + name, want in p.stdout and len(c) == n and all(x.startswith('%d|GPU-911e7491' % seed) for x in c), '%d calls' % len(c))
    if name in ('prod_both', 'prod_refused'):
        t = (r / ('prod_r1/tools/readback_%s.sh' % TAG)).read_text(encoding='utf-8').replace('seq 1 5760', 'seq 1 2')
        (r / ('prod_r1/tools/readback_%s.sh' % TAG)).write_bytes(t.encode())
        p = run(r, 'tools/readback_%s.sh' % TAG)
        check('read-back after ' + name, p.stdout.count('READBACK_EXIT 0' if name == 'prod_both' else 'NOT_READ_BACK') == 2)


PROD_CASES = [POOL.submit(prod, *x) for x in PRODS]
check('formal first, then certificate', [x.split()[0] for x in (S / 'jobs' / PROD / 'ORDER.txt').read_text().splitlines()] == ['prod_formal_' + TAG, 'prod_certificate_' + TAG])

# ---- second card and what follows the production (kit08)
CHECKS0 = 'checks_gpu0_%s_w2' % TAG
FLAG = 'prod_r1/log/' + CHECKS0


def more(n):
    if n in (0, 1, 2):
        r = site(('k4_yes', 'k4_no', 'k4_wait')[n], [4, 0, 0], **({'k4': 1} if n == 1 else {}))
        fill(r, 'START_CHECKS_%s.sh' % TAG.upper())
        if n < 2:
            for x in ('formal_off', 'cert_off'):
                d = r / 'lab/eval_4090_checks_20261212' / ('gpu1_%s_%s' % (x, TAG))
                d.mkdir(exist_ok=True)
                (d / 'LEDGER.jsonl').write_bytes(b'x\n')
        else:
            (r / 'prod_r1/log' / CHECKS / 'CHAIN_DONE').write_text('x')
        p = run(r, 'tools/chain_checks_%s.sh' % TAG, CHECKS0)
        sup = [x for x in calls(r) if 'supervise' in x]
        check(('two-card control: both jobs on GPU0, both pairs, flag written', 'two-card control refused: no flag', 'GPU1 ledgers never came: no pair compared')[n],
              len(sup) == 3 and all(x.startswith('%d|GPU-24d17003' % seed) for x in sup) and [('formal_off' in x, 'cert_off' in x) for x in sup] == [(True, False), (True, False), (False, True)]
              and sum('compare_ledgers.py pair' in x for x in calls(r)) == (0 if n == 2 else 2) and (r / FLAG / 'K4_PASS.txt').exists() == (n == 0) and 'K4_JUDGE_EXIT %d' % (n > 0) in p.stdout, p.stdout + p.stderr)
    if n in (3, 4, 5):
        r = site(('second_yes', 'second_no', 'second_after_failure')[n - 3], [0, 0] if n < 5 else [0, 3, 0])
        fill(r, 'START_PROD_%s.sh' % TAG.upper())
        (r / FLAG).mkdir(parents=True)
        if n != 4:
            (r / FLAG / 'K4_PASS.txt').write_text('x')
        p = run(r, 'tools/chain_prod_%s.sh' % TAG, PROD, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
        got = [(re.search(r'/prod_([a-z]+)_', x).group(1), x.split()[-1]) for x in calls(r) if 'supervise' in x]
        want = {3: [('formal', '0'), ('certificate', '8192')], 4: [('formal', '0'), ('certificate', '0')], 5: [('formal', '0'), ('certificate', '8192'), ('certificate', '0')]}[n]
        check(('the certificate uses the second card after the control', 'no flag, no second card', 'after a failed worker the certificate goes on with one card')[n - 3], got == want and 'CHAIN_COMPLETE' in p.stdout, str(got))
    if n == 10:
        r = site('readback_fails', [0, 0], rb=1)
        fill(r, 'START_PROD_%s.sh' % TAG.upper())
        run(r, 'tools/chain_prod_%s.sh' % TAG, PROD, 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
        p = run(r, 'tools/readback_%s.sh' % TAG)
        (r / 'prod_r1/log' / PROD / 'readback.log').write_text(p.stdout)
        q = run(r, 'tools/after_prod_%s.sh' % TAG)
        check('must fail: a failed read-back is recorded as failed and nothing follows it', p.stdout.count('READBACK_EXIT 1') == 2 and q.returncode == 1 and 'was not read back' in q.stdout and not any('full_compare' in x for x in calls(r)), p.stdout + q.stdout)
    if n in (6, 7, 8, 9):
        name = ('after_good', 'after_not_read_back', 'after_compare_refused', 'after_nothing')[n - 6]
        r = site(name, [0, 0], **{8: {'full': 5}, 9: {'listed': '0 0'}}.get(n, {}))
        fill(r, 'START_PROD_%s.sh' % TAG.upper())
        (r / 'prod_r1/log' / PROD / 'readback.log').write_bytes(('x prod_formal_%s READBACK_EXIT 0\nx prod_certificate_%s READBACK_EXIT %d\n' % (TAG, TAG, n == 7)).encode())
        (r / 'prod_r1' / ('cause_full_' + TAG) / 'run.sh').write_bytes(b'echo "CAUSE listed $(cat LISTED.txt)"\n')
        p = run(r, 'tools/after_prod_%s.sh' % TAG)
        log = r / 'prod_r1' / ('cause_full_' + TAG) / 'RUN.log'
        ran = log.read_text() if log.exists() else ''
        c = calls(r) if (r / 'calls').exists() else []
        full = sum('full_compare_r2.py' in x for x in c)
        good = {6: p.returncode == 0 and full == 1 and ran == 'CAUSE listed 7\n' and 'CAUSE_EXIT 0' in p.stdout, 7: p.returncode == 1 and full == 0 and not ran and 'STOPPED: prod_certificate' in p.stdout,
                8: p.returncode == 1 and full == 1 and not ran and 'STOPPED: full comparison' in p.stdout, 9: p.returncode == 0 and full == 1 and not ran and 'NOTHING_TO_TEST' in p.stdout}[n]
        check('after the production: ' + name, good, p.stdout + p.stderr + ran)


for f in CHECK_CASES + PROD_CASES + [POOL.submit(more, n) for n in range(11)]:
    f.result()

# the ledger program accepts the release of exactly these jobs
spec = importlib.util.spec_from_file_location('L', PROG)
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
r = W / 'prod_both'
for line in (S / 'jobs' / PROD / 'ORDER.txt').read_text().splitlines():
    k, digest, core, _, _ = line.split()
    j = json.loads((r / 'prod_r1/jobs' / PROD / (k + '.json')).read_bytes())
    for change, want in ((None, True), (('batch', 64), False), (('workers', j['workers'] + 1), False)):
        d = dict(j, release=str(r / 'prod_r1/release' / (k + '.json')))
        if change:
            d[change[0]] = change[1]
        q = W / 'job.json'
        q.write_bytes(json.dumps(d).encode())
        try:
            got = L.load_job(q, sha(q.read_bytes()))['name'] == k and L.core_sha(j) == core
        except SystemExit:
            got = False
        check('release of %s with %s' % (k, change), got == want)
print('SUMMARY %d/%d' % (sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
