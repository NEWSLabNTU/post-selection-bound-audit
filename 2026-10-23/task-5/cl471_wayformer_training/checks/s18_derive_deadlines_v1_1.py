"""CL555 ruling 2: derive every deadline of alarm v3 and the round age of process check v3 from saved records and source files.
v1_1 replaces v1 (never run): wording of three printed statements only, see checks/s18_derive_deadlines_v1_1.reason.txt.
Every value is read by a regular expression from a named file, never typed; each input is printed with its file and line.
usage (from the task directory): python -B checks/s18_derive_deadlines_v1_1.py
It writes records/s18_deadlines_1.txt (exclusive create) and prints the same.  No network, nothing else written.
Files read, and only these: records/s18_measure_142_1.txt, records/s18_measure_hash_142_2.txt, records/s18_condition_intervals_1.txt,
records/s18_own_judgment_before_agents.md, records/s15_chain_checker_refuses_1.txt, records/s15_chain_freeze_fails_1.txt,
remote/repack_daemon.sh, remote/formal_daemon_v3_2.py, remote/make_frozen.py, remote/watch_v5_2.py, remote/watch_probe_v5_1.py,
remote/launch_preconditions_v1.py, entry/entry_samples.py, entry/train_entry.py, checks/s13_watch_alarm_v2_1.py,
checks/s13_make_package_r2b.py."""
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
OUT = []
CACHE = {}


def say(text=''):
    OUT.append(text)


def lines(rel):
    if rel not in CACHE:
        CACHE[rel] = (H / rel).read_bytes().decode('utf-8').splitlines()
    return CACHE[rel]


def every(rel, pattern, lo=1, hi=10 ** 9):
    return [(m, i) for i, x in enumerate(lines(rel), 1) if lo <= i <= hi for m in [re.search(pattern, x)] if m]


def one(rel, pattern, lo=1, hi=10 ** 9):
    """The single line of rel (between lines lo and hi) matching pattern; anything but exactly one match stops the script."""
    hits = every(rel, pattern, lo, hi)
    assert len(hits) == 1, (rel, pattern, [i for _, i in hits])
    return hits[0]


def cite(name, value, rel, i):
    say('INPUT %-34s = %-22s | %s:%d | %s' % (name, value, rel, i, lines(rel)[i - 1].strip()[:140]))
    return value


def ceil600(x):
    return int(math.ceil(x / 600.0) * 600)


def num(text):
    return int(text.replace(',', ''))


D = 'remote/formal_daemon_v3_2.py'
MEASURE, HASH, COND, SEALED = 'records/s18_measure_142_1.txt', 'records/s18_measure_hash_142_2.txt', 'records/s18_condition_intervals_1.txt', \
    'records/s18_own_judgment_before_agents.md'

