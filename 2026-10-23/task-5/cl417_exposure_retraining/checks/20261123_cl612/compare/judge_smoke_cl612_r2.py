"""r2 (supersedes judge_smoke_cl612.py, which stays with its record cmp_local_01; review records/review_01, judges F2, F3, F4).  Written
before any run of it.  Same rules and states as r1 (its docstring follows), with these changes only:
  - E1/E2: a difference needs a field present on both sides and unequal; missing fields are INCOMPLETE;
  - E3/E4: K below 64 is a difference only when the start check itself has fewer than 64 complete rows ('static side' in the B_ROWS
    line); when the start check has 64 or more and M_Y's formal run has not yet written as many, it is INCOMPLETE (run again later);
  - a start check counts as 'never ran' only when its runtime has no identity folder at all (A_IDENTITY_DIRS|bN observed=[] or its
    runtime absent); 'no identity folder' with another folder present is NOT accepted; 'run folders with a step log: 0' stays accepted
    (the watcher goes on to b3 only after b2 ended stopped_card or never_started with no row, and holds otherwise);
  - a missing B_PAIR line, or a line that does not parse, is INCOMPLETE.

CL612 section 3.4 (fourth item), SUPPLEMENT_01 item 6: judge the saved output of cmp_smoke_cl612_241.sh (M_Y's start checks b2/b3,
unrevised entry, against M_Y's formal run, the revision).  Rules:
  a start check is compared when it has one run folder with a step log; then E1 and E2 must hold (CL587 meaning), E3 (step rows) and E4
  (exposure rows) must have every compared row equal with K >= 64, and E5 must be NONE (a start check publishes no checkpoint) or, if one
  exists, differ only at $.cl89_meta.binding_config_sha256;
  a start check that is not compared is acceptable only when it never ran or stopped on the card with no step log (the b2 -> b3 retry);
  at least one start check must be compared.
States: ALL_HOLD 0; NOT_ALL_HOLD 10 (a difference, or the start check has fewer than 64 rows); INCOMPLETE 40.

usage: python -I -B judge_smoke_cl612_r2.py STDOUT_FILE"""
import json, re, sys

ALLOWED = ('$.cl89_meta.binding_config_sha256',)
MIN_K = 64
PAIRS = ('b2-my', 'b3-my')
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
lines = open(sys.argv[1], 'rb').read().decode('utf-8', 'replace').split('\n')
F = lambda ln: ln.split('|')
complete = any(ln.startswith('R_BEGIN ') for ln in lines) and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]
WANT = {'E1': {('seeded', f) for f in ('seed', 'python_state_sha256', 'numpy_state_sha256', 'torch_state_sha256')},
        'E2': {('dataset_built', 'manifest_sha256'), ('dataset_built', 'samples'), ('shuffle_trace', 'numpy_state_before_build'), ('shuffle_trace', 'calls')}}
found, incomplete, compared_any = [], [], [False]


