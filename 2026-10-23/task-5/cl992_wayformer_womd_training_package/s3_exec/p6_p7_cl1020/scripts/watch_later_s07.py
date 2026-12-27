"""PC side: read_later_s07_241.sh every 30 minutes until argv[1] (ISO).  Returns when anything ended stopped or failed, a FAILED file appeared, a needed session is
gone, seed 07's later chain started a segment (argv[2] = first) or completed (argv[2] = end), five reads in a row failed, or the time is over."""
import datetime as dt, re, subprocess, sys, time
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
end, goal, fails = dt.datetime.fromisoformat(sys.argv[1]), sys.argv[2], 0
while True:
    r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--timeout', '90',
                        '--script', str(D / 'scripts/read_later_s07_241.sh')], cwd=str(T5), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = re.sub(r'\r*\n', '\n', r.stdout.decode('utf-8', 'replace'))
    with (D / 'records/WATCH_LATER_S07_console.txt').open('ab') as h:
        h.write(('=== %s rc %d\n%s\n' % (dt.datetime.now().isoformat(timespec='seconds'), r.returncode, text)).encode())
    why = []
    if 'READ_OK' in text:
        fails = 0
        ends = dict(re.findall(r'^EXIT (\S+) (.*)$', text, re.M))
        why += ['%s ENDED BADLY' % k for k, v in ends.items() if '"status": "completed"' not in v]
        why += ['FAILED_FILE'] if 'FAILED_FILE' in text else []
        names = text.split('READ_OK')[0].split()
        for folder, session in (('waiter_s06_later', 'wfp7_s06_later'), ('s07_noise_from_ledger', 'wfp7_s07_noise_from_ledger')):
            if folder not in ends and session not in names:
                why.append(session + ' IS GONE')
        seven = text.split('== waiter_s07_later\n')[1].split('\n== ')[0]
        if goal == 'first' and '"segment_start"' in seven:
            why.append('SEED 07 LATER CHAIN STARTED')
        if 'waiter_s07_later' in ends and '"status": "completed"' in ends['waiter_s07_later']:
            why.append('SEED 07 LATER CHAIN COMPLETED')
        if goal == 'end' and 'waiter_s07_later' not in ends and not seven.startswith('ABSENT') and 'wfp7_s07_later' not in names:
            why.append('wfp7_s07_later IS GONE')
    else:
        fails += 1
        why = ['FIVE FAILED READS IN A ROW'] if fails == 5 else []
    if not why and dt.datetime.now() >= end:
        why = ['TIME REACHED']
    if why:
        print('; '.join(why)); print(text[-9000:]); break
    time.sleep(300 if fails else 1800)
