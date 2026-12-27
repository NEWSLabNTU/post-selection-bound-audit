"""PC side: fetches the recorder's log every 30 minutes until argv[1] (ISO time); returns at once when the chain ended, its waiter is gone, a FAILED file appeared, the recorder's log is stale by over 40 min, or five fetches in a row fail."""
import datetime as dt, re, subprocess, sys, time
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
end = dt.datetime.fromisoformat(sys.argv[1])
log = D / 'records/FETCH_CHAIN_LOG_console.txt'
fails = 0
while True:
    r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--timeout', '90',
                        '--script', str(D / 'scripts/fetch_chain_log_241.sh')], cwd=str(T5), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = re.sub(r'\r*\n', '\n', r.stdout.decode('utf-8', 'replace'))
    with log.open('ab') as h:
        h.write(('=== %s rc %d\n%s\n' % (dt.datetime.now().isoformat(timespec='seconds'), r.returncode, text)).encode())
    if 'FETCH_OK' in text:
        fails = 0
        clock = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M:%S')
        age = clock(re.search(r'NOW (\S+ \S+)', text).group(1)) - clock(re.findall(r'READING (\S+ \S+)', text)[-1])
        why = [w for w in ('CHAIN_EXIT', 'WAITER_GONE', 'FAILED_FILE') if w in text] + (['LOG STALE %s' % age] if age > dt.timedelta(minutes=40) else [])
    else:
        fails += 1
        why = ['FIVE FAILED FETCHES IN A ROW'] if fails == 5 else []
    if not why and dt.datetime.now() >= end:
        why = ['TIME REACHED']
    if why:
        print('; '.join(why)); print(text[-3000:]); break
    time.sleep(300 if fails else max(1, min(1800, (end - dt.datetime.now()).total_seconds() + 1)))
