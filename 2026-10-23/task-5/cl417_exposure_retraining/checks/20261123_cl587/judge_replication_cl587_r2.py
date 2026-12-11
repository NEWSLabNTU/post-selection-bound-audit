"""CL587 section 3: judge the saved standard output of mx_replication_241.sh (r2).  Written before the local test r2 and before the send.
r2 (review wf_2a0e7686-824, S2/S5/S6/S8; supersedes judge_replication_cl587.py, which stays): a checkpoint part that was skipped (load
failure, quarter-of-memory rule, time budget) or that raised is SKIPPED, not FAIL, unless a compared epoch already shows a difference;
an X_ERROR in a pair's B5 part makes only that E5 SKIPPED; the parse follows the script r2 labels (observed=, expected=).
It also prints E5_PRIME, the reading proposed to the reviewer before the send (QUESTION_CL417_CL587_E5.md section 0): no difference other
than $.cl89_meta.binding_config_sha256.  Which of E5 and E5_PRIME governs is the reviewer's ruling, made before the send.

E1 seeded: seed and the three state digests equal.            E2 dataset_built manifest_sha256 and samples, shuffle_trace
E3 all K step rows equal.  E4 all K exposure rows equal.          numpy_state_before_build and calls equal.
E5 every compared checkpoint: 0 differences (registered deep_compare, VOLATILE_PATHS), as CL587 section 3 writes it.
Exit 0: every item of every compared pair holds under E5 as written; 10: not; 40: incomplete or an X_ERROR outside a B5 part.

usage: python -I -B judge_replication_cl587_r2.py STDOUT_FILE"""
import json, re, sys

ALLOWED_E5_PRIME = ('$.cl89_meta.binding_config_sha256',)
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
with open(sys.argv[1], 'rb') as f:
    lines = f.read().decode('utf-8', 'replace').split('\n')
complete = any(ln.startswith('R_BEGIN ') for ln in lines) and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]
b5_errors = {}
other_errors = []
for ln in errors:
    name = ln.split('|')[1]
    if name.startswith('B5 '):
        b5_errors.setdefault(name[3:], []).append(ln)
    else:
        other_errors.append(ln)
nv = [ln for ln in lines if ln.startswith('R_NVSMI_RC=')]
F = lambda ln: ln.split('|')
for ln in lines:
    if ln.startswith('A_WD|'):
        p = F(ln)
        print('SUMMARY WD %s %s' % (p[1], p[3].replace('observed=', '')))
pairs = []
for ln in lines:
    if ln.startswith('B_PAIR|'):
        p = F(ln)
        if p[2].startswith('observed=not compared'):
            print('SUMMARY %s NOT_COMPARED' % p[1])
            print('RECORD %s %s' % (p[1], p[2]))
            pairs.append((p[1], False))
        else:
            print('SUMMARY %s COMPARED' % p[1])
            pairs.append((p[1], True))
holds = holds_prime = True
WANT_FIELDS = {'E1': {('seeded', f) for f in ('seed', 'python_state_sha256', 'numpy_state_sha256', 'torch_state_sha256')},
               'E2': {('dataset_built', 'manifest_sha256'), ('dataset_built', 'samples'), ('shuffle_trace', 'numpy_state_before_build'),
                      ('shuffle_trace', 'calls')}}
