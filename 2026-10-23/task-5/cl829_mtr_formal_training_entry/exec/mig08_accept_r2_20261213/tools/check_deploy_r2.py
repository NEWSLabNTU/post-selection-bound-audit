"""Check the saved output of remote/deploy_r2.sh against ACCEPTANCE_PLAN_R2.md.  usage: python -B check_deploy_r2.py OUT.txt [--selftest]"""
import copy
import json
import re
import sys

MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
ARMS = ('s1', 's2', 'ref_a', 'ref_b', 'native_a', 'native_b', 'timing_non_strict')
CASES = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'J']
WANT = {'none': ('0', 'PASS', 'None'), 's1_rc': ('1', 'FAIL', 's1'), 'identical_e1': ('1', 'FAIL', 'identical_e1'), 'identical_e2': ('1', 'FAIL', 'identical_e2'),
        'resume': ('1', 'FAIL', 'resume'), 's2_no_divergence': ('0', 'PASS', 'None'), 'native_b_rc': ('1', 'FAIL', 'native_b')}


def load(text):
    d = {'parsed': {}, 'rc': {}, 'reh': {}, 'acc': {}, 'sums': None, 'refc': [], 'kv': {}, 'lines': set(), 'apps': []}
    for line in text.splitlines():
        d['lines'].add(line.strip())
        if line.startswith('PARSED '):
            p = json.loads(line[7:])
            d['parsed'][p['run_identity']] = p
        if line.startswith('{"accept_sha256"'):
            d['refc'].append(json.loads(line))
        for m in [re.match(r'PARSE_RC (\S+) (\d+)$', line)]:
            if m:
                d['rc'][m.group(1)] = m.group(2)
        m = re.match(r'(PASS|FAIL) ([A-J]\d?) ', line)
        if m:
            d['reh'][m.group(2)] = m.group(1)
        m = re.match(r'ACCEPT_REHEARSAL (\S+) rc (\d+) (\S+) (\S+) (\d+)$', line)
        if m:
            d['acc'][m.group(1)] = (m.group(2), m.group(3), m.group(4))
        m = re.match(r'(SUMS_OK|REFC_NEW_RC|REFC_OLD_RC|CHAIN_REHEARSAL_RC) (\d+)$', line)
        if m:
            d['kv'][m.group(1)] = m.group(2)
        if line.startswith('GPU-') and ', ' in line:
            d['apps'].append(line)
    return d


def arms_ok(d):
    for a in ARMS:
        p = d['parsed'].get('cl829-nuplan-mig08-%s-a' % a)
        if d['rc'].get(a) != '0' or not p or p['device'] != MIG or p['kind'] != 'segment' or p['seed'] != 20261006:
            return False
        if p['reference_backward'] != a.startswith('ref') or p['deterministic'] != (a != 'timing_non_strict'):
            return False
    return True


def refc_ok(d):
    if len(d['refc']) != 2 or d['kv'].get('REFC_NEW_RC') != '0' or d['kv'].get('REFC_OLD_RC') != '4':
        return False
    n, o = d['refc']
    return (n['mode'] == o['mode'] == 'real' and n['problems'] == [] and n['binding_ref_a'] == n['binding_ref_c'] and n['replica_path_ref_c'].endswith('/ref_a')
            and any('binding_config_sha256' in x for x in o['problems']) and o['binding_ref_a'] == n['binding_ref_a'] != o['binding_ref_c'])


ROWS = [('R1', 'ref_c configuration from the finished MIG ref_a run: new program accepted, old program refused for the binding', refc_ok, lambda d: d['refc'][0].update(problems=['x'])),
        ('R2', 'acceptance tree digests all equal (145 files)', lambda d: d['kv'].get('SUMS_OK') == '145', lambda d: d['kv'].update(SUMS_OK='144')),
        ('R3', 'seven arms resolve on 142 with the MIG device, seed 20261006 and the accepted switches', arms_ok, lambda d: d['parsed']['cl829-nuplan-mig08-ref_b-a'].update(reference_backward=False)),
        ('R4', 'acceptance rehearsal: verdicts and stopping points as planned', lambda d: d['acc'] == WANT, lambda d: d['acc'].update(resume=('0', 'PASS', 'None'))),
        ('R5', 'chain rehearsal: all 14 cases pass', lambda d: d['kv'].get('CHAIN_REHEARSAL_RC') == '0' and [d['reh'].get(c) for c in CASES] == ['PASS'] * 14, lambda d: d['reh'].update(B='FAIL')),
        ('R6', 'first tree unchanged, no state folder yet, end reached', lambda d: {'FIRST_TREE_UNCHANGED', 'NO_STATE_YET', 'DEPLOY_R2_DONE'} <= d['lines'], lambda d: d['lines'].discard('FIRST_TREE_UNCHANGED'))]
base = load(open([a for a in sys.argv[1:] if not a.startswith('--')][0], encoding='utf-8', errors='replace').read())
if '--selftest' in sys.argv:
    good = 0
    for n, _, f, brk in ROWS:
        d = copy.deepcopy(base)
        brk(d)
        ok = f(base) and not f(d)
        good += ok
        print('CAUGHT' if ok else 'MISSED', n)
    print('SELFTEST %s %d of %d' % ('PASS' if good == len(ROWS) else 'FAIL', good, len(ROWS)))
    sys.exit(0 if good == len(ROWS) else 1)
bad = [n for n, t, f, _ in ROWS if not (print('PASS' if f(base) else 'FAIL', n, t) or f(base))]
print('GPU processes:', base['apps'])
print('RESULT', 'PASS' if not bad else 'FAIL ' + ' '.join(bad))
sys.exit(1 if bad else 0)
