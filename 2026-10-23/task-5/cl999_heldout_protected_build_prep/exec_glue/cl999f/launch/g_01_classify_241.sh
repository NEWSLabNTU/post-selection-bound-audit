set -u
umask 077
# CL999F supplement 01: classify trace hits of label/scenario (read only; nothing written on 241)
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
echo "tool classify_hits_01.py sha256 bdde9f373af94da80b09580dc2df631b6922a208fa96edf5cbe5c7e55841a389"
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - /home/thsxw/cl999_ho7b_decision/private_ho7b_a1/read.trace /home/thsxw/cl999_glue_rehearsal/r2/private/read.trace <<'PYTOOL'
"""CL999F supplement 01: classify successful opens whose path text contains 'label' or 'scenario'. Counts only.

Built by make_classify_01.py. Prints counts, digests, byte counts and PASS/MISMATCH; never a path.
  hits     trace_tokens_01.py rule (ff8d9459): a line is an open call when CALL matches; it succeeded when the return
           value is >= 0; it hits a fragment when the lower-cased call text contains it.  Only successful calls count.
  path     the first quoted argument of the call text (PATH below; acceptance_checks_02.py CALL pattern, with digits
           allowed in the directory-descriptor name).  A hit whose path cannot be extracted is counted as outside.
  classes  in order, the first that matches: A code root (path equals ROOT/<name>, 35 bound names), B the two
           scenarionet files of the supplement 01 record, C interpreter environment (prefix ENV), else outside.
           For outside hits, also counts how many fall in A after os.path.normpath.
  a1       trace digest must equal A1_SHA, else MISMATCH and stop; fragment totals must equal 3 and 2, else printed
           and not classified.  Three planted lines are each added in memory and the class that gains one is shown.
  r2       if the rehearsal trace exists: digest, bytes, parse_trace event count (must be 99832), same counts with
           A = r2/code/<name>.  If absent: 'not present'.
usage: python -I -B - A1_TRACE R2_TRACE  (script text on stdin)
"""
import hashlib
import os
import re
import sys

A1_SHA = '294503ae8af95df8b0b885f4b1e38e3dd6c3a7ed16466f58d8db9db9caf9cee8'
A1_TOTALS = {'label': 3, 'scenario': 2}
A1_ROOT = '/home/thsxw/cl999_ho7b_decision/code_r3'
R2_ROOT = '/home/thsxw/cl999_glue_rehearsal/r2/code'
R2_EVENTS = 99832
ENV = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/'
FRAGMENTS = ('label', 'scenario')
CLASSES = ('A_code_root', 'B_scenarionet', 'C_environment', 'outside')
A1_NAMES = (
    'actions.py',
    'anchor_keys_v1.py',
    'apply_heldout_r3.py',
    'cl131/__init__.py',
    'cl131/cache_build.py',
    'cl131/common.py',
    'cl131/invariants.py',
    'cl131/ledger.py',
    'cl131/lw_report.py',
    'cl131/model_adapter.py',
    'cl131/native_rows.py',
    'cl131/predictor_quality.py',
    'cl131/scoring.py',
    'cl131/semantics.py',
    'cl131/speed.py',
    'cl162/__init__.py',
    'cl162/core.py',
    'cl162/features_v1.py',
    'cl240_core.py',
    'cl243_core.py',
    'cl244_core.py',
    'cl247_core.py',
    'cl248_core.py',
    'cl253_core.py',
    'cl259_core.py',
    'cl449/__init__.py',
    'cl449/inputs.py',
    'coverage_v1.py',
    'displacement.py',
    'first_round_refs.py',
    'handoff.py',
    'load_heldout.py',
    'prejoin.py',
    'prelabel.py',
    'read_isolation_retry.py',
)
R2_NAMES = (
    'actions.py',
    'anchor_keys_v1.py',
    'apply_heldout_r2.py',
    'cl131/__init__.py',
    'cl131/cache_build.py',
    'cl131/common.py',
    'cl131/invariants.py',
    'cl131/ledger.py',
    'cl131/lw_report.py',
    'cl131/model_adapter.py',
    'cl131/native_rows.py',
    'cl131/predictor_quality.py',
    'cl131/scoring.py',
    'cl131/semantics.py',
    'cl131/speed.py',
    'cl162/__init__.py',
    'cl162/core.py',
    'cl162/features_v1.py',
    'cl240_core.py',
    'cl243_core.py',
    'cl244_core.py',
    'cl247_core.py',
    'cl248_core.py',
    'cl253_core.py',
    'cl259_core.py',
    'cl449/__init__.py',
    'cl449/inputs.py',
    'coverage_v1.py',
    'displacement.py',
    'first_round_refs.py',
    'handoff.py',
    'load_heldout.py',
    'prejoin.py',
    'prelabel.py',
    'read_isolation_retry.py',
)
SCENARIONET = (
    '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.scenarionet-0.0.1.pth',
    '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__pycache__/__editable___scenarionet_0_0_1_finder.cpython-310.pyc',
)
CALL_TT = re.compile(r'\b(open|openat|openat2)\((.*)\)\s*=\s*(-?\d+)')
PATH = re.compile(r'^(?:[A-Z_0-9]+(?:<[^>]*>)?, )?"((?:[^"\\]|\\.)*)"')

