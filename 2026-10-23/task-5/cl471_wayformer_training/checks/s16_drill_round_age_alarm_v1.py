"""CANDIDATE drill of checks/s16_round_age_alarm_v1.py on synthetic logs in a new records directory.  NOT run.
usage: python -B checks/s16_drill_round_age_alarm_v1.py NEW_DIR_NAME_UNDER_records
Expected, fixed here, five items: own rounds -> 0; no line -> 11; only the other instance's rounds -> 11; only skipped polls -> 11; no log -> 12."""
import datetime
import pathlib
import subprocess
import sys
import time

H = pathlib.Path(__file__).resolve().parent.parent
D = H / 'records' / sys.argv[1]
D.mkdir()
CASES = (('own_rounds', '[launch] first1000=0 alerts=0 | lines home=1 tmp3=1 acked=,,', 0),
         ('no_line', None, 11),
         ('other_instance', '[launch] first1000=0 alerts=0 | lines home=1 tmp3=1 acked=,home,', 11),
         ('skipped_polls', '[launch] 142 gave no complete reading: poll skipped', 11),
         ('no_log', False, 12))
bad = 0
for name, line, want in CASES:
    log = D / (name + '.log')
    if line is not False:
        log.touch()
    p = subprocess.Popen([sys.executable, '-B', str(H / 'checks/s16_round_age_alarm_v1.py'), '--log', str(log),
                          '--pid-file', str(D / (name + '.pid')), '--stale', '4', '--poll', '0.2', '--max-seconds', '9'],
                         stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    while p.poll() is None:
        if line:
            with open(log, 'a', encoding='utf-8', newline='\n') as f:
                f.write('%s %s\n' % (datetime.datetime.now().astimezone().isoformat(timespec='seconds'), line))
        time.sleep(0.5)
    ok = p.returncode == want
    bad += not ok
    print('%s %s rc=%s/%d' % ('OK' if ok else 'DIFF', name, p.returncode, want))
print('ROUND_AGE_DRILL items=%d differences=%d' % (len(CASES), bad))
sys.exit(1 if bad else 0)
