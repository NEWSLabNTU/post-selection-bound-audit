"""CL543 stop report: every file:line and count, taken by script from the files.  An anchor must match exactly once; otherwise ANCHOR_PROBLEM.
Scope: named files of this task only.  Compares nothing to a wanted result except the uniqueness of the anchors."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
P = {}


def lines(rel):
    if rel not in P:
        P[rel] = (H / rel).read_text(encoding='utf-8', errors='replace').replace('\r', '').split('\n')
    return P[rel]


def one(rel, text, start=0):
    hit = [i for i, l in enumerate(lines(rel)) if l.startswith(text) and i >= start]
    return hit


def at(tag, rel, text, end=None):
    hit = one(rel, text)
    if len(hit) != 1:
        print('ANCHOR_PROBLEM %s %s hits=%d' % (tag, rel, len(hit)))
        return
    last = hit[0]
    if end is not None:
        last = one(rel, end, hit[0])[0]
    where = '%d' % (hit[0] + 1) if last == hit[0] else '%d-%d' % (hit[0] + 1, last + 1)
    print('REF %-22s %s:%s' % (tag, rel, where))


M, S, B, R = 'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r2.sh', 'remote/release_hold_r2.sh'
for name, f in (('migrate', M), ('stop', S), ('start', B)):
    for g in ('group1', 'group2', 'group3', 'hold_ok', 'no_workers', 'quiet', 'space_ok'):
        at('%s.%s' % (name, g), f, g + '() {', '}')
at('migrate.precondition', M, '  group1 || refuse')
at('stop.precondition', S, '  group1 || refuse')
at('start.precondition', B, '  group3 || refuse')
at('release.other_running', R, '  [ "$(printf \'%s\\n\' "$names" | grep \'[.]running$\')" = HOLD_CL522.running ]')

W, A, L = 'remote/watch_launch_v4_1.sh', 'checks/s09_log_alarm_v1.py', 'checks/s15_start_watcher_v1.sh'
at('watcher.options', W, 'K="$(cd')
at('watcher.pause', W, 'pause() {')
at('watcher.probe241', W, '  if ! ssh -o BatchMode=yes')
at('watcher.probe142', W, '  r=$(ssh $O')
at('watcher.round_line', W, '  echo "$(date -Iseconds) [$MODE] $r')
at('watcher.exit7', W, '  if [ -n "$low" ]; then echo "DISK_ALARM"')
at('alarm.round', A, 'ROUND = re.compile')
at('alarm.conditions', A, '    return {\'loop_error\'', '            \'ok19_while_low\'')
at('alarm.return_event', A, '                return 10')
at('alarm.return_drill', A, '            return 0')
at('launcher.start', L, 'bash remote/watch_launch_v4_1.sh launch')
at('launcher.wait', L, 'wait "$p"', 'exit "$rc"')
C = 'checks/s07_local_processes_v1.py'
at('process_check.age', C, 'def log_age(', '    return age')
at('process_check.watcher', C, '    log_age(\'watcher\'')
V = 'checks/s13_watch_alarm_v2_1.py'
at('draft_alarm.stale', V, '        if time.time() - newest >= a.stale:', '            return 11')

for tag, rel, head in (('R1', 'records/s16_counts_2.txt', 'COUNT_REHEARSAL '), ('R2_drill', 'records/s16_watch_drill_2.txt', 'WATCH_DRILL '),
                       ('R2_chain', 'records/s16_chain_freeze_fails_2.txt', 'CHAIN_REHEARSAL '),
                       ('R5_rehearsal_v1', 'records/s16_end_watcher_rehearsal_1.txt', 'END_WATCHER_REHEARSAL ')):
    for l in lines(rel):
        if l.startswith(head) or (l.startswith('WORLD_DRIVER_EXIT')):
            print('RESULT %s %s' % (tag, l))
for rel in ('records/s16_counts_after_check.txt', 'records/s16_watch_after_check.txt', 'records/s16_package_after_check.txt'):
    print('AFTER_CHECK %s bytes=%d' % (rel, (H / rel).stat().st_size))
for rel in ('records/s16_counts_before.sha256', 'records/s16_watch_before.sha256'):
    n = bad = 0
    for l in lines(rel):
        if l.strip():
            want, f = l.split(None, 1)
            n += 1
            bad += hashlib.sha256((H / f.lstrip('*')).read_bytes()).hexdigest() != want
    print('PINS_NOW %s files=%d different=%d' % (rel, n, bad))

pattern = re.compile(r'^(\S+) \[launch\] first1000=.* acked=(\S+)$')
got = {}
for l in lines('raw/watch_launch_v4_1.log'):
    m = pattern.match(l)
    if m and m.group(1) >= '2026-11-23T01:07':
        got.setdefault(m.group(2), []).append(m.group(1))
for k in sorted(got):
    print('ROUNDS acked=%s count=%d last_two=%s' % (k, len(got[k]), ','.join(got[k][-2:])))
print('END_REPORT_FACTS')
