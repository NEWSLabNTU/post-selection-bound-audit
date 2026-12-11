"""r2 (supersedes judge_v3v2_cl612.py, which stays with its record cmp_local_01; review records/review_01, judges F1, F2, F9, F10,
F11).  Written before any run of it.  Same rules and states as r1 (its docstring follows), with these changes only:
  - A_CKPT rows count only under the side's own identity folder (v3: cl417-mx-s20261007-v3, v2: cl417-mx-s20261007-v2); rows of another
    identity folder are printed and ignored; an epoch with more than one row on a side is a difference (NOT_ALL_HOLD: registered once);
  - E3/E4 coverage comes from the recorded global_step of the last compared epoch's A_CKPT row (one step row per step), not a constant;
    the two sides' global_step for that epoch must agree;
  - E1/E2: a difference needs a field present on both sides and unequal; missing fields (nothing compared, or an X_ERROR) are INCOMPLETE;
  - E5: an epoch whose difference count exceeds the number of allowed paths is a difference even if its path list does not parse; a path
    list that does not parse is otherwise INCOMPLETE for that epoch; every compared epoch must have exactly two B_CK_SHA lines (else
    INCOMPLETE);
  - nothing in the output can make the judge stop without a JUDGE line: a parse error is INCOMPLETE.

CL612 section 3.4 (first two items), SUPPLEMENT_01 items 1 and 5: judge the saved output of cmp_v3v2_cl612_241.sh.  The parse follows the
CL587 judge r2 (e6e7ee0d...); the rules are CL612's:
  E1  seeded: seed and the three state digests equal.        E2  dataset_built manifest_sha256 and samples; shuffle_trace numpy state and calls.
  E3  step rows: all K rows equal, K > 0, and K covers every compared epoch.
  E4  exposure rows: the same.
  E5  every epoch that has a complete checkpoint on both sides (A_CKPT rows whose file exists) is compared: its two files hash to their
      lineage rows (B_CK_SHA match), it is loaded, and deep_compare (registered, VOLATILE_PATHS) finds no difference outside
      $.cl89_meta.binding_config_sha256 (RULING section 2; CL589's E5'; '$.cl89_meta.source_sha256' is not allowed).
States: ALL_HOLD (exit 0); NOT_ALL_HOLD (exit 10): a difference, a SHA mismatch, a duplicate lineage row, or E1-E4 failed: report at once
and do nothing else (SUPPLEMENT_01 item 1); INCOMPLETE (exit 40): no R_BEGIN/R_END, an X_ERROR, the pair not compared, or an epoch
skipped or not reached (time budget, memory rule, load failure), or a line that does not parse: run again later; nothing was found.
Every line it prints is observed beside expected.

usage: python -I -B judge_v3v2_cl612_r2.py STDOUT_FILE"""
import json, re, sys

ALLOWED = ('$.cl89_meta.binding_config_sha256',)
IDENT = {'v3': 'cl417-mx-s20261007-v3', 'v2': 'cl417-mx-s20261007-v2'}
PAIR = 'v3-v2'
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
lines = open(sys.argv[1], 'rb').read().decode('utf-8', 'replace').split('\n')
F = lambda ln: ln.split('|')
complete = any(ln.startswith('R_BEGIN ') for ln in lines) and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]
found, incomplete = [], []