say('DEADLINES for checks/s18_watch_alarm_v3.py and checks/s18_local_processes_v3.py, derived by checks/s18_derive_deadlines_v1_1.py')
say('Only saved records and source files are read.  ceil600 = rounded up to a whole 10 minutes.')
say()
say('## inputs')
m, i = one('remote/repack_daemon.sh', r'^\s*sleep (\d+)\s*$')
REPACK_SLEEP = cite('repack_loop_sleep_s', int(m.group(1)), 'remote/repack_daemon.sh', i)
m, i = one('remote/repack_daemon.sh', r'\[ ! -e \$L/SHA256SUMS_LZF\.txt \] && \[ -z "\$\(ls \$RM/\*\.running 2>/dev/null\)" \]; then$')
cite('sums_wait_no_running_marker', 'premise', 'remote/repack_daemon.sh', i)
m, i = one('remote/watch_probe_v5_1.py', r"d\['hold'\] = 'HOLD_CL522\.running' in marks")
cite('hold_is_a_running_marker', 'premise', 'remote/watch_probe_v5_1.py', i)
m, i = one('remote/repack_daemon.sh', r'nice -n 19 sha256sum .*echo \$d/0\.h5 \$d/file_list\.pkl')
cite('sums_hash_every_0h5', 'premise', 'remote/repack_daemon.sh', i)
m, i = one('checks/s13_make_package_r2b.py', r'"  markers_ok \|\| refuse \\"\$WHY\\"\\n  repack_ok \|\| refuse \\"\$WHY\\"\\n"\),$')
cite('release_calls_markers_ok_repack_ok', 'context', 'checks/s13_make_package_r2b.py', i)
m, i = one(MEASURE, r'^LZF_BYTES (\d+) (\d+)$')
N_BATCHES = cite('lzf_batches', int(m.group(1)), MEASURE, i)
LZF_BYTES = cite('lzf_bytes_20', int(m.group(2)), MEASURE, i)
assert N_BATCHES == 20
m, i = one(HASH, r'^FILE (\d+) (\S+)$')
FILE_BYTES = cite('hashed_file_bytes', int(m.group(1)), HASH, i)
m, i = one(HASH, r'^HASH_1GIB start=([\d.]+) end=([\d.]+) pipe_rc=(\d+) (\d+)$')
assert m.group(3) == '0' and m.group(4) == '0', m.group(0)
T_GIB = cite('hash_1gib_s_142', round(float(m.group(2)) - float(m.group(1)), 6), HASH, i)
assert FILE_BYTES >= 2 ** 30
m, i = one(MEASURE, r'^HASH_1GIB start=([\d.]+) end=([\d.]+)$')
bad = round(float(m.group(2)) - float(m.group(1)), 6)
m2, i2 = one(MEASURE, r"^dd: failed to open '(\S+)'")
say('EXCLUDED hash_1gib_s in %s:%d = %s s: the dd behind it failed (%s:%d), so it hashed nothing' % (MEASURE, i, bad, MEASURE, i2))
RATE = 2 ** 30 / T_GIB
T_HASH20 = LZF_BYTES / RATE
say('DERIVED hash_rate_142 = 2^30 B / %s s = %.0f B/s (assumes HASH_1GIB means 2^30 bytes; the record does not show the dd command)' % (T_GIB, RATE))
say('DERIVED t_hash_20_lzf = %d B / %.0f B/s = %.1f s (one reader)' % (LZF_BYTES, RATE, T_HASH20))

m, i = one(D, r'time\.sleep\((\d+) if young else (\d+)\)')
SLEEP_YOUNG = cite('daemon_sleep_young_s', int(m.group(1)), D, i)
SLEEP_IDLE = cite('daemon_sleep_s', int(m.group(2)), D, i)
m, i = one(D, r"capture_output=True, text=True, timeout=(\d+)\)\.stdout$")
T_SMI = cite('nvidia_smi_timeout_s', int(m.group(1)), D, i)
lo = one(D, r'^def card_state\(\):$')[1]
hi = one(D, r'^def card_idle\(')[1]
smi_calls = every(D, r'^\s+for line in smi\(\[', lo, hi)
for _, j in smi_calls:
    cite('card_state_smi_call', 1, D, j)
