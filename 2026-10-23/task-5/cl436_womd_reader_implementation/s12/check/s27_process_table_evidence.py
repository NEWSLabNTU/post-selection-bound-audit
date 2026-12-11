"""CL436, process table: re-derive by a saved script what earlier drafts took from ad-hoc searches. Files of this task only.

Expectations, written before the run:
A  no line of dev33 womdr/*.py creates a process (seven spellings).
B  no member of dev33 standin/ calls one of the five preflight functions of seed_main.py:127-133 except through the entry.
C  the stored real pre-access evidence files are printed (seeds, steps passed, result): label-free step names only, no
   value read from data. None of them lists a preflight step other than the noise seal.
Not shown by this: runs whose evidence is not one of the named files.
"""
import json
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
D = S / 'stage/dev33'
EVID = ('exec/REAL_PREACCESS_EVIDENCE_25.json', 'exec/REAL_PREACCESS_EVIDENCE_26.json',
        'exec/REAL_PREACCESS_EVIDENCE_28.json', 'exec/REAL_PREACCESS_EVIDENCE_29.json',
        'exec/s07/20261007_REAL_PREACCESS_EVIDENCE.json')
SPAWN = re.compile(r'\bsubprocess\b|\bos\.fork\b|\bmultiprocessing\b|\bPopen\b|\bos\.exec|\bos\.system\b|\bposix_spawn\b')
FIVE = re.compile(r'\bcheck_(stage_a|cache_superset|ledger_superset|features|cl429)\s*\(')
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


files = sorted((D / 'womdr').glob('*.py'))
bad = ['%s:%d' % (p.name, i + 1) for p in files
       for i, line in enumerate(p.read_text(encoding='utf-8').split('\n')) if SPAWN.search(line)]
ok(files and not bad, 'A womdr: %d files read, process-creating lines %d %s' % (len(files), len(bad), bad[:8]))
files = sorted((D / 'standin').glob('*.py'))
bad = ['%s:%d' % (p.name, i + 1) for p in files
       for i, line in enumerate(p.read_text(encoding='utf-8').split('\n')) if FIVE.search(line)]
ok(files and not bad, 'B standin: %d files read, direct preflight calls %d %s' % (len(files), len(bad), bad[:8]))
for rel in EVID:
    doc = json.loads((R / rel).read_text(encoding='utf-8'))
    per = doc.get('per_seed') or {}
    for s, r in sorted(per.items()):
        print('note %s | seed %s | %s | %s | stop %s' % (rel, s, r.get('result'), r.get('steps_passed'),
                                                       (r.get('stop') or {}).get('category')))
    steps = [x for r in per.values() for x in r.get('steps_passed', []) if x.startswith('preflight')]
    ok(bool(per) and all(x == 'preflight:noise_seal_full' for x in steps),
       'C %s: seeds %s, preflight steps only the noise seal (%d)' % (rel, sorted(per), len(steps)))
print('## process table evidence: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
