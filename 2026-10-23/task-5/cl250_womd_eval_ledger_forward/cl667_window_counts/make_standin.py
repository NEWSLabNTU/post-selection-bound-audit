"""CL667 tool rehearsal only: a synthetic output in the s01 format (fake rows, no server data) to run the checks before the
one read on 241. The INPUT_SUMMARY sha256 in the stand-in is set to the bound value so that U1 can pass on the stand-in.
usage: python -I -B make_standin.py <new output file>
"""
import hashlib
import json
import pathlib
import re
import sys

CL250 = pathlib.Path(r'D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward')
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
bound = re.search(r"'INPUT_SUMMARY\.json': '([0-9a-f]{64})'",
                  (CL250/'deploy_phase_b_s3_241.sh').read_text(encoding='utf-8').splitlines()[13]).group(1)
ns = [0, 3, 13, 14, 15, 20, 31, 32, 40, 63, 64, 65, 80, 100, 150, 7, 14, 29, 70, 90]
excluded_rows = {2, 11}
keys = sorted(['L', 'N', 'context', 'context_occupancy', 'outside', 'scenario_id', 'sdc_id', 'superset_index'])
lines = ['FAKE NVIDIA-SMI', '+---+']
W, X = [], []
for i, n in enumerate(ns):
    h = hashlib.sha256(('standin-%d' % i).encode()).hexdigest()
    W.append(dict(row=i, keys=keys, superset_index=i, scenario_sha256=h, N=n, L=max(n - 14, 0), context_occupancy=min(n, 14),
                  len_context=min(n, 14), len_outside=max(n - 14, 0)))
    if i in excluded_rows:
        X.append(dict(row=len(X), keys=sorted(['exception_type', 'file', 'function', 'line', 'message', 'scenario_id', 'superset_index']),
                      superset_index=i, scenario_sha256=h, exception_type='IndexError', message='stand-in', file='x.py', line=1,
                      function='find_true_segments'))
kept = [w for w in W if w['row'] not in excluded_rows]
summary = dict(windows_before=len(W), windows_after=len(kept), actions=dict(native=len(kept),
               deletion=sum(w['context_occupancy'] for w in kept), order=sum(w['context_occupancy'] for w in kept),
               replacement=14 * sum(w['L'] for w in kept)))


def emit(tag, item):
    lines.append(tag + ' ' + json.dumps(item, sort_keys=True, ensure_ascii=True))


emit('CL667_FILE', dict(file='stage0/windows.jsonl', newline_count=len(W), ends_with_newline=True, sha256='0' * 64, bytes=1))
for w in W:
    emit('CL667_W', w)
emit('CL667_FILE', dict(file='EXCLUDED_INPUT_WINDOWS.jsonl', newline_count=len(X), ends_with_newline=True, sha256='1' * 64, bytes=1))
for x in X:
    emit('CL667_X', x)
emit('CL667_FILE', dict(file='INPUT_SUMMARY.json', newline_count=1, ends_with_newline=True, sha256=bound, bytes=1))
emit('CL667_SUMMARY', summary)
emit('CL667_END', dict(time='standin'))
lines += ['=== end', '', '[ssh_log] #0 host=standin rc=0']
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('stand-in written: %d windows, %d exclusions' % (len(W), len(X)))
