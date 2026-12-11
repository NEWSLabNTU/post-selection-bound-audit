"""CL999F supplement 01 (SUPPLEMENT_01_CL999F.md e8c45e10): build the hit-classification tool and its 241 script.

Every constant comes from a bound local source, checked by digest before use:
  a1 class A names  the 34 names checked in launch/f_00_precheck_a1_241_r2.sh (6365187e) + 'apply_heldout_r3.py'
  r2 class A names  apply_heldout_r2.py (61dab67d, the driver supplement 01 P0 checked) expected_code() + its own name
  class B paths     the two scenarionet paths in exec_glue/records/ssh_6201_stdout.txt line 6
  parse_trace       acceptance_checks_02.py (a5b18b13) lines 83-110, copied verbatim
Writes tools/classify_hits_01.py and launch/g_01_classify_241.sh (refuses to overwrite different bytes).
usage: python -I -B tools/make_classify_01.py   (run from exec_glue/cl999f)
"""
import hashlib
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
GLUE = HERE.parent
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SOURCES = {
    HERE / 'launch/f_00_precheck_a1_241_r2.sh': '6365187e8074783e939bedc9b068d924df80886453bc11176915cf7b7bee3960',
    GLUE / 'apply_heldout_r2.py': '61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596',
    GLUE / 'tools/acceptance_checks_02.py': 'a5b18b134348068d5338cd13dff405b93c032365da027ae1e3e746b3626a5754',
    HERE / 'tools/trace_tokens_01.py': 'ff8d9459ff3349e87bf808cbf98c3abdc159a3e30e43e1e43d2d89a77bea0786',
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    for path, want in SOURCES.items():
        if sha(path.read_bytes()) != want:
            raise SystemExit(f'{path.name}: digest differs from the bound value')
    pre = (HERE / 'launch/f_00_precheck_a1_241_r2.sh').read_text(encoding='utf-8').splitlines()
    a1_names = [line.split('  ', 1)[1] for line in pre if re.fullmatch(r'[0-9a-f]{64}  \S+', line)]
    if len(a1_names) != 34:
        raise SystemExit(f'pre-check script lists {len(a1_names)} names, not 34')
    a1_names = sorted(a1_names + ['apply_heldout_r3.py'])

    spec = importlib.util.spec_from_file_location('apply_heldout_r2_names', GLUE / 'apply_heldout_r2.py')
    r2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r2)
    r2_names = sorted(list(r2.expected_code()) + ['apply_heldout_r2.py'])
    if len(r2_names) != 35:
        raise SystemExit(f'r2 names {len(r2_names)}, not 35')

    rec = (GLUE / 'records/ssh_6201_stdout.txt').read_text(encoding='utf-8').splitlines()
    scenarionet = json.loads(rec[5])['scenarionet_metadata_opened_and_token_checked']
    if len(scenarionet) != 2:
        raise SystemExit('record line 6 does not list two scenarionet paths')

    acc = (GLUE / 'tools/acceptance_checks_02.py').read_text(encoding='utf-8').splitlines()
    block = acc[82:110]  # lines 83-110: OPEN, RESUMED, CALL, RESULT and parse_trace
    if not (block[0].startswith('OPEN = ') and block[6].startswith('def parse_trace(lines):')
            and block[-1].strip() == 'return events'):
        raise SystemExit('acceptance_checks_02.py lines 83-110 are not the parse_trace block')

    tool = TEMPLATE.format(
        a1_names=',\n    '.join(repr(n) for n in a1_names),
        r2_names=',\n    '.join(repr(n) for n in r2_names),
        scenarionet=',\n    '.join(repr(p) for p in scenarionet),
        parse_trace='\n'.join(block))
    data = tool.encode('utf-8')
    tool_path = HERE / 'tools/classify_hits_01.py'
    if tool_path.exists() and tool_path.read_bytes() != data:
        raise SystemExit('classify_hits_01.py exists with other bytes; write a new name instead')
    tool_path.write_bytes(data)

    script = '\n'.join([
        'set -u', 'umask 077',
        '# CL999F supplement 01: classify trace hits of label/scenario (read only; nothing written on 241)',
        "echo \"241 clock: $(date '+%F %T %z')\"",
        'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2',
        'df -Pk /home | tail -1',
        f'echo "tool classify_hits_01.py sha256 {sha(data)}"',
        f"{PY} -I -B - /home/thsxw/cl999_ho7b_decision/private_ho7b_a1/read.trace "
        "/home/thsxw/cl999_glue_rehearsal/r2/private/read.trace <<'PYTOOL'",
        tool.rstrip('\n'), 'PYTOOL', 'echo "tool exit $?"']) + '\n'
    sdata = script.encode('utf-8')
    spath = HERE / 'launch/g_01_classify_241.sh'
    if spath.exists() and spath.read_bytes() != sdata:
        raise SystemExit('g_01_classify_241.sh exists with other bytes; write a new name instead')
    spath.write_bytes(sdata)
    print(sha(data), 'tools/classify_hits_01.py', 'a1 names', len(a1_names), 'r2 names', len(r2_names))
    print(sha(sdata), 'launch/g_01_classify_241.sh')


TEMPLATE = '''"""CL999F supplement 01: classify successful opens whose path text contains 'label' or 'scenario'. Counts only.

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
A1_TOTALS = {{'label': 3, 'scenario': 2}}
A1_ROOT = '/home/thsxw/cl999_ho7b_decision/code_r3'
R2_ROOT = '/home/thsxw/cl999_glue_rehearsal/r2/code'
R2_EVENTS = 99832
ENV = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/'
FRAGMENTS = ('label', 'scenario')
CLASSES = ('A_code_root', 'B_scenarionet', 'C_environment', 'outside')
A1_NAMES = (
    {a1_names},
)
R2_NAMES = (
    {r2_names},
)
SCENARIONET = (
    {scenarionet},
)
CALL_TT = re.compile(r'\\b(open|openat|openat2)\\((.*)\\)\\s*=\\s*(-?\\d+)')
PATH = re.compile(r'^(?:[A-Z_0-9]+(?:<[^>]*>)?, )?"((?:[^"\\\\]|\\\\.)*)"')

# ---- acceptance_checks_02.py lines 83-110, verbatim ----
{parse_trace}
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
    bound = {{root + '/' + n for n in names}}
    table = {{f: {{c: 0 for c in CLASSES + ('total', 'outside_normpath_in_A', 'outside_path_unparsed')}} for f in FRAGMENTS}}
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
    totals = {{f: sum(1 for found, _ in base_hits if f in found) for f in FRAGMENTS}}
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
        gained = sorted({{c for f in FRAGMENTS for c in CLASSES if table[f][c] > base[f][c]}})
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
'''

if __name__ == '__main__':
    main()