SMI_PER_STATE = len(smi_calls)
assert SMI_PER_STATE == 2
m, i = one(D, r'^\s+used, apps = card_state\(\)$')
cite('card_idle_calls_card_state', 1, D, i)
m, i = one(D, r'^FIRST = \[(.+)\]$')
N_FIRST = cite('first_pair_runs', len(re.findall(r"\(\d+, '\w+'\)", m.group(1))), D, i)
assert N_FIRST == 2
m, i = one(D, r'^\s+ok = \[card_idle\(c\) for _, c in FIRST\]$')
cite('first_idle_check', 'card_idle per run', D, i)
m, i = one(D, r"'--version', str\(version\)\], capture_output=True, text=True, timeout=(\d+)\)$")
T_CHECKER = cite('checker_timeout_s', int(m.group(1)), D, i)
m, i = one(D, r'^\s+ready = \[checked_run\(s, seed, card, version, where\) for seed, card, version in plan\]$')
cite('both_checked_then_spawned', 'premise', D, i)
m, i = one(D, r'^\s+for rec in ready:$')
cite('spawn_loop', 'premise', D, i)
m, i = one(D, r"make_frozen\.py', CODE \+ '/entry'")
assert 'timeout' not in lines(D)[i - 1]
cite('make_frozen_call_no_timeout', 'unbounded', D, i)
m, i = one(D, r"r = subprocess\.run\(\[PY, '-B', W \+ '/tools/make_config_v2\.py'")
assert not any('timeout' in lines(D)[j - 1] for j in range(i, i + 3))
cite('make_config_call_no_timeout', 'unbounded', D, i)
m, i = one('remote/make_frozen.py', r'^\s+art, fls = sha\(h5\), sha\(fl\)$')
cite('make_frozen_hashes_each_0h5', 'premise', 'remote/make_frozen.py', i)
plo, phi = one(D, r'^def prepare\(s\):$')[1], one(D, r'^def make_run\(')[1]
saves = every(D, r'^\s+save_state\(s\)$', plo, phi)
assert len(saves) == 1
cite('prepare_saves_only_at_end', 'premise', D, saves[0][1])
mlo = one(D, r'^def main\(\):$')[1]
loop_saves = every(D, r'^ {12}save_state\(s\)$', mlo)
assert len(loop_saves) == 1
cite('loop_save_each_iteration', 'premise', D, loop_saves[0][1])
m, i = one(COND, r'^CONDITION_INTERVALS max=(\d+) over_720=(\d+)$')
COND_MAX = cite('condition_interval_max_142', int(m.group(1)), COND, i)
W_ITER = SLEEP_IDLE + SMI_PER_STATE * T_SMI
say('DERIVED daemon_iteration_bound = sleep %d + %d smi calls x %d s = %d s (code bound); 142 measured max %d s <= bound: %s'
    % (SLEEP_IDLE, SMI_PER_STATE, T_SMI, W_ITER, COND_MAX, COND_MAX <= W_ITER))
assert COND_MAX <= W_ITER

ES, TE = 'entry/entry_samples.py', 'entry/train_entry.py'
blo = one(ES, r'^def check_read_binding\(dataset, roots, frozen_roots, sha256_file\):$')[1]
bhi = one(ES, r'^def parse_manifest\(')[1]
cite('check_read_binding', 'def', ES, blo)
m, i = one(ES, r'^    for root in roots:$', blo, bhi)
cite('binding_loops_every_root', 'premise', ES, i)
m, i = one(ES, r"^\s+elif sha256_file\(expected\) != frozen\.get\('artifact_sha256'\):$", blo, bhi)
cite('binding_hashes_whole_0h5', 'premise', ES, i)
m, i = one(TE, r"problems = entry_samples\.check_read_binding\(dataset, values\['train_roots'\], frozen_roots, sha256_file\)")
cite('caller_build_data', 'premise', TE, i)
m, i = one(TE, r'^def build_data\(rt, values, cfg, events\):$')
cite('build_data', 'def', TE, i)
m, i = one(TE, r'^\s+dataset, rows = build_data\(rt, values, cfg, events\)$')
cite('build_data_called', 'every train start', TE, i)
m, i = one(TE, r'^\s+reservation = guard\.open\(files\)$')
cite('reservation_after_build', 'premise', TE, i)
m, i = one(TE, r'^\s+files\.makedirs\(run_dir\)$')
cite('run_dir_created_after', 'premise', TE, i)
m, i = one(TE, r"self\.timing_path = os\.path\.join\(run_dir, 'timing_rank%d\.jsonl' % rank\)")
cite('timing_file_path', 'premise', TE, i)
m, i = one(TE, r'files\.append_row\(self\.timing_path, ')
cite('timing_row_per_step_end', 'premise', TE, i)
m, i = one(TE, r'^\s+run_fit\(trainer, model, loader, ckpt_path\)$')
cite('fit_after_all_that', 'premise', TE, i)
m, i = one('remote/launch_preconditions_v1.py', r"the entry's check_read_binding re-hashes all 20 at every start")
cite('checker_says_so_too', 'premise', 'remote/launch_preconditions_v1.py', i)

