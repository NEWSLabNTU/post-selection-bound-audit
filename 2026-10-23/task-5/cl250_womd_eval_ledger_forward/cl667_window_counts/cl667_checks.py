"""CL667 checks on a saved output of s01_read_three_files_241.sh (DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2, section 3).

  W1  row counts of the window index and the exclusion list against windows_before / difference / windows_after of the server
      INPUT_SUMMARY.json; every exclusion found in the index by (superset_index, sha256(scenario_id)).
  W2  per row: L == max(N-14, 0), context_occupancy == min(N, 14), len(context) == context_occupancy, len(outside) == L.
  W3  kept windows and all windows, separately: for K in 14, 31, 63 the counts N>K, N==K, N<K, share N>K, sum of max(N-K, 0),
      linear-interpolation quantiles 25/50/75/90 and max of max(N-K, 0) over windows where it is > 0; check: K=14 N>K count
      == stored L>0 count (each group), and the three counts add up to the group size.
  U1  server INPUT_SUMMARY.json sha256 == the value bound in deploy_phase_b_s3_241.sh line 14 (the file the ledgers read).
  U2  every index row has exactly the field names listed in REPORT_CL250.md line 45; superset_index == row number; no
      duplicate keys; projection complete (rows == newline count, no unparsable row, no missing file).
  U3  kept windows: count == actions.native, sum context_occupancy == actions.deletion == actions.order.
  Comparison (not acceptance): 14 * sum(L over kept windows) vs actions.replacement.
Expected values are read by this script from files, never typed in. usage:
  python -I -B cl667_checks.py --input <saved s01 output> --out <new result file>
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

import numpy as np

CL250 = pathlib.Path(r'D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward')
KS = (14, 31, 63)
QS = (25, 50, 75, 90)

ap = argparse.ArgumentParser()
ap.add_argument('--input', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()
out = pathlib.Path(a.out)
if out.exists():
    print('STOP: output exists; choose a new file name')
    sys.exit(2)
lines, result = [], {'input': a.input, 'input_sha256': hashlib.sha256(pathlib.Path(a.input).read_bytes()).hexdigest()}


def emit(text):
    lines.append(text)
    print(text)


def check(prop, name, observed, expected, ok):
    result.setdefault('checks', []).append(dict(property=prop, name=name, observed=observed, expected=expected, ok=bool(ok)))
    emit('%s | %s | observed %s | expected %s | %s' % (prop, name, observed, expected, 'PASS' if ok else 'FAIL'))
    return ok


# ---------------------------------------------------------------- parse the saved server output
files, summary, W, X, bad, missing = {}, None, [], [], [], []
for raw in pathlib.Path(a.input).read_text(encoding='utf-8').replace('\r', '').splitlines():
    tag, _, body = raw.partition(' ')
    if tag == 'CL667_FILE':
        item = json.loads(body)
        files[item['file']] = item
    elif tag == 'CL667_SUMMARY':
        summary = json.loads(body)
    elif tag == 'CL667_W':
        W.append(json.loads(body))
    elif tag == 'CL667_X':
        X.append(json.loads(body))
    elif tag == 'CL667_BAD':
        bad.append(json.loads(body))
    elif tag == 'CL667_MISSING':
        missing.append(json.loads(body))
emit('parsed: files %d, window rows %d, exclusion rows %d, bad %d, missing %d, summary %s'
     % (len(files), len(W), len(X), len(bad), len(missing), summary is not None))
before, after = summary['windows_before'], summary['windows_after']
actions = summary['actions']

# ---------------------------------------------------------------- W1
ok1 = []
ok1.append(check('W1', 'index rows == windows_before', len(W), before, len(W) == before))
ok1.append(check('W1', 'exclusion rows == windows_before - windows_after', len(X), before - after, len(X) == before - after))
ok1.append(check('W1', 'index rows - exclusion rows == windows_after', len(W) - len(X), after, len(W) - len(X) == after))
wkeys = [(r['superset_index'], r['scenario_sha256']) for r in W]
xkeys = [(r['superset_index'], r['scenario_sha256']) for r in X]
index_set = set(wkeys)
unmatched = [k for k in xkeys if k not in index_set]
ok1.append(check('W1', 'exclusions found in index by (superset_index, sha256(scenario_id))', len(xkeys) - len(unmatched),
                 len(xkeys), not unmatched))
ok1.append(check('W1', 'distinct exclusion keys', len(set(xkeys)), len(xkeys), len(set(xkeys)) == len(xkeys)))
result['W1'] = all(ok1)

# ---------------------------------------------------------------- W2
mismatch = []
for r in W:
    n = r['N']
    want = dict(L=max(n - 14, 0), context_occupancy=min(n, 14))
    want.update(len_context=want['context_occupancy'], len_outside=want['L'])
    for field, value in want.items():
        if r[field] != value:
            mismatch.append(dict(row=r['row'], field=field, observed=r[field], expected=value, N=n))
ok2 = check('W2', 'rows with L/context_occupancy/len(context)/len(outside) inconsistent with N (4 fields x %d rows)' % len(W),
            len({m['row'] for m in mismatch}), 0, not mismatch)
for m in mismatch[:10]:
    emit('W2 mismatch: %s' % json.dumps(m))
result['W2'] = ok2
result['W2_mismatch_rows'] = sorted({m['row'] for m in mismatch})


# ---------------------------------------------------------------- W3
def quantile(sorted_values, q):
    """Linear interpolation between closest ranks (position q/100 * (m-1))."""
    m = len(sorted_values)
    pos = q / 100 * (m - 1)
    lo = int(np.floor(pos))
    hi = min(lo + 1, m - 1)
    return sorted_values[lo] + (sorted_values[hi] - sorted_values[lo]) * (pos - lo)


excluded = set(xkeys)
groups = {'kept': [r for r in W if (r['superset_index'], r['scenario_sha256']) not in excluded], 'all': list(W)}
ok3, table = [], {}
for gname, rows in groups.items():
    ns = np.array([r['N'] for r in rows], dtype=np.int64)
    stored_l_pos = int(sum(1 for r in rows if r['L'] > 0))
    table[gname] = dict(windows=len(rows), stored_L_gt0=stored_l_pos, N_min=int(ns.min()), N_max=int(ns.max()), K={})
    for k in KS:
        lk = np.maximum(ns - k, 0)
        pos = np.sort(lk[lk > 0]).astype(np.float64)
        row = dict(N_gt_K=int((ns > k).sum()), N_eq_K=int((ns == k).sum()), N_lt_K=int((ns < k).sum()),
                   share_N_gt_K=float((ns > k).sum() / len(ns)), sum_L=int(lk.sum()), windows_L_gt0=int(len(pos)))
        if len(pos):
            row['L_quantiles_linear'] = {str(q): float(quantile(pos, q)) for q in QS}
            row['L_quantiles_numpy'] = {str(q): float(np.percentile(pos, q, method='linear')) for q in QS}
            row['L_max'] = int(pos.max())
            ok3.append(check('W3', '%s K=%d quantiles: own linear == numpy linear' % (gname, k), row['L_quantiles_linear'],
                             row['L_quantiles_numpy'],
                             all(abs(row['L_quantiles_linear'][q] - row['L_quantiles_numpy'][q]) < 1e-9 for q in row['L_quantiles_linear'])))
        ok3.append(check('W3', '%s K=%d N>K + N==K + N<K == windows' % (gname, k), row['N_gt_K'] + row['N_eq_K'] + row['N_lt_K'],
                         len(rows), row['N_gt_K'] + row['N_eq_K'] + row['N_lt_K'] == len(rows)))
        table[gname]['K'][str(k)] = row
    ok3.append(check('W3', '%s K=14 N>K == stored L>0 rows' % gname, table[gname]['K']['14']['N_gt_K'], stored_l_pos,
                     table[gname]['K']['14']['N_gt_K'] == stored_l_pos))
result['W3'] = all(ok3)
result['W3_table'] = table
for gname in groups:
    for k in KS:
        emit('W3 table | %s | K=%d | %s' % (gname, k, json.dumps(table[gname]['K'][str(k)], sort_keys=True)))

# ---------------------------------------------------------------- U1
bound = re.search(r"'INPUT_SUMMARY\.json': '([0-9a-f]{64})'",
                  (CL250/'deploy_phase_b_s3_241.sh').read_text(encoding='utf-8').splitlines()[13]).group(1)
summary_file = files.get('INPUT_SUMMARY.json', {})
result['U1'] = check('U1', 'server INPUT_SUMMARY.json sha256 == deploy_phase_b_s3_241.sh line 14 binding',
                     summary_file.get('sha256'), bound, summary_file.get('sha256') == bound)

# ---------------------------------------------------------------- U2
line45 = (CL250/'REPORT_CL250.md').read_text(encoding='utf-8').splitlines()[44]
names = re.findall(r'`([^`]+)`', line45.split('最終欄位為', 1)[1].split('。', 1)[0])
ok_u2 = []
wrong_keys = [r['row'] for r in W if r['keys'] != sorted(names)]
ok_u2.append(check('U2', 'index rows whose field names != REPORT_CL250.md line 45 %s' % sorted(names), len(wrong_keys), 0, not wrong_keys))
off = [r['row'] for r in W if r['superset_index'] != r['row']]
ok_u2.append(check('U2', 'rows with superset_index != row number', len(off), 0, not off))
ok_u2.append(check('U2', 'distinct (superset_index, scenario hash) in index', len(index_set), len(W), len(index_set) == len(W)))
for name, rows in (('stage0/windows.jsonl', W), ('EXCLUDED_INPUT_WINDOWS.jsonl', X)):
    info = files.get(name, {})
    ok_u2.append(check('U2', '%s projected rows == newline count (file ends with newline: %s)' % (name, info.get('ends_with_newline')),
                       len(rows), info.get('newline_count'), info.get('ends_with_newline') and len(rows) == info.get('newline_count')))
ok_u2.append(check('U2', 'unparsable rows + missing files', len(bad) + len(missing), 0, not bad and not missing))
result['U2'] = all(ok_u2)

# ---------------------------------------------------------------- U3
kept = groups['kept']
ok_u3 = [check('U3', 'kept windows == actions.native', len(kept), actions['native'], len(kept) == actions['native'])]
occ = sum(r['context_occupancy'] for r in kept)
ok_u3.append(check('U3', 'kept sum(context_occupancy) == actions.deletion', occ, actions['deletion'], occ == actions['deletion']))
ok_u3.append(check('U3', 'kept sum(context_occupancy) == actions.order', occ, actions['order'], occ == actions['order']))
result['U3'] = all(ok_u3)

# ---------------------------------------------------------------- comparison (not acceptance)
rep = 14 * sum(r['L'] for r in kept)
result['comparison'] = dict(fourteen_times_sum_L_kept=rep, actions_replacement=actions['replacement'], equal=rep == actions['replacement'])
emit('COMPARISON (not acceptance) | 14 * sum(L over kept) %d | actions.replacement %d | equal %s' % (rep, actions['replacement'], rep == actions['replacement']))
result['exclusion_fields'] = sorted({json.dumps({k: v for k, v in r.items() if k in ('exception_type', 'message', 'file', 'line', 'function')}, sort_keys=True) for r in X})
result['files'] = files
result['summary'] = summary
for prop in ('W1', 'W2', 'W3', 'U1', 'U2', 'U3'):
    emit('RESULT %s %s' % (prop, 'PASS' if result[prop] else 'FAIL'))
out.write_text(json.dumps(result, sort_keys=True, indent=1, ensure_ascii=False) + '\n' + '\n'.join(lines) + '\n', encoding='utf-8')
