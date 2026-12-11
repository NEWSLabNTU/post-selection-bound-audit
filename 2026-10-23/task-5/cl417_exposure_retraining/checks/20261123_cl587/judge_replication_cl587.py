"""CL587 section 3: judge the saved standard output of mx_replication_241.sh.  Written before the local test and before the send.

E1 seeded: seed and the three state digests equal.            E2 dataset_built manifest_sha256 and samples, shuffle_trace
E3 all K step rows equal.  E4 all K exposure rows equal.          numpy_state_before_build and calls equal.
E5 every compared checkpoint: 0 differences (registered deep_compare, VOLATILE_PATHS), as CL587 section 3 writes it.
Prints one SUMMARY line per item and pair (formats fixed here; the local cases compare them exactly), then RECORD lines.
Exit 0: every item of every compared pair holds; 10: an item does not hold or a pair was not compared; 40: the output is incomplete or
an X_ERROR line is present.

usage: python -I -B judge_replication_cl587.py STDOUT_FILE"""
import json, re, sys

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
with open(sys.argv[1], 'rb') as f:
    lines = f.read().decode('utf-8', 'replace').split('\n')
complete = any(ln.startswith('R_BEGIN ') for ln in lines) and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]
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
holds = True
WANT_FIELDS = {'E1': {('seeded', f) for f in ('seed', 'python_state_sha256', 'numpy_state_sha256', 'torch_state_sha256')},
               'E2': {('dataset_built', 'manifest_sha256'), ('dataset_built', 'samples'), ('shuffle_trace', 'numpy_state_before_build'),
                      ('shuffle_trace', 'calls')}}
for pair, compared in pairs:
    if not compared:
        holds = False
        continue
    for item in ('E1', 'E2'):
        rows = [F(ln) for ln in lines if ln.startswith('B_EVENT|%s|%s|' % (item, pair))]
        seen = {(r[3], r[4]): r[5] for r in rows if len(r) > 5 and r[5].startswith('observed=')}
        bad_count = [r for r in rows if len(r) > 4 and r[4].startswith('observed=count')]
        ok = not bad_count and set(seen) == WANT_FIELDS[item] and all(v == 'observed=equal' for v in seen.values())
        holds &= ok
        print('SUMMARY %s %s %s' % (pair, item, 'PASS' if ok else 'FAIL'))
        for r in rows:
            if not (len(r) > 5 and r[5] == 'observed=equal'):
                print('RECORD %s %s %s' % (pair, item, '|'.join(r[3:])[:600]))
    for item, fn in (('E3', 'step_log_rank0.jsonl'), ('E4', 'exposure_rank0.jsonl')):
        rows = [ln for ln in lines if ln.startswith('B_ROWS|%s|%s|%s|' % (item, pair, fn))]
        fd = [ln for ln in lines if ln.startswith('B_FIRST_DIFF|%s|%s|%s|' % (item, pair, fn))]
        m = re.search(r'\|K (\d+) .*\|observed=equal rows (\d+) of (\d+)\|', rows[0]) if len(rows) == 1 else None
        if not m or len(fd) != 1:
            holds = False
            print('SUMMARY %s %s FAIL K=? equal=? first_diff_row=?' % (pair, item))
            for ln in rows + fd:
                print('RECORD %s %s %s' % (pair, item, ln[:600]))
            continue
        k, eq = int(m.group(1)), int(m.group(2))
        r = re.search(r'\|row (\d+)', fd[0])
        first = r.group(1) if r else 'none'
        ok = eq == k and first == 'none'
        holds &= ok
        print('SUMMARY %s %s %s K=%d equal=%d first_diff_row=%s' % (pair, item, 'PASS' if ok else 'FAIL', k, eq, first))
        span = re.search(r'\|first compared row \(epoch, batch_idx\) (.*), last (.*)$', rows[0])
        print('RECORD %s %s span first=%s last=%s' % (pair, item, span.group(1) if span else '?', span.group(2) if span else '?'))
        if first != 'none':
            print('RECORD %s %s %s' % (pair, item, fd[0][:2000]))
    ep = [ln for ln in lines if ln.startswith('B_CK_EPOCHS|E5|%s|' % pair)]
    epochs = json.loads(F(ep[0])[3].replace('observed=', '')) if len(ep) == 1 else None
    diffs = {}
    for ln in lines:
        if ln.startswith('B_CK|E5|%s|' % pair):
            p = F(ln)
            diffs[p[3].replace('epoch ', '')] = int(p[4].replace('observed=differences ', ''))
    skipped = any(ln.startswith('B_CK_SKIP|E5|%s|' % pair) for ln in lines)
    if epochs is None:
        verdict = 'FAIL'
    elif not epochs:
        verdict = 'NONE'
    else:
        verdict = 'PASS' if not skipped and len(diffs) == len(epochs) and all(v == 0 for v in diffs.values()) else 'FAIL'
    holds &= verdict != 'FAIL'
    print('SUMMARY %s E5 %s epochs=%s differences=%s skipped=%s' % (pair, verdict, json.dumps(epochs), json.dumps(diffs, sort_keys=True),
                                                                   'yes' if skipped else 'no'))
    for ln in lines:
        if ln.startswith(('B_CK_DIFF_PATHS|E5|%s|' % pair, 'B_CK_SKIP|E5|%s|' % pair)):
            print('RECORD %s E5 %s' % (pair, ln[:3000]))
print('RECORD nvidia_smi_rc %s' % nv)
for ln in errors:
    print('RECORD error %s' % ln[:600])
state = 'INCOMPLETE' if not complete or errors else ('ALL_HOLD' if holds and pairs else 'NOT_ALL_HOLD')
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