runs, cur = [], None
for i, x in enumerate(lines(MEASURE), 1):
    if x.startswith('RUN '):
        cur = {'run': x[4:].strip(), 'line': i}
        runs.append(cur)
    m = re.match(r'^TIMING timing_rank0\.jsonl rows=(\d+) span_s=([\d.]+) first_before_batch_s=([\d.]+) max_inner_gap_s=([\d.]+) '
                 r'epoch_cross_gaps_s=\[([\d., ]+)\]$', x)
    if m and cur is not None:
        cur.update(span=float(m.group(2)), gap=float(m.group(4)), cross=max(float(v) for v in m.group(5).split(',')), tline=i)
    if x.startswith('MTIMES ') and cur is not None:
        cur.update(record=int(re.search(r"'run_record\.json': (\d+)", x).group(1)),
                   timing=int(re.search(r"'timing_rank0\.jsonl': (\d+)", x).group(1)), mline=i)
assert len(runs) == 5 and all({'span', 'record', 'timing'} <= set(r) for r in runs), runs
for r in runs:
    r['post'] = r['timing'] - r['span'] - r['record']
    say('INPUT run_on_142 %s | %s:%d,%d | span_s %.3f, mtime run_record %d, mtime timing %d -> first row - run_record = %.1f s; '
        'max gap in epoch %.3f s, across epochs %.3f s' % (r['run'], MEASURE, r['tline'], r['mline'], r['span'], r['record'], r['timing'],
                                                           r['post'], r['gap'], r['cross']))
T_POST = max(r['post'] for r in runs)
GAP_MAX = max(max(r['gap'], r['cross']) for r in runs)
say('DERIVED post_reservation_to_first_row_max = %.1f s (142 measured, one batch; first row taken as timing mtime - span_s)' % T_POST)
say('DERIVED max_timing_gap_142 = %.3f s (142 measured, one batch)' % GAP_MAX)

m, i = one('records/s15_chain_freeze_fails_1.txt', r'^OK\s+\[\s*([\d.]+) s\] within 1500 s: the daemon latched and said why')
t_ff = cite('standin_freeze_fails_latch_s', float(m.group(1)), 'records/s15_chain_freeze_fails_1.txt', i)
m, i = one('records/s15_chain_checker_refuses_1.txt', r'^OK\s+\[\s*([\d.]+) s\] within 1500 s: the daemon latched and said why')
t_cr = cite('standin_checker_latch_s', float(m.group(1)), 'records/s15_chain_checker_refuses_1.txt', i)
say('DERIVED local stand-in: whole prepare + idle check + make_config + checker latched %.1f s after a prepare that failed at root 5 '
    '(two runs, cross-run, indicative only): the stand-in lzf files are small, so this is NOT used for any deadline' % (t_cr - t_ff))

m, i = one('remote/watch_v5_2.py', r'^TIMEOUT = (\d+)$')
W_TIMEOUT = cite('watcher_timeout_s', int(m.group(1)), 'remote/watch_v5_2.py', i)
m, i = one('remote/watch_v5_2.py', r"ap\.add_argument\('--interval', type=float, default=([\d.]+)\)")
W_INTERVAL = cite('watcher_interval_s', int(float(m.group(1))), 'remote/watch_v5_2.py', i)
m, i = one('checks/s13_watch_alarm_v2_1.py', r"ap\.add_argument\('--stale', type=float, default=([\d.]+)\)")
STALE = cite('alarm_v21_stale_default_s', int(float(m.group(1))), 'checks/s13_watch_alarm_v2_1.py', i)

