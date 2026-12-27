"""PC side of the read-only segment 1 observer: repeats observe_seg1x_241.sh until it finishes, or 12:00 on 12-13 passes."""
import datetime, subprocess, sys, time
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
log = D / 'records/OBSERVE_SEG1X_console.txt'
fails = 0
while True:
    r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--timeout', '7200',
                        '--script', str(D / 'scripts/observe_seg1x_241.sh')], cwd=str(T5), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = r.stdout.decode('utf-8', 'replace')
    with log.open('a', encoding='utf-8') as h:
        h.write('=== %s rc %d\n%s\n' % (datetime.datetime.now().isoformat(timespec='seconds'), r.returncode, text))
    if 'STATE finished' in text:
        print('SEGMENT 1 ENDED'); break
    fails = 0 if 'STATE waiting' in text else fails + 1
    if fails == 5:
        print('FIVE FAILED READS IN A ROW'); print(text[-1500:]); break
    if datetime.datetime.now() >= datetime.datetime(2026, 12, 13, 12, 0):
        print('NOT STARTED BY 12:00'); break
    if fails:
        time.sleep(180)
