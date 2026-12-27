"""CL1017-06 local wait (read-only on 118): every 180 s, does the job folder hold DONE or NOT_RUN, and how many windows
has the run committed. Exits 0 on DONE, 3 on NOT_RUN, 4 at the cap (the job's own timeouts: smoke 1800 s + run 7200 s
+ the three checks; cap 3 h from start). Log: dense_x118/records/<log name> (never overwritten).
Usage: python -B wait_x118.py <log name>
"""
import datetime, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

J = '/home/thsxw/dense_x118_20261211'
body = (f'J={J}; if [ -e $J/DONE ]; then echo STATE DONE; elif [ -e $J/NOT_RUN ]; then echo STATE NOT_RUN; cat $J/NOT_RUN; '
        f'else echo STATE RUNNING; fi; echo WINDOWS $(grep -c window_setup $J/run/timing.jsonl 2>/dev/null); tail -2 $J/job.log')
log = (HERE.parent / 'records' / sys.argv[1]).open('x', encoding='utf-8', buffering=1)
start = time.time()
while True:
    now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    try:
        r = subprocess.run(ssh('118', ['bash', '-c', body]), capture_output=True, timeout=120)
        out = r.stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        out = 'STATE SSH_TIMEOUT'
    print(f'{now} ' + out.replace('\n', ' | '), file=log)
    if 'STATE DONE' in out:
        print(f'{now} WAIT_END DONE', file=log); sys.exit(0)
    if 'STATE NOT_RUN' in out:
        print(f'{now} WAIT_END NOT_RUN', file=log); sys.exit(3)
    if time.time() - start > 3 * 3600:
        print(f'{now} WAIT_END CAP', file=log); sys.exit(4)
    time.sleep(180)