m, i = one(SEALED, r'^C1 D_sums = .*→ ([\d,]+) s。')
S_C1 = cite('sealed_C1', num(m.group(1)), SEALED, i)
m, i = one(SEALED, r'^C2 D_freeze = .*约 ([\d,]+)[–-]([\d,]+) s。')
S_C2 = cite('sealed_C2', (num(m.group(1)), num(m.group(2))), SEALED, i)
m, i = one(SEALED, r'^C3 D_launch = .*→ ([\d,]+) s；')
S_C3 = cite('sealed_C3', num(m.group(1)), SEALED, i)
m, i = one(SEALED, r'^C4 D_first_step：.*约 ([\d,]+)[–-]([\d,]+) s。')
S_C4 = cite('sealed_C4', (num(m.group(1)), num(m.group(2))), SEALED, i)
m, i = one(SEALED, r'再乘 ([\d.]+) →')
MARGIN = cite('sealed_C4_margin', float(m.group(1)), SEALED, i)
m, i = one(SEALED, r'^C5 D_stall = ([\d,]+) s（')
S_C5 = cite('sealed_C5', num(m.group(1)), SEALED, i)
m, i = one(SEALED, r'^C6 D_state = ([\d,]+) s（')
S_C6 = cite('sealed_C6', num(m.group(1)), SEALED, i)
m, i = one(SEALED, r'（≤ (\d+) 分钟）')
ROUND_MIN = cite('sealed_D1_minutes', int(m.group(1)), SEALED, i)
m, i = one(SEALED, r'此后每再连续 (\d+) 次')
AGAIN = cite('sealed_B9_every', int(m.group(1)), SEALED, i)
m, i = one(SEALED, r'连续(两)次好读数都不符才报')
MISMATCH = cite('sealed_B3_readings', {'两': 2}[m.group(1)], SEALED, i)

say()
say('## C4: does the entry hash all 20 H5 files at start?')
say('YES.  entry/entry_samples.py check_read_binding loops over every bound root and computes sha256_file of the whole <h5_dir>/0.h5 '
    '(lines cited above: binding_loops_every_root, binding_hashes_whole_0h5).  The only call in entry/train_entry.py is in build_data '
    '(caller_build_data), run at every train start (build_data_called) before the reservation, before the run directory exists and before '
    'fit (reservation_after_build, run_dir_created_after, fit_after_all_that); timing_rank0.jsonl gets its first row at the end of the first '
    'step (timing_row_per_step_end).  So the timing file cannot appear before 20 x 0.h5 have been read in full; launch_preconditions_v1.py '
    'says the same (checker_says_so_too).  The first pair is checked, then spawned back to back (both_checked_then_spawned, spawn_loop), so '
    'two entries hash the same 161 GB at once: upper bound %d x t_hash_20_lzf.' % N_FIRST)

say()
say('## deadlines')
rows = []


def deadline(name, value, formula, values, kind, use):
    rows.append((name, value))
    say('DEADLINE %s = %d s' % (name, value))
    say('  formula: %s' % formula)
    say('  values:  %s' % values)
    say('  kind:    %s' % kind)
    say('  use:     %s' % use)


x = 2 * (REPACK_SLEEP + T_HASH20)
deadline('D_SUMS', ceil600(x), 'ceil600(2 x (repack_loop_sleep_s + lzf_bytes_20 / hash_rate_142))',
         '2 x (%d + %.1f) = %.1f' % (REPACK_SLEEP, T_HASH20, x), '142 measured (bytes, hash rate) + code (repack sleep)',
         'first round with the hold gone -> SHA256SUMS_LZF present: sums_overdue')
x = W_ITER + 2 * T_HASH20
deadline('D_FREEZE', ceil600(x), 'ceil600(daemon_iteration_bound + 2 x t_hash_20_lzf)',
         '%d + 2 x %.1f = %.1f' % (W_ITER, T_HASH20, x),
         '142 measured (hash rate; make_frozen hashes every 0.h5) + code bound (720 s wait, 142 measured max %d s); not a local stand-in' % COND_MAX,
         'first round with the sums -> prepared: freeze_overdue')
x = N_FIRST * SMI_PER_STATE * T_SMI + N_FIRST * T_CHECKER
deadline('D_LAUNCH', ceil600(x), 'ceil600(first_pair_runs x card_state_smi_calls x nvidia_smi_timeout_s + first_pair_runs x checker_timeout_s)',
         '%d x %d x %d + %d x %d = %d (make_config has no timeout in code)' % (N_FIRST, SMI_PER_STATE, T_SMI, N_FIRST, T_CHECKER, x),
         'code bound', 'first round with prepared -> a run in the state: launch_overdue')
