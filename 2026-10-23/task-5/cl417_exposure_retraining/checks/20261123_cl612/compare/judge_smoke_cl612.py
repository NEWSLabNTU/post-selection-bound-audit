"""CL612 section 3.4 (fourth item), SUPPLEMENT_01 item 6: judge the saved output of cmp_smoke_cl612_241.sh (M_Y's start checks b2/b3,
unrevised entry, against M_Y's formal run, the revision).  Written before any run.  Rules:
  a start check is compared when it has one run folder with a step log; then E1 and E2 must hold (CL587 meaning), E3 (step rows) and E4
  (exposure rows) must have every compared row equal with K >= 64 (the start check runs at least 64 steps; the formal run's first 64 rows
  are the comparison of SUPPLEMENT_01 item 6), and E5 must be NONE (a start check publishes no checkpoint) or, if one exists, differ only
  at $.cl89_meta.binding_config_sha256;
  a start check that is not compared is acceptable only when it never ran (no identity folder) or stopped on the card with no step log
  (the b2 -> b3 retry); at least one start check must be compared.
States: ALL_HOLD 0; NOT_ALL_HOLD 10 (a difference, or K below 64); INCOMPLETE 40 (no R_BEGIN/R_END, an X_ERROR, nothing compared).

usage: python -I -B judge_smoke_cl612.py STDOUT_FILE"""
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
found, compared_any, bad_absence = [], False, []
for pair in PAIRS:
    pl = [F(ln) for ln in lines if ln.startswith('B_PAIR|%s|' % pair)]
    status = pl[0][2] if pl else 'no B_PAIR line'
    print('CHECK %s pair | observed=%s | expected=compared, or not run / stopped on the card with no step log' % (pair, status))
    if status != 'observed=compared':
        ok_absent = 'no identity folder' in status or 'run folders with a step log: 0' in status
        print('SUMMARY %s NOT_COMPARED %s' % (pair, 'ACCEPTED' if ok_absent else 'NOT_ACCEPTED'))
        if not ok_absent:
            bad_absence.append(pair)
        continue
    compared_any = True
    for item in ('E1', 'E2'):
        rows = [F(ln) for ln in lines if ln.startswith('B_EVENT|%s|%s|' % (item, pair))]
        seen = {(r[3], r[4]): r[5] for r in rows if len(r) > 5 and r[5].startswith('observed=')}
        ok = set(seen) == WANT[item] and all(v == 'observed=equal' for v in seen.values())
        print('CHECK %s %s | observed=%s | expected=all equal' % (pair, item, json.dumps(sorted('%s.%s=%s' % (k[0], k[1], v) for k, v in seen.items()))))
        print('SUMMARY %s %s %s' % (pair, item, 'PASS' if ok else 'FAIL'))
        found += [] if ok else ['%s %s' % (pair, item)]
    for item, fn in (('E3', 'step_log_rank0.jsonl'), ('E4', 'exposure_rank0.jsonl')):
        rows = [ln for ln in lines if ln.startswith('B_ROWS|%s|%s|%s|' % (item, pair, fn))]
        fd = [ln for ln in lines if ln.startswith('B_FIRST_DIFF|%s|%s|%s|' % (item, pair, fn))]
        m = re.search(r'\|K (\d+) .*\|observed=equal rows (\d+) of (\d+)\|', rows[0]) if len(rows) == 1 else None
        r = re.search(r'\|observed=row (\d+)\|', fd[0] + '|') if len(fd) == 1 else None
        k, eq = (int(m.group(1)), int(m.group(2))) if m else (None, None)
        first = r.group(1) if r else ('none' if len(fd) == 1 else '?')
        ok = m is not None and eq == k and first == 'none' and k >= MIN_K
        print('CHECK %s %s | observed=K %s equal %s first_diff_row %s | expected=K >= %d, all equal' % (pair, item, k, eq, first, MIN_K))
        print('SUMMARY %s %s %s' % (pair, item, 'PASS' if ok else 'FAIL'))
        found += [] if ok else ['%s %s' % (pair, item)]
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
    found += [] if ok else ['%s E5' % pair]
print('RECORD nvidia_smi_rc %s' % [ln for ln in lines if ln.startswith('R_NVSMI_RC=')])
for ln in errors:
    print('RECORD error %s' % ln[:600])
found += ['%s not compared without an accepted reason' % p for p in bad_absence]
if found:
    state = 'NOT_ALL_HOLD'
elif not complete or errors or not compared_any:
    state = 'INCOMPLETE'
else:
    state = 'ALL_HOLD'
print('RECORD found %s' % found)
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
