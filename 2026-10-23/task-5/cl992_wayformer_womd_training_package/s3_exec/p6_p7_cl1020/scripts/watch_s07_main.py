"""PC side: runs read_s07_main_241.sh at 5-minute steps until argv[1] (ISO), then every 30 minutes until argv[2] (ISO).
Returns at once when a step, waiter or hand-over of seed 07 ended stopped or failed, a FAILED file appeared, step 3's session is gone before it ended,
step 3 completed and seed 06's chain started its next segment, or five reads in a row fail."""
import datetime as dt, re, subprocess, sys, time
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
quick, end = (dt.datetime.fromisoformat(a) for a in sys.argv[1:3])
log, fails = D / 'records/WATCH_S07_MAIN_console.txt', 0
while True:
    r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--timeout', '90',
                        '--script', str(D / 'scripts/read_s07_main_241.sh')], cwd=str(T5), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = re.sub(r'\r*\n', '\n', r.stdout.decode('utf-8', 'replace'))
    with log.open('ab') as h:
        h.write(('=== %s rc %d\n%s\n' % (dt.datetime.now().isoformat(timespec='seconds'), r.returncode, text)).encode())
    why = []
    if 'READ_OK' in text:
        fails = 0
        ends = dict(re.findall(r'^EXIT (\S+) (.*)$', text, re.M))
        why += ['%s ENDED BADLY' % k for k, v in ends.items() if not re.search(r'"status": "completed"', v)]
        why += ['FAILED_FILE'] if 'FAILED_FILE' in text else []
        three = 's07_main_first_3_resume'
        if three not in ends and 'wfp7_%s created' % three not in text:
            why.append('STEP 3 IS GONE')
        if three in ends and not why:
            why.append('STEP 3 COMPLETED')
    else:
        fails += 1
        why = ['FIVE FAILED READS IN A ROW'] if fails == 5 else []
    if not why and dt.datetime.now() >= end:
        why = ['TIME REACHED']
    if why:
        print('; '.join(why)); print(text[-9000:]); break
    time.sleep(300 if fails or dt.datetime.now() < quick else 1800)
