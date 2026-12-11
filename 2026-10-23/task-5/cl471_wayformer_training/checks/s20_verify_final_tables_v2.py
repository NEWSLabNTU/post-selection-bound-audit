"""CL580 section 3: citation check of the three final tables s20.  Read-only; writes nothing (the caller redirects stdout).
usage: python -B checks/s20_verify_final_tables_v1.py

Reads records/s20_count_table_final.md, records/s20_step_table_final.md, records/s20_prereqs_final.md, the files they cite (only if
the file is one the CL580 table dispatch names) and checks/s19_watch_alarm_v3_1.py, nothing else.  Modelled on
checks/s19_verify_final_tables_v1.py.  A citation is a backticked span path:N or path:A-B, the path relative to
cl471_wayformer_training (..\\ is the task root).  Checks, line by line (a table row or a bullet is one line):
  1. the cited file is one of the dispatch's named files (REPORT_CL471_SUPPLEMENT_06.md: lines 151-177 only), exists under the task
     root, and the line or range lies within it (1 <= A <= B <= number of lines); a file outside the named list is not opened;
  2. every guillemet-quoted fragment occurs on the line or range of the citation that comes last before it on the same line;
  3. a fragment with no citation before it on its line, or a line whose opening and closing guillemets do not pair, is a difference;
  4. every other backticked span that is a bare lower-case name ([a-z][a-z0-9_]*) is an alarm event name and must be one that
     checks/s19_watch_alarm_v3_1.py emits (out/cond/events/now.add('name') or an "EVENT seq=%d name" print);
  5. no line carries the marks of an unchecked item (the two Chinese marks for "to be checked").
Backtick spans that are neither are ignored.  A fragment inside guillemets is consumed whole, so backticks inside it do not pair with
others.  Prints one CITE line per citation, one EVT line per event name, a DIFF line per difference, and last:
FINAL_TABLES citations=N fragments=M events=E differences=K
Exit 0 when K is 0, else 1."""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
H = pathlib.Path(__file__).resolve().parent.parent
ROOT = H.parent
FILES = ['records/s20_count_table_final.md', 'records/s20_step_table_final.md', 'records/s20_prereqs_final.md']
ALARM = 'checks/s19_watch_alarm_v3_1.py'
NAMED = {
    'records/s19_count_table_final.md', 'records/s19_step_table_final.md', 'records/s19_prereqs_final.md',
    'records/s19_review_1/result.json', 'records/s20_own_judgment_before_agents.md',
    '../cl580_cl471_release_r5/RULING_CL471_RELEASE_R5.md',
    '../cl570_cl471_full_read_addendum/NOTE_CL471_FULL_READ_ADDENDUM_TO_CL565.md',
    '../cl565_cl471_r4_and_next_watch/RULING_CL471_R4_AND_NEXT_WATCH.md',
    'remote/release_hold_r5.sh', 'checks/s20_package_r5.reason.txt', 'records/s20_r4_r5_release_hold_r5.sh.diff',
    'remote/start_v3_2_r4.sh', 'remote/watch_probe_v5_3.py', 'remote/watch_v5_4.py', 'checks/s19_watch_alarm_v3_1.py',
    'checks/s18_local_processes_v3.py', 'records/s19_deadlines_2.txt', 'checks/s20_preswitch_judge_v2.py',
    'checks/s19_preswitch_look_142_v1.sh', 'records/s20_test_preswitch_judge_v2_1.txt', 'records/s20_preswitch_look_142_1.txt',
    'records/s20_exit_wake_notification.txt', 'records/s19_gpu_owner_142_2.txt',
    'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/switch_check_v3_2_r2.sh', 'remote/formal_daemon_v3_2.py',
    'remote/make_config_v2.py', 'remote/make_frozen.py', 'remote/launch_preconditions_v1.py', 'remote/repack_daemon.sh',
    'checks/s11_hold_look_142_v1.sh', 'checks/s18_env_tmpdir_142_v1.sh', 'checks/s13_prefreeze_142_v1.sh',
    'checks/s17_uncertain_142_v1.sh', 'checks/s18_prerelease_judge_v1.py',
    'entry/entry_launcher.py', 'entry/train_entry.py', 'entry/entry_samples.py', 'entry/entry_config.py',
    'entry/entry_determinism.py', 'entry/entry_budget.py',
    'records/s18_measure_142_1.txt', 'records/s18_measure_hash_142_2.txt', 'records/s18_condition_intervals_1.txt',
    'records/s19_release_cycle_1.txt', 'records/s19_release_race_demo_1.txt', 'records/s13_census_142_1.txt',
    'records/s13_census_142_2.txt', 'records/s19_counts_4.txt', 'records/s11_fetch_142_1.txt',
    'records/s13_import_writes_142_1.txt', 'records/s15_import_writes_142_2.txt', 'records/s17_worker_tmp_142_1.txt',
    'records/s17_tmp_full_local_1.txt', 'records/s15_prereq1.txt', 'records/s17_prereq1_plan.txt',
    'records/s17_package_facts_142_1.txt', 'records/s18_env_size_142_1.txt', 'records/s19_ecc_query_142_2.txt',
    'REPORT_CL471_SUPPLEMENT_06.md',
    'records/s20_count_table_final.md', 'records/s20_step_table_final.md', 'records/s20_prereqs_final.md',
}
LINES_ONLY = {'REPORT_CL471_SUPPLEMENT_06.md': (151, 177)}  # section 7 only
OPEN, CLOSE = '«', '»'
UNCHECKED = ('待核', '待与')
TOKEN = re.compile(OPEN + '([^' + OPEN + CLOSE + ']*)' + CLOSE + '|`([^`]*)`')
CITE = re.compile(r'^(\S+?):(\d+)(?:-(\d+))?$')
EVENT = re.compile(r'^[a-z][a-z0-9_]*$')
cache = {}
cited_files = {}
n_cite, n_frag, n_evt, diffs = 0, 0, 0, []