# ---- acceptance_checks_02.py lines 83-110, verbatim ----
OPEN = re.compile(r'^(\d+)\s+(openat2?|open)\((.*)$')
RESUMED = re.compile(r'^(\d+)\s+<\.\.\. (openat2?|open) resumed>(.*)$')
CALL = re.compile(r'^(?:[A-Z_]+(?:<[^>]*>)?, )?"((?:[^"\\]|\\.)*)", ([A-Z_|0-9x]+)')
RESULT = re.compile(r'\)\s+=\s+(-?\d+)(?:<[^>]*>)?(?:\s+([A-Z]+))?')


def parse_trace(lines):
    pending, events = {}, []
    for line in lines:
        m = OPEN.match(line)
        if m:
            pid, _, rest = m.groups()
            call = CALL.match(rest)
            if not call:
                continue
            if '<unfinished ...>' in rest:
                pending[pid] = call.groups()
                continue
            result = RESULT.search(rest)
            if result:
                events.append((*call.groups(), int(result.group(1)), result.group(2)))
            continue
        m = RESUMED.match(line)
        if m and m.group(1) in pending:
            result = RESULT.search(m.group(3))
            if result:
                events.append((*pending.pop(m.group(1)), int(result.group(1)), result.group(2)))
    return events
# ---- end of verbatim block ----


def digest(path):
    h, size = hashlib.sha256(), 0
    with open(path, 'rb') as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def hits(lines):
    out = []
    for line in lines:
        m = CALL_TT.search(line)
        if not m or int(m.group(3)) < 0:
            continue
        low = m.group(2).lower()
        found = [f for f in FRAGMENTS if f in low]
        if found:
            p = PATH.match(m.group(2))
            out.append((found, p.group(1) if p else None))
    return out


def classify(found_hits, root, names):
    bound = {root + '/' + n for n in names}
    table = {f: {c: 0 for c in CLASSES + ('total', 'outside_normpath_in_A', 'outside_path_unparsed')} for f in FRAGMENTS}
    for found, path in found_hits:
        if path is not None and path in bound:
            kind = 'A_code_root'
        elif path is not None and path in SCENARIONET:
            kind = 'B_scenarionet'
        elif path is not None and path.startswith(ENV):
            kind = 'C_environment'
        else:
            kind = 'outside'
        for f in found:
            table[f]['total'] += 1
            table[f][kind] += 1
            if kind == 'outside':
                if path is None:
                    table[f]['outside_path_unparsed'] += 1
                elif os.path.normpath(path) in bound:
                    table[f]['outside_normpath_in_A'] += 1
    return table


def show(tag, table):
    for f in FRAGMENTS:
        row = table[f]
        print('%s fragment %r: total %d, A_code_root %d, B_scenarionet %d, C_environment %d, outside %d, '
              'outside_normpath_in_A %d, outside_path_unparsed %d'
              % (tag, f, row['total'], row['A_code_root'], row['B_scenarionet'], row['C_environment'], row['outside'],
                 row['outside_normpath_in_A'], row['outside_path_unparsed']))


def main():
    a1, r2 = sys.argv[1], sys.argv[2]
    print('a1 names %d, r2 names %d, scenarionet paths %d' % (len(A1_NAMES), len(R2_NAMES), len(SCENARIONET)))
    got, size = digest(a1)
    if got != A1_SHA:
        print('a1 trace digest MISMATCH')
        return 1
    print('a1 trace sha256 %s bytes %d MATCH' % (got, size))
    with open(a1, encoding='utf-8', errors='replace') as handle:
        lines = handle.read().splitlines()
    base_hits = hits(lines)
    totals = {f: sum(1 for found, _ in base_hits if f in found) for f in FRAGMENTS}
    for f in FRAGMENTS:
        print('a1 fragment %r succeeded total %d, expected %d: %s'
              % (f, totals[f], A1_TOTALS[f], 'MATCH' if totals[f] == A1_TOTALS[f] else 'MISMATCH'))
    if totals != A1_TOTALS:
        return 1
    base = classify(base_hits, A1_ROOT, A1_NAMES)
    show('a1', base)
    plants = (
        ('code_root_postlabel_py', A1_ROOT + '/postlabel.py', 'outside'),
        ('environment_scenario_other', ENV + 'lib/python3.10/site-packages/scenario_dummy_module.py', 'C_environment'),
        ('home_label_dummy_npy', '/home/thsxw/x/label_dummy.npy', 'outside'),
    )
    planted_ok = True
    for name, path, want in plants:
        line = '999 openat(AT_FDCWD, "%s", O_RDONLY|O_CLOEXEC) = 7</x>' % path
        table = classify(hits(lines + [line]), A1_ROOT, A1_NAMES)
        gained = sorted({c for f in FRAGMENTS for c in CLASSES if table[f][c] > base[f][c]})
        ok = gained == [want]
        planted_ok &= ok
        print('plant %s: gained %s, expected %s: %s' % (name, ','.join(gained) or 'none', want, 'PASS' if ok else 'MISMATCH'))
    print('plants %s' % ('PASS' if planted_ok else 'MISMATCH'))
    if not os.path.exists(r2):
        print('r2 trace: not present')
        return 0
    got, size = digest(r2)
    print('r2 trace sha256 %s bytes %d' % (got, size))
    with open(r2, encoding='utf-8', errors='replace') as handle:
        r2_lines = handle.read().splitlines()
    events = len(parse_trace(r2_lines))
    print('r2 parse_trace events %d, expected %d: %s' % (events, R2_EVENTS, 'MATCH' if events == R2_EVENTS else 'MISMATCH'))
    show('r2', classify(hits(r2_lines), R2_ROOT, R2_NAMES))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
PYTOOL
echo "tool exit $?"
