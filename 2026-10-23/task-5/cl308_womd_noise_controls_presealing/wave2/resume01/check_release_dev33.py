# -*- coding: utf-8 -*-
"""CL541 section 4: the registered checkpoints in dev33's release.py against this task's table.  Offline.

Opens only that one file of dev33, and the code/ copy already read under CL539 ruling 6.  Both reference digests come
from the ruling's text by this script.  Lists no directory.  Exit 1 on any difference.
"""
import ast
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R, C = W / 'records', W.parent
T5 = C.parent
results = []


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(name, got, want):
    results.append(got == want)
    print('%s %s%s' % ('PASS' if got == want else 'DIFFERENT', name, '' if got == want else ' got %r want %r' % (got, want)))


def constant(p, name):
    found = [ast.literal_eval(n.value) for n in ast.parse(p.read_text(encoding='utf-8')).body
             if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == name]
    if len(found) != 1:
        sys.exit('STOP: %s assigned %d times' % (name, len(found)))
    return found[0]


ruling = T5 / 'cl541_cl308_hold_script' / 'RULING_CL308_W2_HOLD_SCRIPT_APPROVED.md'
sec = ruling.read_text(encoding='utf-8').split('## 4 ')[1].split('## 5 ')[0]
named = dict(re.findall(r'`(cl436_womd_reader_implementation\\[^`]+release\.py)`[^`]*`([0-9a-f]{64})`', sec))
check('ruling names two files', len(named), 2)
table = constant(C / 'wave2_plan' / 'proposed' / 'cl308_common.py', 'CHECKPOINT')
manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
check('table file = wave-2 manifest', sha(C / 'wave2_plan' / 'proposed' / 'cl308_common.py'), manifest['cl308_common.py'])
want = {int(s): table[s]['sha256'] for s in table}
regs = []
for rel, digest in sorted(named.items()):
    p = T5.joinpath(*rel.split('\\'))
    check('digest = ruling: ' + rel, sha(p), digest)
    reg = constant(p, 'REGISTERED_CHECKPOINTS')
    regs.append(reg)
    check('registry = CL308 table, %d seeds: %s' % (len(want), rel), reg, want)
    for g in ('review_r_20261008/GATE_R_20261008.json', 'review_w2a_close/GATE_V_20261008.json'):
        check('seed 08 = identity in %s: %s' % (g.split('/')[1], rel),
              reg[20261008], json.loads((R / g).read_bytes())['adapter_env']['identity']['checkpoint_sha256'])
check('the two registries are equal', regs[0], regs[-1])
print('checks %d, different %d' % (len(results), results.count(False)))
print('not compared: every other part of the two files (their bytes differ); dev33 receipts.py and whether it still uses'
      ' this registry as line 497 of code/ does (not named, not read); dev33 is not frozen; the checkpoint files; the seal')
sys.exit(0 if all(results) else 1)
