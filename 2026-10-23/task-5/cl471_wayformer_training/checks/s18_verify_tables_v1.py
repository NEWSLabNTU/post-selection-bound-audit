"""CL471 s18: check the citations of records/s18_count_table_draft.md and records/s18_step_table_draft.md.  Read-only; writes nothing.

A citation is a backticked `path:line` or `path:a-b`: a path relative to the task directory H (backslashes or slashes; ../ for the
rulings under the task root) that ends in a file extension.  Each citation must name a file on the explicit list ALLOWED below (rule 13:
no other file is opened), the file must exist, and the line or range must lie within it (1 <= a <= b <= number of lines).
A fragment is text in guillemets.  It belongs to the nearest citation to its left in the same table cell (a line that is not a table row
is one cell) and must occur, exactly as written, within one line of that citation's line or range.  In table rows an escaped pipe
(backslash, pipe) stands for a pipe.  A fragment with no citation to its left in its cell is a difference; so is every fragment of a
citation that is itself a difference.
Output: one line per citation (plus one line per failing fragment and per orphan fragment), then
TABLES citations=N fragments=M differences=K
usage: python -B -I checks/s18_verify_tables_v1.py   (H is the parent of this script's directory)
"""
import os
import posixpath
import re
import sys

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFTS = ('records/s18_count_table_draft.md', 'records/s18_step_table_draft.md')
ALLOWED = frozenset((
    'remote/release_hold_r3.sh', 'remote/start_v3_2_r3.sh', 'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh',
    'remote/switch_check_v3_2_r2.sh', 'remote/stop_pilot2_monitor_v2.sh', 'remote/formal_daemon_v3_2.py', 'remote/make_config_v2.py',
    'remote/make_frozen.py', 'remote/launch_preconditions_v1.py', 'remote/repack_daemon.sh', 'remote/watch_probe_v5_1.py',
    'checks/s11_hold_look_142_v1.sh', 'entry/entry_launcher.py', 'entry/train_entry.py', 'entry/entry_samples.py',
    'records/s13_census_142_1.txt', 'records/s13_census_142_2.txt', 'records/s11_pgrep_diag_1.txt', 'records/s12_hold_look.txt',
    'records/s16_counts_2.txt', 'records/s15_chain_launch_1.txt', 'records/s15_chain_checker_refuses_1.txt',
    'records/s15_chain_freeze_fails_1.txt', 'records/s18_measure_142_1.txt', 'records/s18_measure_hash_142_2.txt',
    'records/s18_condition_intervals_1.txt', 'checks/s18_package_r3.reason.txt', 'records/s18_r2_r3_start_v3_2_r3.sh.diff',
    'records/s18_r2_r3_release_hold_r3.sh.diff', 'REPORT_CL471_COUNTS_STOP_20261123.md', 'REPORT_CL471_SUPPLEMENT_06.md',
    'REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md', 'ref241/configs/formal-s20261007-v1.json',
    'records/s11_fixtures/home/thsxw/wf_train/configs/gate2b_s1_pin.json', 'records/s18_own_judgment_before_agents.md',
    '../cl543_cl471_counts_watcher/RULING_CL471_COUNTS_AND_WATCHER.md',
    '../cl548_cl471_r5_withdrawn/RULING_CL471_R5_WITHDRAWN_AND_ROUND_AGE_ALARM.md',
    '../cl555_cl471_package_defects/RULING_CL471_PACKAGE_DEFECTS_THREE_RULINGS.md',
))
CITATION = re.compile(r'`([^`\s]+\.[A-Za-z0-9_]+):(\d+)(?:-(\d+))?`')
FRAGMENT = re.compile('«([^«»]*)»')
CELL_SPLIT = re.compile(r'(?<!\\)\|')
CACHE = {}


def lines_of(rel):
    """rel uses '/'; lines split on LF with one trailing CR removed, as the Read tool numbers them."""
    if rel not in CACHE:
        with open(os.path.join(H, *rel.split('/')), 'rb') as f:
            text = f.read().decode('utf-8')
        parts = text.split('\n')
        if parts and parts[-1] == '':
            parts.pop()
        CACHE[rel] = [p[:-1] if p.endswith('\r') else p for p in parts]
    return CACHE[rel]


def cells(line):
    if line.lstrip().startswith('|'):
        return [c.replace('\\|', '|') for c in CELL_SPLIT.split(line)]
    return [line]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    n_cit = n_frag = n_diff = 0
    for draft in DRAFTS:
        short = posixpath.basename(draft)
        for no, line in enumerate(lines_of(draft), 1):
            for cell in cells(line):
                frags = [(m.start(), m.end(), m.group(1)) for m in FRAGMENT.finditer(cell)]
                cits = [m for m in CITATION.finditer(cell) if not any(a <= m.start() < b for a, b, _ in frags)]
                events = sorted([(m.start(), 0, m) for m in cits] + [(a, 1, t) for a, _, t in frags], key=lambda e: e[0])
                groups, current = [], None
                for _, kind, obj in events:
                    if kind == 0:
                        current = [obj, []]
                        groups.append(current)
                    elif current is None:
                        n_frag += 1
                        n_diff += 1
                        print('DIFF %s:%d fragment with no citation to its left in its cell: «%s»' % (short, no, obj))
                    else:
                        current[1].append(obj)
                for m, fl in groups:
                    n_cit += 1
                    n_frag += len(fl)
                    written = m.group(0).strip('`')
                    rel = posixpath.normpath(m.group(1).replace('\\', '/'))
                    a = int(m.group(2))
                    b = int(m.group(3)) if m.group(3) else a
                    problem = None
                    if rel not in ALLOWED:
                        problem = 'not on the explicit file list (not opened)'
                    elif not os.path.isfile(os.path.join(H, *rel.split('/'))):
                        problem = 'file does not exist'
                    else:
                        try:
                            lines = lines_of(rel)
                        except (OSError, UnicodeDecodeError) as exc:
                            problem = 'cannot read: %r' % (exc,)
                        else:
                            if not (1 <= a <= b <= len(lines)):
                                problem = 'outside the file (%d lines)' % len(lines)
                    if problem:
                        n_diff += 1 + len(fl)
                        print('DIFF %s:%d %s %s; %d fragment(s) unchecked' % (short, no, written, problem, len(fl)))
                        continue
                    missing = [f for f in fl if not any(f in lines[i] for i in range(a - 1, b))]
                    n_diff += len(missing)
                    print('%s %s:%d %s lines=%d fragments=%d/%d' % ('DIFF' if missing else 'OK  ', short, no, written, len(lines),
                                                                   len(fl) - len(missing), len(fl)))
                    for f in missing:
                        print('  DIFF fragment not on the cited line(s): «%s»' % f)
    print('TABLES citations=%d fragments=%d differences=%d' % (n_cit, n_frag, n_diff))
    return 0


if __name__ == '__main__':
    sys.exit(main())
