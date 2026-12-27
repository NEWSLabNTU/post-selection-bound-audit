"""PC, research 11, 2026-12-22. Successor of wait241_s5_01.py, after all three first-group decisions were seen
(22:35 look).  Same read-only look (ssh_log.py with s5_look.sh; starts, stops or writes nothing on 241).  Returns only
when any lane has a non-empty exit record or state line, or a fault / held line appears, or a stop decision appears,
or two looks in a row are unreadable.  Each look's full output is kept as look_v<MMDDHHMMSS>.txt beside this script.
usage: python -I -B wait241_s5_02.py <T5> <first wait min> <step min> <looks>"""
import re, subprocess, sys, time
from pathlib import Path

T, first, step, looks = Path(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
HERE = T / 'cl1329_keyan11/ndp_s5_port/l241'
SSH = T / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
bad = 0
time.sleep(first * 60)
for i in range(looks):
    tag = 'look_v' + time.strftime('%m%d%H%M%S')
    r = subprocess.run([sys.executable, '-I', '-B', str(SSH), '10.4.42.241', '--script', str(HERE / 's5_look.sh'),
                        '--timeout', '120'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    text = r.stdout + r.stderr
    (HERE / (tag + '.txt')).write_text(text, encoding='utf-8')
    n = re.search(r'\[ssh_log\] #(\d+)', text)
    lanes = re.findall(r'^== LANE (\w) lines=(\d+) stage=(\d+) group=(\d+)', text, re.M)
    dec = re.findall(r'"choice":"(\w+)".*?"lane":"(\w)"', text)
    print(time.strftime('LOOK %Y-%m-%dT%H:%M:%S'), tag, 'ssh', n[1] if n else None, 'lanes', lanes,
          'decisions', dec, flush=True)
    if len(lanes) != 3:
        bad += 1
        if bad == 2:
            print('WAIT_RESULT UNREADABLE', text[-300:], flush=True)
            sys.exit(0)
        time.sleep(step * 60)
        continue
    bad = 0
    stop = (re.search(r'^EXIT \{', text, re.M) or re.search(r'^STATE \{', text, re.M)
            or re.search(r'"t":"(fault|held)"', text) or any(c != 'continue' for c, _ in dec))
    if stop:
        print('WAIT_RESULT CHANGED', flush=True)
        sys.exit(0)
    time.sleep(step * 60)
print('WAIT_RESULT LOOKS_USED', flush=True)
