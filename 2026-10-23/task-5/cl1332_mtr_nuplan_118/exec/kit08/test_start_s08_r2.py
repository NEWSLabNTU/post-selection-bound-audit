"""Both seed-08 start scripts run from the first to the last line on the PC in made-up folders, one after the other, with everything they launch.
usage: python -B test_start_s08.py SET_DIR SEED_DIR NEW_OUT BASH.exe [good|k4_no|sent_twice ...]      Nothing touches a server or a card.
Replaced: host test, setsid, waits, the lock, digests of files that are only on 118; every launched script goes through a shim that moves the server folders
below the made-up root and puts a stub in the place of Python (the programs themselves are tested by test_two_cards.py and supp01/tools/test_cause.py)."""
import hashlib
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

S, SEED, OUT, BASH = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), sys.argv[4]
OUT.mkdir(parents=True)
RE, LAB = '/home/thsxw/mtr_eval_118_20261212', '/home/thsxw/labdrive_home/mtr_formal/nuplan'
PY = '/home/thsxw/cl820/cl823/venv/bin/python'
sha = lambda b: hashlib.sha256(b).hexdigest()
posix = lambda p: '/' + p.as_posix().replace(':', '', 1)[0].lower() + p.as_posix()[2:]
rows = []
STUB = r'''#!/bin/bash
R=@R@
A="$*"
echo "$PYTHONHASHSEED|$CUDA_VISIBLE_DEVICES|$A" >> $R/calls
case "$A" in
 *supervise*) J=$(echo "$A" | sed 's/.*--job [^ ]*\/\([^ /]*\)\.json .*/\1/'); case $J in prod_*) D=ledgers_4090_20261212;; *) D=eval_4090_checks_20261212;; esac; mkdir -p $R/lab/$D/$J; echo x > $R/lab/$D/$J/LEDGER.jsonl;;
 *judge_k4*) [ -f $R/k4_no ] && exit 1; echo x > "${A##* }";;
 *count_over*) echo 3;;
 *listed_count*) echo "7 3";;
 *full_compare_r2*) echo '{}' > FULL_formal_vs_certificate_s08.json;;
 *plan_cause*) echo '{}' > PLAN.json; for N in 00 01; do echo '{}' > PART_$N.json; echo "PART_$N $(sha256sum < PART_$N.json | cut -c1-64)"; done > ORDER.txt;;
 *diag_full*) [ -f $R/killed ] && exit 137; O=$(echo "$A" | grep -o 'DIAG64_[^ ]*'); echo '{}' > $O;;
 *merge_cause*) for a in $A; do case $a in *.json) [ -f $a ] || echo '{}' > $a;; esac; done;;
esac
exit 0
'''
SHIM = r'''#!/bin/bash
R=@R@
F=$1; shift
sed -e "s#PY=@PY@#PY=\"bash $R/stub.sh\"#; s#@PY@#bash $R/stub.sh#g; s#@RE@#$R#g; s#@LAB@#$R/lab#g; s#nice -n 10 ##g; s#^flock .*#true#; s/^\( *\)sleep [0-9]*/\1sleep 1/; s/; sleep [0-9]*;/; sleep 1;/g; s/PAUSE=[0-9]*/PAUSE=1/; s#bash run.sh#bash $R/shim.sh run.sh#; s#/proc/meminfo#$R/meminfo#g" $F > $F.$$.local
exec bash $F.$$.local "$@"
'''


def check(name, ok, seen=''):
    rows.append(bool(ok))
    print('PASS' if ok else 'FAIL', name, '' if ok else '| ' + seen[-2500:], flush=True)


