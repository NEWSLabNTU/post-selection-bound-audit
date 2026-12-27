"""PAUSE_S06_FOR_08.sh and RESUME_S06_AFTER_08.sh really run on the PC with the made-up folders of test_serial.py.   usage: python -B test_pause.py NEW_OUT BASH.exe"""
from pathlib import Path
src = (Path(__file__).resolve().parent / 'test_serial.py').read_text(encoding='utf-8').split('\ndef go(k):')[0]
assert src.count('*diag_full*) ') == 1
exec(src.replace('*diag_full*) ', '*diag_full*) [ -f ../../slow ] \\&\\& sleep 6; '.replace('\\&', '&')))
FOLDER = 'prod_r1/cause_full_s06'


def send(R, name):
    r = posix(R)
    s = (H / name).read_text(encoding='utf-8')
    for a, b in (('F=/home/thsxw/mtr_eval_118_20261212/', 'F=%s/' % r), ('[ "$(hostname)" = newslab-118-server ]', 'true')):
        assert s.count(a) == 1
        s = s.replace(a, b)
    s = s.replace('nvidia-smi --query', 'true --query').replace('setsid nohup bash run_r3.sh', 'sed -i "s#/home/thsxw/mtr_eval_118_20261212#%s#; s#PY=.*#PY=\\"bash %s/stub.sh\\"#; s#nice -n 10 ##; s#PAUSE=60#PAUSE=1#; s#/proc/meminfo#%s/meminfo#; s#^flock.*#true#" run_r3.sh\nnohup bash run_r3.sh' % (r, r, r))
    p = subprocess.run([BASH, '--noprofile', '--norc', '-s'], input=s.encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def log3(R, word, n=60):
    f = R / FOLDER / 'RUN_r3.log'
    for _ in range(n):
        t = f.read_text(encoding='utf-8') if f.exists() else ''
        if word in t:
            return t
        time.sleep(1)
    return t + '\nNOT_SEEN ' + word


names = lambda R: [x.split('PART_')[1][:2] for x in diag(R)]


def go(k):
    if k == 'middle':
        R = site(k, [0, 0], OK07)
        (R / 'slow').write_text('x')
        start(R)
        wait(R, 'PART_01 try')
        rc0, o0 = send(R, 'RESUME_S06_AFTER_08.sh')
        check('must fail: going on while run_r2.sh is alive', rc0 != 0 and 'REFUSED' in o0 and not (R / FOLDER / 'run_r3.sh').exists(), o0)
        rc, o = send(R, 'PAUSE_S06_FOR_08.sh')
        t = wait(R, 'AFTER07_END')
        check('pause during a part: that part is finished and kept, the next one does not start', rc == 0 and 'PAUSE_DONE' in o and names(R) == ['01'] and 'PART_01 exit 0' in t and 'PAUSED before PART_02' in t and 'run_r2 exit 3' in t, o + t)
        rc, o = send(R, 'RESUME_S06_AFTER_08.sh')
        u = log3(R, 'CAUSE_END')
        check('going on: only the missing part runs, then merge and judge', rc == 0 and 'RESUME_DONE' in o and names(R) == ['01', '02'] and 'CAUSE_END s06 JUDGE_EXIT 0' in u, o + u)
        rc, o = send(R, 'RESUME_S06_AFTER_08.sh')
        check('must fail: going on sent twice', rc != 0 and 'RUN_R3_PID' not in o, o)
        rc, o = send(R, 'PAUSE_S06_FOR_08.sh')
        check('a pause after the end changes nothing', rc == 0 and 'NOTHING_TO_PAUSE' in o and not (R / FOLDER / 'STOP_AFTER_PART_r3').exists(), o)
    if k == 'early':
        R = site(k, [0, 0])
        start(R)
        rc, o = send(R, 'PAUSE_S06_FOR_08.sh')
        with open(R / 'prod_r1/cause_full_s07/RUN.log', 'ab') as f:
            f.write(OK07.encode())
        t = wait(R, 'AFTER07_END')
        check('pause before seed 07 has ended: seed 06 starts no part', 'PAUSE_DONE' in o and not diag(R) and 'PAUSED before PART_01' in t, o + t)
        (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\n' % (79 * 1048576))
        send(R, 'RESUME_S06_AFTER_08.sh')
        log3(R, 'waits for host memory')
        send(R, 'PAUSE_S06_FOR_08.sh')
        u = log3(R, 'CAUSE_END')
        check('a second pause while waiting for host memory works at once', not diag(R) and 'PAUSED before PART_01' in u, u)
    if k == 'killed':
        R = site(k, [137, 0, 0], OK07)
        (R / FOLDER / 'STOP_AFTER_PART_r2').write_text('x')
        start(R)
        wait(R, 'AFTER07_END')
        send(R, 'RESUME_S06_AFTER_08.sh')
        u = log3(R, 'CAUSE_END')
        check('must fail: after going on, a killed part is not run again', len(diag(R)) == 1 and 'killed (137), not run again' in u, u)


with ThreadPoolExecutor(3) as ex:
    for f in [ex.submit(go, k) for k in ('middle', 'early', 'killed')]:
        f.result()
print('ALL_HOLD' if all(rows) else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)))
