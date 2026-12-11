"""CL565 W5: the deadlines of alarm v3.1, derived from saved records and source files (reason: checks/s19_watch_v5_4.reason.txt).
The ten constants of records/s18_deadlines_1.txt are copied unchanged; D_RESTART and D_THIRD are derived from D_LAUNCH as sealed item W3
says, and the 600 s is checked against the daemon's idle sleep.  Every value is read by a regular expression from a named file, never
typed; each input is printed with its file and line.
usage (from the task directory): python -B checks/s19_derive_deadlines_v2.py
It writes records/s19_deadlines_2.txt (exclusive create) and prints the same.  No network, nothing else written.
Files read, and only these: records/s18_deadlines_1.txt, records/s19_own_judgment_before_agents.md, remote/formal_daemon_v3_2.py."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
OUT = []
CACHE = {}
OLD, SEALED, D = 'records/s18_deadlines_1.txt', 'records/s19_own_judgment_before_agents.md', 'remote/formal_daemon_v3_2.py'


def say(text=''):
    OUT.append(text)


def lines(rel):
    if rel not in CACHE:
        CACHE[rel] = (H / rel).read_bytes().decode('utf-8').splitlines()
    return CACHE[rel]


def every(rel, pattern, lo=1, hi=10 ** 9):
    return [(m, i) for i, x in enumerate(lines(rel), 1) if lo <= i <= hi for m in [re.search(pattern, x)] if m]


def one(rel, pattern, lo=1, hi=10 ** 9):
    """The single line of rel matching pattern; anything but exactly one match stops the script."""
    hits = every(rel, pattern, lo, hi)
    assert len(hits) == 1, (rel, pattern, [i for _, i in hits])
    return hits[0]


def cite(name, value, rel, i):
    say('INPUT %-30s = %-10s | %s:%d | %s' % (name, value, rel, i, lines(rel)[i - 1].strip()[:150]))
    return value


say('DEADLINES for checks/s19_watch_alarm_v3_1.py, derived by checks/s19_derive_deadlines_v2.py')
say('Only saved records and source files are read.')
say()
say('## inputs: the ten constants of %s, unchanged' % OLD)
old = {}
for m, i in every(OLD, r'^CONST ([A-Z_]+) (\d+)$'):
    old[m.group(1)] = cite('old_' + m.group(1), int(m.group(2)), OLD, i)
assert sorted(old) == sorted(['D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'STALE_DEFAULT', 'ROUND_AGE_MAX',
                              'AGAIN_EVERY', 'MISMATCH_READINGS']), old
m, i = one(OLD, r'^  formula: ceil600\(first_pair_runs x card_state_smi_calls x nvidia_smi_timeout_s \+ first_pair_runs x checker_timeout_s\)$')
cite('d_launch_formula', 'code bound', OLD, i)

say()
say('## inputs: sealed W3 and W5')
m, i = one(SEALED, r'`restart_overdue`：.*restart_pending 超过 (D_[A-Z]+)，每个 run 报一次')
W3_RESTART = cite('sealed_W3_restart_base', m.group(1), SEALED, i)
m, i = one(SEALED, r'`third_seed_overdue`：.*超过 (D_[A-Z]+) \+ (\d+) 秒')
W3_THIRD = cite('sealed_W3_third_base', m.group(1), SEALED, i)
W3_THIRD_ADD = cite('sealed_W3_third_add_s', int(m.group(2)), SEALED, i)
m, i = one(SEALED, r'^- W5 .*新期限用已有的 (D_[A-Z]+) 推出')
W5_BASE = cite('sealed_W5_base', m.group(1), SEALED, i)
assert W3_RESTART == W3_THIRD == W5_BASE == 'D_LAUNCH', (W3_RESTART, W3_THIRD, W5_BASE)

say()
say('## inputs: the daemon (what a restart and the third seed go through)')
m, i = one(D, r'time\.sleep\((\d+) if young else (\d+)\)')
SLEEP_IDLE = cite('daemon_sleep_s', int(m.group(2)), D, i)
m, i = one(D, r"capture_output=True, text=True, timeout=(\d+)\)\.stdout$")
T_SMI = cite('nvidia_smi_timeout_s', int(m.group(1)), D, i)
lo, hi = one(D, r'^def card_state\(\):$')[1], one(D, r'^def card_idle\(')[1]
SMI_PER_STATE = len(every(D, r'^\s+for line in smi\(\[', lo, hi))
assert SMI_PER_STATE == 2
m, i = one(D, r"'--version', str\(version\)\], capture_output=True, text=True, timeout=(\d+)\)$")
T_CHECKER = cite('checker_timeout_s', int(m.group(1)), D, i)
m, i = one(D, r"^\s+if info\.get\('restart_pending'\) and info\['card'\] not in busy and card_idle\(info\['card'\], own\)\[0\]:$")
cite('restart_needs_idle_card', 'premise', D, i)
m, i = one(D, r"^\s+info\['restart_pending'\] = False$", i, i + 1)
cite('restart_flag_cleared_before_launch', 'premise', D, i)
m, i = one(D, r"^\s+if launch\(s, \[\(info\['seed'\], info\['card'\], info\['version'\] \+ 1\)\], 'restart'\):$")
cite('restart_is_one_launch', 'one run', D, i)
m, i = one(D, r"^\s+if info\['state'\] == 'finished' and info\['seed'\] != THIRD and info\['card'\] not in busy and card_idle\(info\['card'\], own\)\[0\]:$")
cite('third_needs_finished_idle_card', 'premise', D, i)
m, i = one(D, r"^\s+s\['third_started'\] = True$")
cite('third_started_before_launch', 'premise', D, i)
m, i = one(D, r"^\s+launch\(s, \[\(THIRD, info\['card'\], 1\)\], 'third'\)$")
cite('third_is_one_launch', 'one run', D, i)

say()
say('## deadlines')
ONE_LAUNCH = SMI_PER_STATE * T_SMI + T_CHECKER
say('DERIVED one_launch_bound = card_idle %d smi calls x %d s + one checker %d s = %d s (code bound; make_config has no timeout)'
    % (SMI_PER_STATE, T_SMI, T_CHECKER, ONE_LAUNCH))
D_RESTART = old['D_LAUNCH']
assert ONE_LAUNCH <= D_RESTART
say('DEADLINE D_RESTART = %d s' % D_RESTART)
say('  formula: D_LAUNCH (sealed W3: restart_pending longer than D_LAUNCH)')
say('  values:  %d; one restart is one launch: %d s <= %d s' % (D_RESTART, ONE_LAUNCH, D_RESTART))
say('  kind:    sealed judgment on a code bound')
say('  use:     restart_overdue, and the end of a restart window for state_stale and no_run_left')
assert W3_THIRD_ADD == SLEEP_IDLE, (W3_THIRD_ADD, SLEEP_IDLE)
D_THIRD = old['D_LAUNCH'] + W3_THIRD_ADD
say('DEADLINE D_THIRD = %d s' % D_THIRD)
say('  formula: D_LAUNCH + sealed_W3_third_add_s (= daemon_sleep_s)')
say('  values:  %d + %d = %d; the third seed is started on a loop after the one that marked the finished run, at most one idle sleep '
    '(%d s) later' % (old['D_LAUNCH'], W3_THIRD_ADD, D_THIRD, SLEEP_IDLE))
say('  kind:    sealed judgment on a code bound')
say('  use:     third_seed_overdue, and the end of the third-seed window for state_stale and no_run_left')
rows = [(k, old[k]) for k in ('D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'STALE_DEFAULT', 'ROUND_AGE_MAX',
                              'AGAIN_EVERY', 'MISMATCH_READINGS')] + [('D_RESTART', D_RESTART), ('D_THIRD', D_THIRD)]

say()
say('## constants (copied by checks/s19_make_watch_v5_4.py; compared again by checks/s19_drill_watch_v4.py)')
for name, v in rows:
    say('CONST %s %d' % (name, v))
text = '\n'.join(OUT) + '\n'
with open(H / 'records/s19_deadlines_2.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(text, end='')