def site(name):
    R = OUT / name
    P = R / 'prod_r1'
    for d in ('payload', 'prod_r1/payload', 'prod_r1/tools', 'prod_r1/log', 'prod_r1/jobs', 'prod_r1/ctl', 'prod_r1/chain_r3/tools', 'home', 'tmp', 'cache', 'lab/eval_4090_checks_20261212', 'lab/ledgers_4090_20261212', 'lab/20261008'):
        (R / d).mkdir(parents=True)
    for n, t in (('stub.sh', STUB), ('shim.sh', SHIM)):
        (R / n).write_bytes(t.replace('@R@', posix(R)).replace('@PY@', PY).replace('@RE@', RE).replace('@LAB@', LAB).encode())
    (P / 'chain_r3/tools/readback_ledger.py').write_bytes(b'toy\n')
    (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\n' % (99 * 1048576))
    (P / 'SUMS.sha256').write_bytes(('%s  chain_r3/tools/readback_ledger.py\n' % sha(b'toy\n')).encode())
    return R


def script(R, which):
    s = (S / 'start' / which).read_text(encoding='utf-8')
    for f in re.findall(r'^test -f %s/prod_r1/(\S+)$' % RE, s, re.M):      # r2: the checkpoint of seed 08 lies on the local disk of 118
        (R / 'prod_r1' / f).parent.mkdir(parents=True, exist_ok=True)
        (R / 'prod_r1' / f).write_bytes(b'x')
    for f in re.findall(r'^test -f %s/(\S+)$' % LAB, s, re.M):
        (R / 'lab' / f).write_bytes(b'x')
    head, tail = s.split('\nmkdir ', 1)
    files, launch = tail.split('\necho FILES_OK ')
    for a, b in ((r'P=%s/prod_r1' % RE, 'P=%s/prod_r1' % posix(R)), ('[ "$(hostname)" = newslab-118-server ]', 'true')):
        assert head.count(a) == 1, a
        head = head.replace(a, b)
    head = head.replace('test -f ' + RE, 'test -f ' + posix(R)).replace(LAB, posix(R) + '/lab').replace('/home/thsxw/labdrive_home', posix(R)).replace('537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790', sha(b'toy\n')).replace('nvidia-smi --query', 'true --query')
    n = launch.count('bash tools/') + launch.count('bash diag_')
    launch = launch.replace('setsid nohup', 'nohup').replace('bash tools/', 'bash %s/shim.sh tools/' % posix(R)).replace('bash diag_', 'bash %s/shim.sh diag_' % posix(R)).replace('nvidia-smi --query', 'true --query')
    launch = re.sub(r'(?m)^sleep \d+$', 'sleep 20', launch)
    return head + '\nmkdir ' + files + '\necho FILES_OK ' + launch, n


def run(R, which):
    s, n = script(R, which)
    r = subprocess.run([BASH, '--noprofile', '--norc', '-s'], input=s.encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout.decode('utf-8', 'replace'), n


def wait(f, word, seconds=240):
    for _ in range(seconds):
        t = f.read_text(encoding='utf-8', errors='replace') if f.is_file() else ''
        if word in t:
            return t
        time.sleep(1)
    return t + '\nNOT_SEEN ' + word


def go(name):
    R = site(name)
    P, log = R / 'prod_r1', R / 'prod_r1/log'
    if name == 'k4_no':
        (R / 'k4_no').write_text('x')
    rc, o, n = run(R, 'START_CHECKS_S08.sh')
    check(name + ': the check start runs to its end and launches both chains and the diagnosis', rc == 0 and n == 3 and all(x in o for x in ('PACKAGE_OK', 'CHAIN_PID', 'GPU0_CHAIN_PID', 'START_DONE')), o)
    a = wait(P / 'diag_64_s08_w2/RUN.log', 'DIAG_ALL_END')
    b = wait(log / 'checks_gpu0_s08_w2/chain.log', 'K4_JUDGE_EXIT')
    flag = (log / 'checks_gpu0_s08_w2/K4_PASS.txt').exists()
    check(name + ': diagnosis ends well, two-card control judged', 'DIAG_ALL_END bad 0' in a and 'K4_JUDGE_EXIT %d' % (name == 'k4_no') in b and flag == (name != 'k4_no'), a + b)
    c = (R / 'calls').read_text(encoding='utf-8').splitlines()
    sup = [x for x in c if 'supervise' in x]
    check(name + ': seven jobs on GPU1, two on GPU0', sum('|GPU-911e7491' in x for x in sup) == 7 and sum('|GPU-24d17003' in x for x in sup) == 2 and all('gpu0_' in x for x in sup if '|GPU-24d17003' in x), '\n'.join(sup))
    rc, o, _ = run(R, 'START_CHECKS_S08.sh')
    check(name + ': must fail: check start sent twice', rc != 0 and 'CHAIN_PID' not in o, o)
    rc, o, n = run(R, 'START_PROD_S08.sh')
    check(name + ': the production start runs to its end and launches chain, read-back and what follows', rc == 0 and n == 3 and all(x in o for x in ('CHAIN_PID', 'READBACK_PID', 'AFTER_PID', 'START_DONE')), o)
    t = wait(log / 'prod_s08_gpu1/after.log', 'AFTER_END')
    run_log = (P / 'cause_full_s08/RUN.log')
    u = run_log.read_text(encoding='utf-8', errors='replace') if run_log.is_file() else ''
    c = (R / 'calls').read_text(encoding='utf-8').splitlines()
    seen = [k for x in c for k in ('prod_formal_s08.json --job', 'readback_ledger', 'full_compare_r2', 'listed_count', 'plan_cause', 'diag_full', 'merge_cause', 'judge_float64_r2.py --selftest', 'judge_float64_r2.py DIAG64_FULL') if k in x]
    check(name + ': production, both read-backs, full comparison, plan, two parts, merge, judge, in this order', 'FULL_EXIT 0' in t and 'listed above 1 mm 7' in t and 'CAUSE_EXIT 0' in t and 'CAUSE_END' in u and seen.count('readback_ledger') == 2 and seen.count('diag_full') == 2
          and [k for i, k in enumerate(seen) if k not in seen[:i]][-4 if 'judge_float64_r2.py DIAG64_FULL' in seen else 0:][:1] != [] and seen.index('readback_ledger') < seen.index('full_compare_r2') < seen.index('plan_cause') < seen.index('diag_full') < seen.index('merge_cause'), t + u + '\n'.join(c[-14:]))
    plan = [x for x in c if 'plan_cause' in x]
    check(name + ': the listed number of the full comparison reaches the plan', len(plan) == 1 and plan[0].endswith(' . 5 7 1500'), str(plan))
    second = [x.split()[-1] for x in c if 'supervise' in x and 'prod_certificate' in x]
    check(name + ': second card %s' % ('off' if name == 'k4_no' else 'on'), second == ['0' if name == 'k4_no' else '8192'], str(second))
    rc, o, _ = run(R, 'START_PROD_S08.sh')
    check(name + ': must fail: production start sent twice', rc != 0 and 'CHAIN_PID' not in o, o)


def killed(name):
    """Production part alone; the first part of the cause run is killed.  Host memory is one GiB short at first."""
    R = site(name)
    (R / 'killed').write_text('x')
    (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\n' % (79 * 1048576))
    rc, o, _ = run(R, 'START_CHECKS_S08.sh')
    wait(R / 'prod_r1/log/checks_gpu0_s08_w2/chain.log', 'K4_JUDGE_EXIT')
    rc, o, _ = run(R, 'START_PROD_S08.sh')
    u = wait(R / 'prod_r1/cause_full_s08/RUN.log', 'waits for host memory')
    time.sleep(3)
    n = lambda: sum('diag_full' in x for x in (R / 'calls').read_text(encoding='utf-8').splitlines())
    early = n()
    (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\n' % (81 * 1048576))
    t = wait(R / 'prod_r1/log/prod_s08_gpu1/after.log', 'AFTER_END')
    u = (R / 'prod_r1/cause_full_s08/RUN.log').read_text(encoding='utf-8')
    check(name + ': must fail: one GiB of host memory short waits; a killed part is not run again', early == 0 and n() == 1 and 'killed (137), not run again' in u and 'CAUSE_EXIT 1' in t, t + u)


with ThreadPoolExecutor(3) as ex:
    for f in [ex.submit(killed if n == 'killed' else go, n) for n in (sys.argv[5:] or ['good', 'k4_no', 'killed'])]:
        f.result()
print('ALL_HOLD' if all(rows) else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)))