def norm(rel):
    return rel.replace('\\', '/')


def load(rel):
    """rel -> (status, lines); status OK, NOT_NAMED (not opened), OUTSIDE (not under the task root, not opened) or NOFILE."""
    key = norm(rel)
    if key in cache:
        return cache[key]
    if key not in NAMED:
        cache[key] = ('NOT_NAMED', None)
        return cache[key]
    p = (H / key).resolve()
    try:
        p.relative_to(ROOT)
    except ValueError:
        cache[key] = ('OUTSIDE', None)
        return cache[key]
    if not p.is_file():
        cache[key] = ('NOFILE', None)
        return cache[key]
    data = p.read_bytes()
    cited_files[str(p)] = hashlib.sha256(data).hexdigest()
    rows = data.decode('utf-8', errors='replace').split('\n')
    if rows and rows[-1] == '':
        rows.pop()
    cache[key] = ('OK', [r.rstrip('\r') for r in rows])
    return cache[key]


def diff(where, what):
    diffs.append('%s %s' % (where, what))
    print('DIFF %s %s' % (where, what))


status, alarm_rows = load(ALARM)
if status != 'OK':
    diff(ALARM, 'alarm source: %s' % status)
    alarm_rows = []
alarm_text = '\n'.join(alarm_rows)
EMITTED = set(re.findall(r"\b(?:out|cond|events|now)\.add\('([a-z0-9_]+)'\)", alarm_text))
EMITTED |= set(re.findall(r'EVENT seq=%[ds] ([a-z_]+)', alarm_text))
print('ALARM_EVENTS n=%d %s' % (len(EMITTED), ' '.join(sorted(EMITTED))))

for name in FILES:
    path = H / name
    data = path.read_bytes()
    print('TABLE %s sha256=%s' % (name, hashlib.sha256(data).hexdigest()))
    for no, line in enumerate(data.decode('utf-8').split('\n'), 1):
        line = line.rstrip('\r')
        where = '%s:%d' % (name, no)
        tokens = list(TOKEN.finditer(line))
        n_open = sum(1 for m in tokens if m.group(0).startswith(OPEN))
        if not (line.count(OPEN) == line.count(CLOSE) == n_open):
            diff(where, 'guillemets do not pair: %d opening, %d closing, %d fragments' % (line.count(OPEN), line.count(CLOSE), n_open))
        for mark in UNCHECKED:
            if re.search('(?<!等)' + mark, line):  # v2: 等待核对 / 等待与 are ordinary words, not the mark
                diff(where, 'mark of an unchecked item: %s' % mark)
        current = None  # [label, status, text, results]

        def close(cur):
            global n_cite
            if cur is None:
                return
            n_cite += 1
            print('CITE %s %s %s fragments=%d ok=%d' % (where, cur[0], cur[1], len(cur[3]), sum(1 for r in cur[3] if r)))

        for m in tokens:
            frag, span = m.group(1), m.group(2)
            if m.group(0).startswith(OPEN):
                n_frag += 1
                if current is None:
                    diff(where, 'fragment with no citation before it: %s%s%s' % (OPEN, frag, CLOSE))
                    continue
                hit = current[1] == 'OK' and frag in current[2]
                current[3].append(hit)
                if not hit:
                    diff(where, 'fragment not on %s (%s): %s%s%s' % (current[0], current[1], OPEN, frag, CLOSE))
                continue
            c = CITE.match(span)
            if c:
                close(current)
                rel, a = c.group(1), int(c.group(2))
                b = int(c.group(3)) if c.group(3) else a
                label = '%s:%d' % (rel, a) if a == b else '%s:%d-%d' % (rel, a, b)
                st, rows = load(rel)
                text = ''
                if st == 'OK':
                    if not (1 <= a <= b <= len(rows)):
                        st = 'RANGE(n=%d)' % len(rows)
                    elif norm(rel) in LINES_ONLY and not (LINES_ONLY[norm(rel)][0] <= a <= b <= LINES_ONLY[norm(rel)][1]):
                        st = 'OUTSIDE_NAMED_LINES(%d-%d)' % LINES_ONLY[norm(rel)]
                    else:
                        text = '\n'.join(rows[a - 1:b])
                if st != 'OK':
                    diff(where, 'citation %s: %s' % (label, st))
                current = [label, st, text, []]
                continue
            if EVENT.match(span):
                n_evt += 1
                ok = span in EMITTED
                print('EVT %s %s %s' % (where, span, 'OK' if ok else 'UNKNOWN'))
                if not ok:
                    diff(where, 'not an event of %s: %s' % (ALARM, span))
        close(current)

for p, h in sorted(cited_files.items()):
    print('SOURCE %s sha256=%s' % (p, h))
print('FINAL_TABLES citations=%d fragments=%d events=%d differences=%d' % (n_cite, n_frag, n_evt, len(diffs)))
sys.exit(1 if diffs else 0)