def judge():
    for pair in PAIRS:
        tag = pair.split('-')[0]
        pl = [F(ln) for ln in lines if ln.startswith('B_PAIR|%s|' % pair)]
        status = pl[0][2] if pl else 'no B_PAIR line'
        print('CHECK %s pair | observed=%s | expected=compared, or never ran / stopped on the card with no step log' % (pair, status))
        if not pl:
            incomplete.append('%s: no B_PAIR line' % pair)
            continue
        if status != 'observed=compared':
            ids = [F(ln) for ln in lines if ln.startswith('A_IDENTITY_DIRS|%s|' % tag)]
            wd = [F(ln) for ln in lines if ln.startswith('A_WD|%s|' % tag)]
            no_folder = (len(ids) == 1 and ids[0][2] == 'observed=[]') or (len(wd) == 1 and wd[0][3] != 'observed=exists')
            ok_absent = ('no identity folder' in status and no_folder) or 'run folders with a step log: 0' in status
            print('SUMMARY %s NOT_COMPARED %s' % (pair, 'ACCEPTED' if ok_absent else 'NOT_ACCEPTED'))
            print('RECORD %s identity folders %s, runtime %s' % (pair, ids[0][2] if ids else 'no line', wd[0][3] if wd else 'no line'))
            if not ok_absent:
                found.append('%s not compared without an accepted reason' % pair)
            continue
        compared_any[0] = True
        for item in ('E1', 'E2'):
            rows = [F(ln) for ln in lines if ln.startswith('B_EVENT|%s|%s|' % (item, pair))]
            seen = {(r[3], r[4]): r[5] for r in rows if len(r) > 5 and r[5].startswith('observed=')}
            unequal = sorted('%s.%s' % k for k, v in seen.items() if v != 'observed=equal')
            missing = sorted('%s.%s' % k for k in WANT[item] - set(seen))
            state = 'FAIL' if unequal else ('PASS' if not missing else 'INCOMPLETE')
            print('CHECK %s %s | observed=%s | expected=all equal' % (pair, item, json.dumps(sorted('%s.%s=%s' % (k[0], k[1], v) for k, v in seen.items()))))
            print('SUMMARY %s %s %s' % (pair, item, state))
            print('RECORD %s %s missing %s' % (pair, item, missing))
            if state == 'FAIL':
                found.append('%s %s unequal %s' % (pair, item, unequal))
            elif state == 'INCOMPLETE':
                incomplete.append('%s %s missing %s' % (pair, item, missing))
        for item, fn in (('E3', 'step_log_rank0.jsonl'), ('E4', 'exposure_rank0.jsonl')):
            rows = [ln for ln in lines if ln.startswith('B_ROWS|%s|%s|%s|' % (item, pair, fn))]
            fd = [ln for ln in lines if ln.startswith('B_FIRST_DIFF|%s|%s|%s|' % (item, pair, fn))]
            m = re.search(r'\|K (\d+) .*\|observed=equal rows (\d+) of (\d+)\|', rows[0]) if len(rows) == 1 else None
            s = re.search(r'static side (\d+)', rows[0]) if len(rows) == 1 else None
            r = re.search(r'\|observed=row (\d+)\|', fd[0] + '|') if len(fd) == 1 else None
            k, eq = (int(m.group(1)), int(m.group(2))) if m else (None, None)
            static = int(s.group(1)) if s else None
            first = r.group(1) if r else ('none' if len(fd) == 1 else '?')
            unequal = m is not None and (eq != k or first != 'none')
            ok = m is not None and not unequal and k >= MIN_K
            short_check = static is not None and static < MIN_K
            print('CHECK %s %s | observed=K %s equal %s first_diff_row %s start-check rows %s | expected=K >= %d, all equal' % (
                pair, item, k, eq, first, static, MIN_K))
            print('SUMMARY %s %s %s' % (pair, item, 'PASS' if ok else ('FAIL' if unequal or short_check else 'INCOMPLETE')))
            if unequal or (not ok and short_check):
                found.append('%s %s' % (pair, item))
            elif not ok:
                incomplete.append('%s %s K %s below %d while the start check has %s rows, or unread' % (pair, item, k, MIN_K, static))
            for ln in fd if first != 'none' else []:
                print('RECORD %s %s %s' % (pair, item, ln[:2000]))
        ep = [F(ln) for ln in lines if ln.startswith('B_CK_EPOCHS|E5|%s|' % pair)]
        epochs = json.loads(ep[0][3].replace('observed=', '')) if len(ep) == 1 else None
        paths = [json.loads(F(ln)[4].replace('observed=', '', 1)) for ln in lines if ln.startswith('B_CK_DIFF_PATHS|E5|%s|' % pair)]
        others = [x for v in paths for x in v if x not in ALLOWED]
        ok = epochs == [] or (epochs is not None and not others and len(paths) == len(epochs))
        print('CHECK %s E5 | observed=epochs %s, paths outside the allowed one %s | expected=no epoch (a start check publishes none), or only %s' % (
            pair, json.dumps(epochs), json.dumps(others), ALLOWED[0]))
        print('SUMMARY %s E5 %s' % (pair, 'NONE' if epochs == [] else ('PASS' if ok else 'FAIL')))
        if others:
            found.append('%s E5' % pair)
        elif not ok:
            incomplete.append('%s E5 epochs %s, paths %d' % (pair, epochs, len(paths)))


try:
    judge()
except Exception as exc:
    incomplete.append('the judge could not parse the output: %r' % (exc,))
print('RECORD nvidia_smi_rc %s' % [ln for ln in lines if ln.startswith('R_NVSMI_RC=')])
for ln in errors:
    print('RECORD error %s' % ln[:600])
if found:
    state = 'NOT_ALL_HOLD'
elif not complete or errors or incomplete or not compared_any[0]:
    state = 'INCOMPLETE'
else:
    state = 'ALL_HOLD'
print('RECORD found %s incomplete %s' % (found, incomplete))
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
