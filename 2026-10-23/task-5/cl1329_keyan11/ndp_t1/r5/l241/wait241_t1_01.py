"""PC, research 11, 2026-12-24.  统筹's hourly read-only look at the NDPNet T1 first read (attempt NDPNet-CL1330-T1-a01),
as the S5 waiter ndp_s5_port/l241/wait241_s5_02.py: each look runs formal_look_03.sh on 241 through ssh_log.py (starts,
stops or writes nothing there) and keeps its whole output as t1w/look_t1_<MMDDHHMMSS>.txt beside this script.
Returns (prints one WAIT_RESULT line and exits) when:
  PROCESS_GONE   the t1_run child is no longer there ('CHILD none');
  STOP_OR_ERROR  a stop or error record shows: the 'result' log line, 'threads reset failed', a stage name outside the
                 run's own list (UNKNOWN_STAGE), admin/exit.json present, a journal name outside begin / reserve-<seed> /
                 closed-<seed> / accepted-<seed> / primary / supplement / complete (each with or without .done), or
                 admin/child.txt no longer 5,169 bytes (its size at the end of rehearsal r08 and at the 19:46 look);
  SEED1_DONE     'seed scored' of the first seed 20261006 shows; prints the extrapolated end and total duration;
  UNREADABLE     a look and its retry 10 minutes later both fail (no 'LOOK3 end' or wrapper rc not 0);
  LOOKS_USED     all looks done without any of the above.
Extrapolation at SEED1_DONE (not a measurement): per seed = seed 20261006 start to its 'seed written' (to 'seed scored'
if written is not yet logged); end = that seed's last time + 2 x per seed + 113.7 s (joint and result, measured in
rehearsal r08: formal_estimate_02_run02_r08.txt line 8); total = end - the 'accepted' line.
usage: python -I -B wait241_t1_01.py <T5> <first wait min> <step min> <looks>
       python -I -B wait241_t1_01.py --test <look file>...   (judge saved outputs only; no ssh)"""
import datetime
import re
import subprocess
import sys
import time
from pathlib import Path

SEED1 = '20261006'
CHILD_TXT = 5169
JOINT_S = 113.7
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
    counts = [(t, rest) for t, st, rest in lines if st == 'COUNT']
    for t, rest in sorted(counts, key=lambda x: x[1]):
        info.append('count %s (last %s)' % (rest, t))
    staged = [(t, st, rest) for t, st, rest in lines if st != 'COUNT']
    if staged:
        t, st, rest = max(staged, key=lambda x: x[0])
        info.append('last stage %s %s %s' % (t, st, rest))
    for key in ('MEM', 'BUSY_8_5S', 'LOAD', 'CHILD_TXT_BYTES', 'EXIT'):
        m = re.search(r'^\S+ \S+ (%s.*)$' % key, text, re.M)
        if m:
            info.append(m.group(1))
    flags = []
    for t, st, rest in staged:
        if st in ('result', 'threads_reset_failed', 'UNKNOWN_STAGE'):
            flags.append('stage %s %s %s' % (t, st, rest))
    if not re.search(r'^\S+ \S+ EXIT none$', text, re.M):
        flags.append('exit record present or unreadable')
    for name in JOURNAL.findall(text):
        if not KNOWN_JOURNAL.match(name):
            flags.append('journal ' + name)
    size = re.search(r'^\S+ \S+ CHILD_TXT_BYTES (\S+)$', text, re.M)
    if not size or size.group(1) != str(CHILD_TXT):
        flags.append('child.txt bytes ' + (size.group(1) if size else 'missing'))
    if re.search(r'^\S+ \S+ CHILD none$', text, re.M) or not child:
        return 'PROCESS_GONE', info + flags
    if flags:
        return 'STOP_OR_ERROR', info + flags
    seed = {}
    for t, st, rest in staged:
        if ('seed=' + SEED1 + ' ') in rest + ' ':
            seed.setdefault(st, t)
    if 'seed_scored' in seed:
        start = seed['seed_start']
        last = seed.get('seed_written', seed['seed_scored'])
        per = (last - start).total_seconds()
        accepted = min(t for t, st, rest in staged if st == 'accepted')
        end = last + datetime.timedelta(seconds=2 * per + JOINT_S)
        info.append('ESTIMATE seed %s start %s scored %s written %s per_seed_s %.0f (%.2f h) | extrapolated end %s '
                    '| total from accepted %s: %.2f h (extrapolated, not measured)'
                    % (SEED1, start, seed['seed_scored'], seed.get('seed_written', 'not yet'), per, per / 3600,
                       end.strftime('%Y-%m-%d %H:%M'), accepted, (end - accepted).total_seconds() / 3600))
        return 'SEED1_DONE', info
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
