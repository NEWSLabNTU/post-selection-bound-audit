"""CL1014-04 T3 follow-up: per field, compare 142's digests (select_all REC lines) with the ego branch (A) and the
training branch (C) digests printed by s4_diag3_241.sh for the same records.
usage: python -I -B compare_branch_digests.py SELECT_ALL_CONSOLE DIAG3_CONSOLE"""
import json, sys
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), 'p5code_r2'))
from compare_digests import load
ref = load(sys.argv[1])
for line in open(sys.argv[2], encoding='utf-8'):
    if line.startswith('DIGESTS '):
        _, key, v, js = line.rstrip('\n').split(' ', 3)
        d = json.loads(js)
        diff = [f for f in sorted(ref[key]) if d.get(f) != ref[key][f]]
        print('BRANCH_VS_142', key, v, 'fields', len(ref[key]), 'differing', len(diff), ','.join(diff) or '-')
