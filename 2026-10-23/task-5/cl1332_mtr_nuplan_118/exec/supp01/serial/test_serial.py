"""The start script, the waiter and run_r2.sh really run on the PC in made-up folders with a stub for Python.   usage: python -B test_serial.py NEW_OUT BASH.exe"""
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

H = Path(__file__).resolve().parent
OUT, BASH = Path(sys.argv[1]).resolve(), sys.argv[2]
OUT.mkdir(parents=True)
posix = lambda p: '/' + p.as_posix()[0].lower() + p.as_posix()[2:]
rows = []
STUB = r'''A="$*"
echo "$PYTHONHASHSEED|$CUDA_VISIBLE_DEVICES|$A" >> ../../calls
case "$A" in
 *diag_full*) N=$(cat ../../n 2>/dev/null || echo 0); N=$((N+1)); echo $N > ../../n; RC=$(sed -n "${N}p" ../../codes); [ "${RC:-0}" = 0 ] || exit $RC; echo '{}' > $(echo "$A" | grep -o 'DIAG64_[^ ]*');;
 *merge_cause*) echo '{}' > DIAG64_FULL.json;;
esac
exit 0
'''


def site(name, codes, end07='', mem='99'):
    R = OUT / name
    for d in ('prod_r1/cause_full_s06', 'prod_r1/cause_full_s07'):
        (R / d).mkdir(parents=True)
    C = R / 'prod_r1/cause_full_s06'
    (C / 'run.sh').write_bytes((H.parent / 'start_r3/run_cause_s06.sh').read_bytes())
    for f, t in (('PLAN.json', '{}'), ('ORDER.txt', 'PART_00 a 1 2 63\nPART_01 b 249 498 1547\nPART_02 c 248 496 1506\n'), ('DIAG64_PART_00.json', '{"kept": 1}'), ('PART_01.0.out', 'x'), ('PART_01.1.out', 'x'), ('STOP_AFTER_PART', 'x'), ('RUN.log', 'old run\n')):
        (C / f).write_bytes(t.encode())
    for f, t in (('stub.sh', STUB), ('codes', '\n'.join(map(str, codes)) + '\n'), ('meminfo', 'MemAvailable: %d kB\n' % (int(mem) * 1048576)), ('prod_r1/cause_full_s07/RUN.log', 'x\n' + end07)):
        (R / f).write_bytes(t.encode())
    return R


def start(R):
    s = (H / 'START_S06_AFTER_07.sh').read_text(encoding='utf-8')
    r = posix(R)
    s = s.replace('P=/home/thsxw/mtr_eval_118_20261212/prod_r1\n[ "$(hostname)" = newslab-118-server ]', 'P=%s/prod_r1' % r, 1).replace('nvidia-smi --query', 'true --query').replace(
        'setsid nohup bash after07.sh', 'sed -i "s#/home/thsxw/mtr_eval_118_20261212#%s#; s#PY=.*#PY=\\"bash %s/stub.sh\\"#; s#nice -n 10 ##; s#PAUSE=60#PAUSE=1#; s#sleep 60#sleep 1#; s#/proc/meminfo#%s/meminfo#; s#^flock.*#true#" after07.sh run_r2.sh\nnohup bash after07.sh' % (r, r, r))
    p = subprocess.run([BASH, '--noprofile', '--norc', '-s'], input=s.encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def wait(R, word, n=60):
    C = R / 'prod_r1/cause_full_s06'
    for _ in range(n):
        t = ''.join((C / f).read_text(encoding='utf-8') for f in ('AFTER07.log', 'RUN_r2.log') if (C / f).exists())
        if word in t:
            return t
        time.sleep(1)
    return t + '\nNOT_SEEN ' + word


def check(name, ok, seen=''):
    rows.append(bool(ok))
    print('PASS' if ok else 'FAIL', name, '' if ok else '| ' + seen[-1800:], flush=True)


diag = lambda R: [x for x in (R / 'calls').read_text().splitlines() if 'diag_full' in x] if (R / 'calls').exists() else []
OK07 = '2026 CAUSE_END s07 JUDGE_EXIT 0\n'


def go(k):
    if k == 'waits':
        R = site(k, [0, 0])
        rc, o = start(R)
        time.sleep(6)
        early = diag(R)
        with open(R / 'prod_r1/cause_full_s07/RUN.log', 'ab') as f:
            f.write(OK07.encode())
        t = wait(R, 'AFTER07_END')
        d = diag(R)
        check('nothing of 06 runs before 07 has ended; then parts 1 and 2 on GPU0, merge and judge; part 0 is kept', rc == 0 and 'START_DONE' in o and not early and len(d) == 2 and all('|GPU-24d17003' in x and x.startswith('20261006|') for x in d) and 'PART_01.json' in d[0]
              and 'PART_02.json' in d[1] and 'CAUSE_END s06 JUDGE_EXIT 0' in t and (R / 'prod_r1/cause_full_s06/DIAG64_PART_00.json').read_text() == '{"kept": 1}', o + t + '\n'.join(d))
        rc, o = start(R)
        check('must fail: sent twice', rc != 0 and 'AFTER07_PID' not in o, o)
    if k == 'killed':
        R = site(k, [137, 0, 0], OK07)
        start(R)
        t = wait(R, 'AFTER07_END')
        check('must fail: a killed part is not run again', len(diag(R)) == 1 and 'killed (137), not run again' in t and 'run_r2 exit 1' in t, t)
    if k == 'crash':
        R = site(k, [1, 0, 0], OK07)
        start(R)
        t = wait(R, 'AFTER07_END')
        check('another failure is run again and the run ends', len(diag(R)) == 3 and 'JUDGE_EXIT 0' in t, t)
    if k == 'fail07':
        R = site(k, [0, 0], '2026 CAUSE_END s07 JUDGE_EXIT 1\n')
        start(R)
        t = wait(R, 'AFTER07_END')
        check('must fail: 07 without five of five, 06 is not started', not diag(R) and 'not started' in t, t)
    if k == 'memory':
        R = site(k, [0, 0], OK07, mem='79')
        start(R)
        t = wait(R, 'waits for host memory')
        time.sleep(4)
        early = diag(R)
        (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\n' % (81 * 1048576))
        t = wait(R, 'AFTER07_END')
        check('one GiB of host memory too few: waits, then runs', not early and len(diag(R)) == 2 and 'JUDGE_EXIT 0' in t, t)


with ThreadPoolExecutor(5) as ex:
    for f in [ex.submit(go, k) for k in ('waits', 'killed', 'crash', 'fail07', 'memory')]:
        f.result()
print('ALL_HOLD' if all(rows) else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)))