for pair, compared in pairs:
    if not compared:
        holds = holds_prime = False
        continue
    for item in ('E1', 'E2'):
        rows = [F(ln) for ln in lines if ln.startswith('B_EVENT|%s|%s|' % (item, pair))]
        seen = {(r[3], r[4]): r[5] for r in rows if len(r) > 5 and r[5].startswith('observed=')}
        bad_count = [r for r in rows if len(r) > 4 and r[4].startswith('observed=count')]
        ok = not bad_count and set(seen) == WANT_FIELDS[item] and all(v == 'observed=equal' for v in seen.values())
        holds &= ok
        holds_prime &= ok
        print('SUMMARY %s %s %s' % (pair, item, 'PASS' if ok else 'FAIL'))
        for r in rows:
            if not (len(r) > 5 and r[5] == 'observed=equal'):
                print('RECORD %s %s %s' % (pair, item, '|'.join(r[3:])[:600]))
    for item, fn in (('E3', 'step_log_rank0.jsonl'), ('E4', 'exposure_rank0.jsonl')):
        rows = [ln for ln in lines if ln.startswith('B_ROWS|%s|%s|%s|' % (item, pair, fn))]
        fd = [ln for ln in lines if ln.startswith('B_FIRST_DIFF|%s|%s|%s|' % (item, pair, fn))]
        m = re.search(r'\|K (\d+) .*\|observed=equal rows (\d+) of (\d+)\|', rows[0]) if len(rows) == 1 else None
        if not m or len(fd) != 1:
            holds = holds_prime = False
            print('SUMMARY %s %s FAIL K=? equal=? first_diff_row=?' % (pair, item))
            for ln in rows + fd:
                print('RECORD %s %s %s' % (pair, item, ln[:600]))
            continue
        k, eq = int(m.group(1)), int(m.group(2))
        r = re.search(r'\|observed=row (\d+)\|', fd[0] + '|')
        first = r.group(1) if r else 'none'
        ok = eq == k and first == 'none'
        holds &= ok
        holds_prime &= ok
        print('SUMMARY %s %s %s K=%d equal=%d first_diff_row=%s' % (pair, item, 'PASS' if ok else 'FAIL', k, eq, first))
        span = re.search(r'\|first compared row \(epoch, batch_idx\) (.*), last (.*)$', rows[0])
        print('RECORD %s %s span first=%s last=%s' % (pair, item, span.group(1) if span else '?', span.group(2) if span else '?'))
        if first != 'none':
            print('RECORD %s %s %s' % (pair, item, fd[0][:2000]))
    ep = [ln for ln in lines if ln.startswith('B_CK_EPOCHS|E5|%s|' % pair)]
    epochs = json.loads(F(ep[0])[3].replace('observed=', '')) if len(ep) == 1 else None
    diffs, paths = {}, {}
    for ln in lines:
        if ln.startswith('B_CK|E5|%s|' % pair):
            p = F(ln)
            diffs[p[3].replace('epoch ', '')] = int(p[4].replace('observed=differences ', ''))
        elif ln.startswith('B_CK_DIFF_PATHS|E5|%s|' % pair):
            p = F(ln)
            paths[p[3].replace('epoch ', '')] = json.loads(p[4].replace('observed=', '', 1))
    skipped = any(ln.startswith('B_CK_SKIP|E5|%s|' % pair) for ln in lines) or pair in b5_errors
    others = {e: [x for x in v if x not in ALLOWED_E5_PRIME] for e, v in paths.items()}
    if epochs is None and pair not in b5_errors:
        verdict = verdict_prime = 'FAIL'
    elif epochs is None or (not epochs and pair in b5_errors):
        verdict = verdict_prime = 'SKIPPED'
    elif not epochs:
        verdict = verdict_prime = 'NONE'
    else:
        incomplete = skipped or len(diffs) < len(epochs) or set(paths) != set(diffs)
        verdict = 'FAIL' if any(v > 0 for v in diffs.values()) else ('SKIPPED' if incomplete else 'PASS')
        verdict_prime = 'FAIL' if any(others.values()) else ('SKIPPED' if incomplete else 'PASS')
    holds &= verdict in ('PASS', 'NONE')
    holds_prime &= verdict_prime in ('PASS', 'NONE')
    print('SUMMARY %s E5 %s epochs=%s differences=%s skipped=%s' % (pair, verdict, json.dumps(epochs), json.dumps(diffs, sort_keys=True),
                                                                   'yes' if skipped else 'no'))
    print('SUMMARY %s E5_PRIME %s epochs=%s other_paths=%s' % (pair, verdict_prime, json.dumps(epochs), json.dumps(others, sort_keys=True)))
    for ln in lines:
        if ln.startswith(('B_CK_DIFF_PATHS|E5|%s|' % pair, 'B_CK_SKIP|E5|%s|' % pair)):
            print('RECORD %s E5 %s' % (pair, ln[:3000]))
    for ln in b5_errors.get(pair, []):
        print('RECORD %s E5 %s' % (pair, ln[:600]))
print('RECORD nvidia_smi_rc %s' % nv)
for ln in other_errors:
    print('RECORD error %s' % ln[:600])
bad = not complete or other_errors
state = 'INCOMPLETE' if bad else ('ALL_HOLD' if holds and pairs else 'NOT_ALL_HOLD')
state_prime = 'INCOMPLETE' if bad else ('ALL_HOLD' if holds_prime and pairs else 'NOT_ALL_HOLD')
print('JUDGE %s' % state)
print('JUDGE_E5_PRIME %s' % state_prime)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
