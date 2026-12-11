"""CL999G supplement 04, R0: the real-run constants in join_entry.py against their sources (local, read-only).

usage: python -I -B check_real_bindings.py T5
  a1 seal: cl999f records ssh_6495 lines 15 (seal_manifest), 17 (PUBLIC.json), 25 (read.trace)  [supplement 04 1.1]
  v0/L:    cl999g records ssh_6516 line 17 (v0L_manifest.json)                                   [SUPP02 claim C24]
  bound / inputs / reader digests: the local copies named in the acceptance plan section 1.
CODE_R3 digests are checked by the entry itself on 241 (the files are there only).  Prints PASS/FAIL per item.
"""

import ast
import hashlib
import re
import sys
from pathlib import Path

T5 = Path(sys.argv[1])
G = T5 / 'cl999_heldout_protected_build_prep' / 'exec_glue'
ENTRY = G / 'cl999g' / 's04' / 'code' / 'join_entry.py'
HEX = re.compile(r'\b[0-9a-f]{64}\b')
ok = []


def consts():
    tree = ast.parse(ENTRY.read_text(encoding='utf-8'))
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return out


def line(path, n):
    with open(path, 'r', encoding='utf-8', errors='backslashreplace') as f:
        return f.read().split('\n')[n - 1]


def item(name, cond, detail):
    ok.append(bool(cond))
    print('%-40s %s  %s' % (name, 'PASS' if cond else 'FAIL', detail))


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


C = consts()
s6495 = G / 'cl999f' / 'records' / 'ssh_6495_stdout.txt'
for key, n, name in (('seal_manifest_sha256', 15, 'seal_manifest.json'), ('public_sha256', 17, './PUBLIC.json'),
                     ('trace_sha256', 25, './read.trace')):
    text = line(s6495, n)
    found = HEX.findall(text)
    item('a1 %s (6495 line %d)' % (key, n), found and found[0] == C['REAL_A1'][key] and
         (name in text or key == 'seal_manifest_sha256'), '%s… vs %s…' % (found[0][:8] if found else None,
                                                                          C['REAL_A1'][key][:8]))
text = line(G / 'cl999g' / 'records' / 'ssh_6516_stdout.txt', 17)
found = HEX.findall(text)
item('v0L manifest (6516 line 17)', found and found[0] == C['REAL_V0L_MANIFEST'] and 'v0L_manifest.json' in text,
     '%s… vs %s…' % (found[0][:8] if found else None, C['REAL_V0L_MANIFEST'][:8]))

LOCAL = {
    'postlabel_analysis.py': T5 / 'cl965_heldout7b_apply_entry' / 'exec2' / 'postlabel_analysis.py',
    'day_bands.py': T5 / 'cl965_heldout7b_apply_entry' / 'exec2' / 'day_bands.py',
    'bands.py': T5 / 'cl949_heldout_v1_1_scripts' / 'exec_r2' / 'bands.py',
    'postlabel.py': T5 / 'cl949_heldout_v1_1_scripts' / 'exec_r2' / 'postlabel.py',
    'cl485_core.py': T5 / 'cl488_projection_sign_core' / 'cl485_core.py',
    'cl474_core.py': T5 / 'cl474_projection_sign_deletion_minade6' / 'code' / 'cl474_core.py',
    'stat_inference.py': T5 / 'cl162_policy_pipeline_code' / 'code' / 'inputs' / 'stat_inference.py',
    'cl162/__init__.py': T5 / 'cl162_policy_pipeline_code' / 'code' / 'cl162' / '__init__.py',
    'cl162/core.py': T5 / 'cl162_policy_pipeline_code' / 'code' / 'cl162' / 'core.py',
    'cl162/report.py': T5 / 'cl162_policy_pipeline_code' / 'code' / 'cl162' / 'report.py',
    'ho7b_join_reader.py': G / 'cl999g' / 'code' / 'ho7b_join_reader.py',
}
table = {**C['BOUND'], **C['INPUTS'], **C['READER']}
item('local table covers every bound name', set(table) == set(LOCAL), sorted(set(table) ^ set(LOCAL)))
for name in sorted(LOCAL):
    got = sha(LOCAL[name])
    item('digest %s' % name, got == table.get(name), '%s… vs %s…' % (got[:8], str(table.get(name))[:8]))
print('SUMMARY %d/%d PASS' % (sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