def judge():
    pair = [F(ln) for ln in lines if ln.startswith('B_PAIR|%s|' % PAIR)]
    compared = len(pair) == 1 and pair[0][2] == 'observed=compared'
    print('CHECK pair | observed=%s | expected=observed=compared' % (pair[0][2] if pair else 'no B_PAIR line'))
    if not compared:
        incomplete.append('pair not compared')
    want = {'E1': {('seeded', f) for f in ('seed', 'python_state_sha256', 'numpy_state_sha256', 'torch_state_sha256')},
            'E2': {('dataset_built', 'manifest_sha256'), ('dataset_built', 'samples'), ('shuffle_trace', 'numpy_state_before_build'), ('shuffle_trace', 'calls')}}
    for item in ('E1', 'E2'):
        rows = [F(ln) for ln in lines if ln.startswith('B_EVENT|%s|%s|' % (item, PAIR))]
        seen = {(r[3], r[4]): r[5] for r in rows if len(r) > 5 and r[5].startswith('observed=')}
        unequal = sorted('%s.%s' % k for k, v in seen.items() if v != 'observed=equal')
        missing = sorted('%s.%s' % k for k in want[item] - set(seen))
        state = 'FAIL' if compared and unequal else ('PASS' if compared and not missing else 'INCOMPLETE')
        print('CHECK %s | observed=%s | expected=all equal' % (item, json.dumps(sorted('%s.%s=%s' % (k[0], k[1], v) for k, v in seen.items()))))
        print('SUMMARY %s %s' % (item, state))
        print('RECORD %s missing %s' % (item, missing))
        if state == 'FAIL':
            found.append('%s unequal %s' % (item, unequal))
        elif state == 'INCOMPLETE':
            incomplete.append('%s missing %s' % (item, missing))
    rows_ck = {'v3': {}, 'v2': {}}  # side -> epoch -> [(exists, global_step)]
    for ln in lines:
        if ln.startswith('A_CKPT|'):
            p = F(ln)
            m = re.match(r'^epoch (\d+)$', p[3]) if len(p) > 7 else None
            g = re.match(r'^global_step (\d+)$', p[4]) if len(p) > 7 else None
            if not (m and g and p[1] in IDENT):
                continue
            if p[2] != IDENT[p[1]]:
                print('RECORD A_CKPT of another identity folder, ignored: %s' % ln[:300])
                continue
            rows_ck[p[1]].setdefault(int(m.group(1)), []).append((p[7].startswith('observed=exists'), int(g.group(1))))
    dup = dict(('%s epoch %d' % (s, e), len(v)) for s in rows_ck for e, v in rows_ck[s].items() if len(v) != 1)
    print('CHECK lineage rows per epoch | observed=more than one %s | expected=exactly one per side and epoch' % json.dumps(dup))
    if dup:
        found.append('lineage rows registered more than once: %s' % sorted(dup))
    one = dict((s, dict((e, v[0]) for e, v in rows_ck[s].items() if len(v) == 1)) for s in rows_ck)
    expected_epochs = sorted(e for e in one['v3'] if one['v3'][e][0] and one['v2'].get(e, (False,))[0])
    last = max(expected_epochs) if expected_epochs else 0
    need = one['v3'][last][1] if last else 0
    if last and one['v2'][last][1] != need:
        found.append('global_step of epoch %d differs: v3 %d, v2 %d' % (last, need, one['v2'][last][1]))
    for item, fn in (('E3', 'step_log_rank0.jsonl'), ('E4', 'exposure_rank0.jsonl')):
        rows = [ln for ln in lines if ln.startswith('B_ROWS|%s|%s|%s|' % (item, PAIR, fn))]
        fd = [ln for ln in lines if ln.startswith('B_FIRST_DIFF|%s|%s|%s|' % (item, PAIR, fn))]
        m = re.search(r'\|K (\d+) .*\|observed=equal rows (\d+) of (\d+)\|', rows[0]) if len(rows) == 1 else None
        r = re.search(r'\|observed=row (\d+)\|', fd[0] + '|') if len(fd) == 1 else None
        k, eq = (int(m.group(1)), int(m.group(2))) if m else (None, None)
        first = r.group(1) if r else ('none' if len(fd) == 1 else '?')
        ok = m is not None and eq == k and first == 'none' and k > 0 and k >= need
        print('CHECK %s | observed=K %s equal %s first_diff_row %s | expected=K > 0, K >= %d (global_step recorded at the last compared epoch %d), '
              'all equal, no first difference' % (item, k, eq, first, need, last))
        print('SUMMARY %s %s' % (item, 'PASS' if ok else 'FAIL'))
        if m is not None and (eq != k or first != 'none'):
            found.append(item)
        elif not ok:
            incomplete.append('%s K %s below %d or unread' % (item, k, need))
        if first != 'none':
            for ln in fd:
                print('RECORD %s %s' % (item, ln[:2000]))
    shas = [F(ln) for ln in lines if ln.startswith('B_CK_SHA|E5|%s|' % PAIR)]
    bad_sha = [s for s in shas if s[-1] != 'match']
    per_epoch = {}
    for s in shas:
        per_epoch[s[3]] = per_epoch.get(s[3], 0) + 1
    print('CHECK E5 checkpoint SHA against lineage | observed=%d lines, %d mismatching, per epoch %s | expected=2 per compared epoch, all match' % (
        len(shas), len(bad_sha), json.dumps(per_epoch, sort_keys=True)))
    for s in bad_sha:
        print('RECORD E5 sha %s' % '|'.join(s)[:600])
    diffs, paths, unparsed = {}, {}, []
    for ln in lines:
        p = F(ln)
        if ln.startswith('B_CK|E5|%s|' % PAIR):
            m = re.match(r'^epoch (\d+)$', p[3])
            d = re.match(r'^observed=differences (\d+)$', p[4])
            if m and d:
                diffs[int(m.group(1))] = int(d.group(1))
            else:
                unparsed.append(ln[:200])
        elif ln.startswith('B_CK_DIFF_PATHS|E5|%s|' % PAIR):
            m = re.match(r'^epoch (\d+)$', p[3])
            try:
                paths[int(m.group(1))] = json.loads('|'.join(p[4:]).replace('observed=', '', 1).rsplit('|expected=', 1)[0])
            except Exception:
                unparsed.append(ln[:200])
    over = sorted(e for e, n in diffs.items() if n > len(ALLOWED))
    others = dict((e, [x for x in v if x not in ALLOWED]) for e, v in paths.items())
    skips = [ln for ln in lines if ln.startswith('B_CK_SKIP|E5|%s|' % PAIR)]
    not_compared = [e for e in expected_epochs if e not in diffs]
    two_sha = all(per_epoch.get('epoch %d' % e) == 2 for e in diffs)
    print('CHECK E5 epochs | observed=compared %s | expected=every epoch with a complete checkpoint on both sides %s' % (json.dumps(sorted(diffs)), json.dumps(expected_epochs)))
    print('CHECK E5 differences per epoch above %d | observed=%s | expected=none' % (len(ALLOWED), json.dumps(over)))
    print('CHECK E5 paths | observed=outside the allowed path %s | expected=none (allowed: %s)' % (json.dumps(dict((e, v) for e, v in others.items() if v)), ALLOWED[0]))
    print('RECORD E5 differences per epoch %s; allowed path present in %d of %d; unparsed lines %s' % (
        json.dumps(diffs, sort_keys=True), sum(1 for v in paths.values() if ALLOWED[0] in v), len(paths), unparsed[:5]))
    e5_found = bool(bad_sha) or bool(over) or any(others.values())
    e5_ok = (not e5_found and not skips and not not_compared and set(paths) == set(diffs) and bool(expected_epochs) and two_sha and not unparsed)
    print('SUMMARY E5 %s epochs=%s' % ('PASS' if e5_ok else ('FAIL' if e5_found else 'INCOMPLETE'), json.dumps(sorted(diffs))))
    if e5_found:
        found.append('E5')
    elif not e5_ok:
        incomplete.append('E5: skipped %d, not compared %s, expected epochs %d, two SHA lines each %s, unparsed %d' % (
            len(skips), not_compared[:10], len(expected_epochs), two_sha, len(unparsed)))
    for ln in skips:
        print('RECORD E5 skip %s' % ln[:600])


try:
    judge()
except Exception as exc:
    incomplete.append('the judge could not parse the output: %r' % (exc,))
print('RECORD nvidia_smi_rc %s' % [ln for ln in lines if ln.startswith('R_NVSMI_RC=')])
for ln in errors:
    print('RECORD error %s' % ln[:600])
if found:
    state = 'NOT_ALL_HOLD'
elif not complete or errors or incomplete:
    state = 'INCOMPLETE'
else:
    state = 'ALL_HOLD'
print('RECORD found %s incomplete %s' % (found, incomplete))
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