x = MARGIN * (N_FIRST * T_HASH20 + T_POST)
deadline('D_FIRST_STEP', ceil600(x), 'ceil600(sealed_C4_margin x (first_pair_runs x t_hash_20_lzf + post_reservation_to_first_row_max))',
         '%s x (%d x %.1f + %.1f) = %.1f' % (MARGIN, N_FIRST, T_HASH20, T_POST, x),
         '142 measured (hash rate; startup after the reservation on one batch) + code (C4: all 20 hashed at each start) + sealed margin; '
         'imports and the 20-root dataset build before the hash are not measured on 142 and sit only in the margin',
         'first round showing the run -> its timing_rank0.jsonl exists: first_step_overdue')
x = 2 * W_INTERVAL
deadline('D_STALL', x, '2 x watcher_interval_s', '2 x %d = %d; 142 measured max gap %.3f s; daemon_iteration_bound %d < %d, so a run that ended '
         'is normally marked by the daemon before a stall could be raised' % (W_INTERVAL, x, GAP_MAX, W_ITER, x), 'code bound (watcher interval)',
         'running run, timing file present, server_epoch - mtime: training_stalled')
x = 2 * W_ITER
deadline('D_STATE', x, '2 x daemon_iteration_bound', '2 x %d = %d; 142 measured max interval %d s' % (W_ITER, x, COND_MAX),
         'code bound (daemon iteration, CL555 ruling 1 item 2)', 'daemon present, server_epoch - state_mtime, outside freeze and launch windows: state_stale')
x = 2 * (W_INTERVAL + W_TIMEOUT)
assert x == STALE
deadline('STALE_DEFAULT', x, '2 x (watcher_interval_s + watcher_timeout_s)', '2 x (%d + %d) = %d, equal to the v2.1 default' % (W_INTERVAL, W_TIMEOUT, x),
         'code bound (unchanged from v2.1)', 'alarm exit 11 when no new round arrives')
x = ROUND_MIN * 60
assert x >= W_INTERVAL + W_TIMEOUT
deadline('ROUND_AGE_MAX', x, 'sealed_D1_minutes x 60', '%d x 60 = %d; normal newest-round age bound = interval %d + timeout %d = %d <= %d'
         % (ROUND_MIN, x, W_INTERVAL, W_TIMEOUT, W_INTERVAL + W_TIMEOUT, x), 'sealed judgment, checked against the code bound',
         'process check v3: the watcher is fresh while its newest ROUND epoch is at most this old')
say('COUNT AGAIN_EVERY = %d failed readings after the second (sealed B9; about %d-%d s at the watcher interval)'
    % (AGAIN, AGAIN * W_INTERVAL, AGAIN * (W_INTERVAL + W_TIMEOUT)))
say('COUNT MISMATCH_READINGS = %d good readings in a row (sealed B3)' % MISMATCH)
rows += [('AGAIN_EVERY', AGAIN), ('MISMATCH_READINGS', MISMATCH)]

say()
say('## sealed section C against the derivation (the derivation is kept)')
value = dict(rows)
for c, name, sealed in (('C1', 'D_SUMS', S_C1), ('C2', 'D_FREEZE', S_C2), ('C3', 'D_LAUNCH', S_C3), ('C4', 'D_FIRST_STEP', S_C4),
                        ('C5', 'D_STALL', S_C5), ('C6', 'D_STATE', S_C6)):
    if isinstance(sealed, tuple):
        verdict = 'inside the sealed range' if sealed[0] <= value[name] <= sealed[1] else 'DIFFERENT (outside the sealed range)'
        shown = '%d-%d' % sealed
    else:
        verdict = 'same' if sealed == value[name] else 'DIFFERENT'
        shown = '%d' % sealed
    say('SEALED %s %-12s sealed %-10s derived %-6d %s' % (c, name, shown, value[name], verdict))

say()
say('## constants (copied by checks/s18_make_watch_v5_3.py; compared again by the drill)')
for name, v in rows:
    say('CONST %s %d' % (name, v))
text = '\n'.join(OUT) + '\n'
with open(H / 'records/s18_deadlines_1.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(text, end='')
