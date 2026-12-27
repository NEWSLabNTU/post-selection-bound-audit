"""PC, research 11, 2026-12-24.  Successor of wait241_t1_01.py (3f6d8165...), which ended at 21:46 with SEED1_DONE
(统筹's third trigger, now used).  统筹's other two triggers stay until the run ends, so 02 keeps the same hourly
read-only look (formal_look_03.sh through ssh_log.py; output kept as t1w/look_t1_<MMDDHHMMSS>.txt) and returns when:
  RUN_ENDED      the 'result' log line shows status=complete (the run's normal end);
  STOP_OR_ERROR  the 'result' line shows any other status, or 'threads reset failed', a stage name outside the run's own
                 list (UNKNOWN_STAGE), admin/exit.json present without a 'result' line, a journal name outside begin /
                 reserve-<seed> / closed-<seed> / accepted-<seed> / primary / supplement / complete (each with or
                 without .done), or admin/child.txt no longer 5,169 bytes;
  PROCESS_GONE   the t1_run child is no longer there and no 'result' line was logged;
  UNREADABLE     a look and its retry 10 minutes later both fail (no 'LOOK3 end' or wrapper rc not 0);
  LOOKS_USED     all looks done without any of the above.
'seed scored' of any seed no longer returns; each look prints per-seed counts.
usage: python -I -B wait241_t1_02.py <T5> <first wait min> <step min> <looks>
       python -I -B wait241_t1_02.py --test <look file>...   (judge saved outputs only; no ssh)"""
import datetime
import re
import subprocess
import sys
import time
from pathlib import Path

CHILD_TXT = 5169
KNOWN_JOURNAL = re.compile(r'^(begin|reserve-\d+|closed-\d+|accepted-\d+|primary|supplement|complete)(\.done)?$')
STAGE = re.compile(r'^  (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (\S+) (.*)$', re.M)
JOURNAL = re.compile(r'^  JOURNAL \d{4}-\d\d-\d\d \d\d:\d\d:\d\d (\S+)$', re.M)


def when(s):
    return datetime.datetime.strptime(s, '%Y-%m-%d %H:%M:%S')


def judge(text):
    """Returns (decision, detail lines)."""
    ssh = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(-?\d+)', text)
    if not (ssh and ssh.group(2) == '0' and 'LOOK3 end' in text):
        return 'UNREADABLE', ['ssh ' + (ssh.group(0) if ssh else 'none'), text[-300:]]
    lines = [(when(t), st, rest) for t, st, rest in STAGE.findall(text)]
    child = re.search(r'CHILD (\d+) allowed=(\S+) threads=(\d+) rss_kib=(\d+) vmhwm_kib=(\d+)', text)
    info = ['ssh #' + ssh.group(1)]
    if child:
        info.append('child %s cores %s threads %s rss_kib %s seed_peak_kib %s' % child.groups())
    for t, rest in sorted(((t, rest) for t, st, rest in lines if st == 'COUNT'), key=lambda x: x[1]):
        info.append('count %s (last %s)' % (rest, t))
    staged = [(t, st, rest) for t, st, rest in lines if st != 'COUNT']
    for t, st, rest in staged:
        if st in ('seed_start', 'seed_scored', 'seed_written', 'joint_start', 'joint_end'):
            info.append('%s %s %s' % (st, t, rest.split(' ')[0]))
    if staged:
        t, st, rest = max(staged, key=lambda x: x[0])
        info.append('last stage %s %s %s' % (t, st, rest))
    for key in ('MEM', 'BUSY_8_5S', 'LOAD', 'CHILD_TXT_BYTES', 'EXIT'):
        m = re.search(r'^\S+ \S+ (%s.*)$' % key, text, re.M)
        if m:
            info.append(m.group(1))
    result = [(t, rest) for t, st, rest in staged if st == 'result']
    flags = []
    for t, st, rest in staged:
        if st in ('threads_reset_failed', 'UNKNOWN_STAGE'):
            flags.append('stage %s %s %s' % (t, st, rest))
    exit_none = re.search(r'^\S+ \S+ EXIT none$', text, re.M)
    if not exit_none and not result:
        flags.append('exit record present or unreadable, no result line')
    for name in JOURNAL.findall(text):
        if not KNOWN_JOURNAL.match(name):
            flags.append('journal ' + name)
    size = re.search(r'^\S+ \S+ CHILD_TXT_BYTES (\S+)$', text, re.M)
    if not size or size.group(1) != str(CHILD_TXT):
        flags.append('child.txt bytes ' + (size.group(1) if size else 'missing'))
    if result:
        t, rest = result[-1]
        info.append('result %s %s' % (t, rest))
        if 'status=complete' in rest.split(' ') and not flags:
            return 'RUN_ENDED', info
        return 'STOP_OR_ERROR', info + flags
    if re.search(r'^\S+ \S+ CHILD none$', text, re.M) or not child:
        return 'PROCESS_GONE', info + flags
    if flags:
        return 'STOP_OR_ERROR', info + flags
    return 'CONTINUE', info


def look(here, ssh):
    tag = 'look_t1_' + time.strftime('%m%d%H%M%S')
    r = subprocess.run([sys.executable, '-I', '-B', str(ssh), '10.4.42.241', '--script', str(here / 'formal_look_03.sh'),
                        '--timeout', '180'], cwd=str(ssh.parent), capture_output=True, text=True, encoding='utf-8',
                       errors='replace')
    text = r.stdout + r.stderr
    (here / 't1w' / (tag + '.txt')).write_text(text, encoding='utf-8')
    return tag, text


def main(argv):
    if argv[0] == '--test':
        for f in argv[1:]:
            d, info = judge(Path(f).read_text(encoding='utf-8'))
            print('TEST', Path(f).name, d)
            for x in info:
                print('   ', x)
        return
    t5, first, step, looks = Path(argv[0]), float(argv[1]), float(argv[2]), int(argv[3])
    here = t5 / 'cl1329_keyan11/ndp_t1/r5/l241'
    ssh = t5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
    (here / 't1w').mkdir(exist_ok=True)
    time.sleep(first * 60)
    for i in range(looks):
        tag, text = look(here, ssh)
        d, info = judge(text)
        if d == 'UNREADABLE':
            print(time.strftime('LOOK %Y-%m-%dT%H:%M:%S'), tag, 'UNREADABLE, retry in 10 min', flush=True)
            time.sleep(600)
            tag, text = look(here, ssh)
            d, info = judge(text)
        print(time.strftime('LOOK %Y-%m-%dT%H:%M:%S'), tag, d, '|', ' | '.join(info), flush=True)
        if d != 'CONTINUE':
            print('WAIT_RESULT', d, tag, flush=True)
            return
        time.sleep(step * 60)
    print('WAIT_RESULT LOOKS_USED', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
