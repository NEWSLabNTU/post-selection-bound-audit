"""CL555 / CL528 R2 prerequisites: citation check of records/s18_prereqs_draft.md.  Written before it is run; run once.

Scope (rule 13): opens only the files of NAMED (the dispatch's list), each by its explicit path, plus the draft.  No listing, no search.
Judged:
  1. CITE: every backticked `path:line` or `path:a-b` anywhere in the draft names a file of NAMED (a file outside it is a difference
     and is not opened), the file decodes as UTF-8, and 1 <= a <= b <= its number of lines;
  2. FRAG: every «fragment» stands in a table row (a line starting with '|') that carries at least one good citation, and occurs as
     written on one of that row's cited lines or ranges (a range = lines a..b joined by '\n').  A fragment outside a table row, an empty
     fragment, or a table row with a citation but no fragment is a difference;
  3. EXPECT: fixed expectations written here before the run (counts and line lists, see EXPECT below; the two patterns are copied from
     checks/s15_prereq1_v1.py:23 and :103);
  4. PIN: the SHA-256 that remote/start_v3_2_r3.sh pins for four entry files (code_pins) and for the daemon and make_config (new_pins),
     read from that file by this script, equal the SHA-256 of the local copies cited in the draft;
  5. SEALED: records/s18_own_judgment_prereqs.md has the SHA-256 the dispatch gives.
Printed, not judged: the SHA-256 of the draft and of every file opened (SOURCE_SHA).
Lines: the bytes are split on '\n'; a trailing '\r' per line and a leading BOM are dropped; the empty piece after a final '\n' is not a line.
Last line: PREREQS citations=N fragments=M differences=K, where K counts every failed CITE, FRAG, ROW, EXPECT, PIN and SEALED item.
usage: python checks/s18_verify_prereqs_v1.py > records/s18_verify_prereqs_1.txt"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
H = pathlib.Path(__file__).resolve().parent.parent
DRAFT = 'records\\s18_prereqs_draft.md'
SEALED = ('records\\s18_own_judgment_prereqs.md', 'a8b7eea731e6cb76da60a51c4526e2c48cdf23d8d8b03465d4e000582f11ef97')
NAMED = [
    'records\\s18_own_judgment_prereqs.md', 'records\\s15_prereq1.txt', 'records\\s17_prereq1_plan.txt', 'records\\s11_fetch_142_1.txt',
    'records\\s13_import_writes_142_1.txt', 'records\\s15_import_writes_142_2.txt', 'records\\s15_import_writes_v1_v2.diff',
    'records\\s17_worker_tmp_142_1.txt', 'records\\s17_tmp_full_local_1.txt', 'records\\s18_measure_142_1.txt',
    'records\\s18_hold_look_142_1.txt', 'checks\\s15_prereq1_v1.py', 'checks\\s17_prereq1_plan_v1.py', 'checks\\s15_import_writes_142_v2.sh',
    'checks\\s17_worker_tmp_142_v1.sh', 'checks\\s17_tmp_full_local_v1.py', 'checks\\s18_package_r3.reason.txt', 'remote\\start_v3_2_r3.sh',
    'remote\\formal_daemon_v3_2.py', 'remote\\make_config_v2.py', 'entry\\train_entry.py', 'entry\\entry_config.py',
    'entry\\entry_determinism.py', 'entry\\entry_launcher.py', 'records\\s11_fixtures\\home\\thsxw\\wf_train\\configs\\gate2b_s1_pin.json',
    'REPORT_CL471_HOLD_AND_MOVE_STOP_20261122.md', 'REPORT_CL471_REHEARSAL_STOP_20261123.md',
    'REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md', '..\\cl528_cl471_hold_and_move\\RULING_CL471_HOLD_AND_MOVE.md']
CITE = re.compile(r'`([^`\s:]+):(\d+)(?:-(\d+))?`')
FRAG = re.compile(r'«([^»]*)»')
OLD = re.compile(r'/home/thsxw/wf_train/(frozen|configs|control|logs|daemon_state)|wf_train/(frozen|configs|control)\b')
DIGEST = re.compile(r'binding_config_sha256\W{1,12}([0-9a-f]{64})')

cache = {}
bad = []


def load(rel):
    """(sha256, lines) of a file of NAMED or of the draft; raises on anything else."""
    if rel not in NAMED and rel != DRAFT:
        raise PermissionError('outside the named files: %s' % rel)
    if rel not in cache:
        data = H.joinpath(*rel.split('\\')).read_bytes()
        text = data.decode('utf-8')
        if text.startswith('﻿'):
            text = text[1:]
        lines = text.split('\n')
        if text.endswith('\n'):
            lines.pop()
        cache[rel] = (hashlib.sha256(data).hexdigest(), [l[:-1] if l.endswith('\r') else l for l in lines])
    return cache[rel]


def mark(ok, kind, text):
    print('%s %s %s' % (kind, 'OK  ' if ok else 'DIFF', text))
    if not ok:
        bad.append('%s %s' % (kind, text))


def short(s, n=90):
    return s if len(s) <= n else s[:n] + '...'


draft_sha, draft = load(DRAFT)
print('DRAFT_SHA %s %s lines=%d' % (draft_sha, DRAFT, len(draft)))
n_cite = n_frag = 0
for ln, line in enumerate(draft, 1):
    row = line.lstrip().startswith('|')
    spans = []
    for m in CITE.finditer(line):
        n_cite += 1
        rel, a = m.group(1).replace('/', '\\'), int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        where = 'draft:%d %s:%s' % (ln, rel, a if a == b else '%d-%d' % (a, b))
        if rel not in NAMED:
            mark(False, 'CITE', '%s not a named file, not opened' % where)
            continue
        try:
            lines = load(rel)[1]
        except Exception as exc:
            mark(False, 'CITE', '%s cannot be read: %r' % (where, exc))
            continue
        ok = 1 <= a <= b <= len(lines)
        mark(ok, 'CITE', '%s (file has %d lines)' % (where, len(lines)))
        if ok:
            spans.append((rel, a, b, '\n'.join(lines[a - 1:b])))
    frags = FRAG.findall(line)
    for f in frags:
        n_frag += 1
        if not row:
            mark(False, 'FRAG', 'draft:%d «%s» outside a table row' % (ln, short(f)))
        elif not f:
            mark(False, 'FRAG', 'draft:%d empty fragment' % ln)
        elif not spans:
            mark(False, 'FRAG', 'draft:%d «%s» no good citation in its row' % (ln, short(f)))
        else:
            hit = [s for s in spans if f in s[3]]
            if hit:
                mark(True, 'FRAG', 'draft:%d «%s» on %s:%s' % (ln, short(f), hit[0][0], hit[0][1] if hit[0][1] == hit[0][2] else '%d-%d' % hit[0][1:3]))
            else:
                mark(False, 'FRAG', 'draft:%d «%s» not on %s' % (ln, short(f), ', '.join('%s:%d-%d' % s[:3] for s in spans)))
    if row and spans and not frags:
        mark(False, 'ROW', 'draft:%d a table row with a citation and no fragment' % ln)


def count(rel, s):
    return sum(l.count(s) for l in load(rel)[1])


def lines_matching(rel, rx):
    return [n for n, l in enumerate(load(rel)[1], 1) if rx.search(l)]


S15 = 'records\\s15_prereq1.txt'
PD = 'REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md'
DET = 'entry\\entry_determinism.py'
EXPECT = [
    ('s15 file list does not contain the package-defects report', lambda: count(S15, 'PACKAGE_DEFECTS'), 0),
    ('s15 file list does not contain start r3', lambda: count(S15, 'start_v3_2_r3'), 0),
    ('no NAMES_OLD_PATH line of s15 names GATES_PASSED', lambda: sum(1 for l in load(S15)[1] if l.startswith('NAMES_OLD_PATH') and 'GATES_PASSED' in l), 0),
    ('package-defects report: lines with a binding digest', lambda: lines_matching(PD, DIGEST), []),
    ('package-defects report: lines naming an old write location', lambda: lines_matching(PD, OLD), []),
    ('start r3: lines with a binding digest', lambda: lines_matching('remote\\start_v3_2_r3.sh', DIGEST), []),
    ('r3 reason: lines with a binding digest', lambda: lines_matching('checks\\s18_package_r3.reason.txt', DIGEST), []),
    ('s17 worker tmp record: lines with a binding digest', lambda: lines_matching('records\\s17_worker_tmp_142_1.txt', DIGEST), []),
    ('s17 tmp full local record: lines with a binding digest', lambda: lines_matching('records\\s17_tmp_full_local_1.txt', DIGEST), []),
    ('s18 hold look record: lines with a binding digest', lambda: lines_matching('records\\s18_hold_look_142_1.txt', DIGEST), []),
    ('s18 measure record: lines with a binding digest (the DDP test follower)', lambda: lines_matching('records\\s18_measure_142_1.txt', DIGEST), [279]),
    ('train_entry.py: occurrences of "timeout"', lambda: count('entry\\train_entry.py', 'timeout'), 0),
    ('entry_determinism.py: occurrences of "XDG"', lambda: count(DET, 'XDG'), 0),
    ('entry_determinism.py: occurrences of "MPLCONFIGDIR"', lambda: count(DET, 'MPLCONFIGDIR'), 0),
    ('entry_determinism.py: occurrences of "CUDA_CACHE"', lambda: count(DET, 'CUDA_CACHE'), 0),
    ('entry_determinism.py: occurrences of "HOME"', lambda: count(DET, 'HOME'), 0),
]
for name, fn, want in EXPECT:
    try:
        got = fn()
    except Exception as exc:
        got = 'error %r' % exc
    mark(got == want, 'EXPECT', '%s: observed %s, expected %s' % (name, got, want))

start = load('remote\\start_v3_2_r3.sh')[1]
pins = {}
for l in start:
    m = re.match(r'^([0-9a-f]{64})  /home/thsxw/wf_train/entry/(train_entry\.py|entry_launcher\.py|entry_config\.py|entry_determinism\.py)$', l)
    if m:
        pins['entry\\' + m.group(2)] = pins.get('entry\\' + m.group(2), []) + [m.group(1)]
    m = re.match(r'^([0-9a-f]{64})  tools/(formal_daemon_v3_2\.py|make_config_v2\.py)$', l)
    if m:
        pins['remote\\' + m.group(2)] = pins.get('remote\\' + m.group(2), []) + [m.group(1)]
for rel in ('entry\\train_entry.py', 'entry\\entry_launcher.py', 'entry\\entry_config.py', 'entry\\entry_determinism.py',
            'remote\\formal_daemon_v3_2.py', 'remote\\make_config_v2.py'):
    have = load(rel)[0]
    got = pins.get(rel, [])
    mark(len(got) == 1 and got[0] == have, 'PIN', '%s local=%s pinned_in_start_r3=%s' % (rel, have, got))

have = load(SEALED[0])[0]
mark(have == SEALED[1], 'SEALED', '%s observed %s expected %s' % (SEALED[0], have, SEALED[1]))

for rel in sorted(cache):
    print('SOURCE_SHA %s %s lines=%d' % (cache[rel][0], rel, len(cache[rel][1])))
print('PREREQS citations=%d fragments=%d differences=%d' % (n_cite, n_frag, len(bad)))
sys.exit(1 if bad else 0)
