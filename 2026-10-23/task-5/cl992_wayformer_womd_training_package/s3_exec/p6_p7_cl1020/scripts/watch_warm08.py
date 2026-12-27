"""Wait on the PC (read-only towards 142): warm-up program seen, then gone, then 31 minutes, then one full read of seed 08 and its numbers. usage: watch_warm08.py END_ISO"""
import datetime as dt, re, subprocess, sys, time
from pathlib import Path
P = Path(__file__).resolve().parents[1]; T5 = P.parents[2]; end = dt.datetime.fromisoformat(sys.argv[1])
log = (P / 'records/WATCH_WARM08_console.txt').open('a', encoding='utf-8')


def say(*x):
    s = ' '.join([dt.datetime.now().isoformat(timespec='seconds')] + [str(y) for y in x]); print(s, flush=True); log.write(s + '\n'); log.flush()


def ssh(script, limit):
    try:
        return subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', 'cl471_wayformer_training/remote/ssh142.py', '10.2.15.142', '--timeout', str(limit), '--script', str(P / 'scripts' / script)],
                              cwd=T5, stdin=subprocess.DEVNULL, capture_output=True, timeout=limit + 60).stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        return 'LOCAL TIMEOUT'


seen, fails = False, 0
while dt.datetime.now() < end:
    o = ssh('poll_warm08_142.sh', 60)
    if 'POLLED' not in o:
        fails += 1; say('FAILED READ', fails, o[-200:].replace('\n', ' '))
        if fails >= 5: say('STOP five failed reads in a row'); sys.exit(2)
    else:
        fails = 0; m = re.search(r'^\s*(\d+)\s+(\d+)\s+\S*python.*warm_cache08.*$', o, re.M)
        if m:
            seen = True; say('RUNNING pid', m.group(1), 'for', m.group(2), 's')
        elif seen:
            gone = dt.datetime.now(); say('GONE, reading again in 31 minutes'); time.sleep(31 * 60); break
    time.sleep(300 if seen else 600)
else:
    say('STOP end time reached, warm-up', 'still running' if seen else 'never seen'); sys.exit(3)
for k in range(3):
    o = ssh('read_s08_cache_speed_142.sh', 150)
    if 'END64' in o: break
    say('FAILED FULL READ', k + 1); time.sleep(120)
else:
    sys.exit(4)
(P / 'records/READ_S08_CACHE_SPEED_142_after.txt').write_bytes(o.encode('utf-8'))
r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(P / 'scripts/s08_cache_speed.py'), 'after', gone.strftime('%H:%M')], capture_output=True).stdout
(P / 'records/S08_CACHE_SPEED_after.txt').write_bytes(r); say('DONE\n' + r.decode('utf-8'))
