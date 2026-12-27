"""Check the saved deploy output of remote/deploy_0708_01.sh (plan rows P1-P10 and the acceptance rehearsal).
usage: python -B check_deploy_0708.py OUT.txt [--selftest]"""
import copy
import json
import re
import sys

RUNS = {'s07': ('cl829-mtr-nuplan-s20261007-a0001', 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe', '00000001:01:00.0', 'formal', 'train'),
        's08': ('cl829-mtr-nuplan-s20261008-a0001', 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8', '00000000:01:00.0', 'formal', 'train')}
ARMS = ('s1', 's2', 'ref_a', 'ref_b', 'native_a', 'native_b', 'timing_non_strict')
CASES = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
WANT = {'none': ('0', 'PASS', 'None'), 's1_rc': ('1', 'FAIL', 's1'), 'identical_e1': ('1', 'FAIL', 'identical_e1'), 'identical_e2': ('1', 'FAIL', 'identical_e2'),
        'resume': ('1', 'FAIL', 'resume'), 's2_no_divergence': ('0', 'PASS', 'None'), 'native_b_rc': ('1', 'FAIL', 'native_b')}


def load(text):
    d = {'parsed': {}, 'rc': {}, 'reh': {}, 'acc': {}, 'sums': None, 'done': False, 'apps': []}
    for line in text.splitlines():
        if line.startswith('PARSED '):
            p = json.loads(line[7:])
            d['parsed'][p['run_identity']] = p
        m = re.match(r'PARSE_RC (\S+) (\d+)$', line)
        if m:
            d['rc'][m.group(1)] = m.group(2)
        m = re.match(r'(PASS|FAIL) ([A-J]\d?) ', line)
        if m:
            d['reh'][m.group(2)] = m.group(1)
        m = re.match(r'ACCEPT_REHEARSAL (\S+) rc (\d+) (\S+) (\S+) (\d+)$', line)
        if m:
            d['acc'][m.group(1)] = (m.group(2), m.group(3), m.group(4))
        if line.startswith('SUMS_OK '):
            d['sums'] = int(line.split()[1])
        if line.startswith('GPU-') and ',' in line:
            d['apps'].append(line)
        d['done'] = d['done'] or line.strip() == 'DEPLOY_0708_DONE'
        if line.startswith('CHAIN_REHEARSAL_RC '):
            d['reh_rc'] = line.split()[1]
    return d


def formal_ok(d):
    return all(d['rc'].get(k) == '0' and (p := d['parsed'].get(r[0])) and (p['device'], p['bus'], p['purpose'], p['kind']) == r[1:] and p['roots'] == 20
               and p['deterministic'] is True and p['reference_backward'] is False for k, r in RUNS.items())


def arms_ok(d):
    for a in ARMS:
        p = d['parsed'].get('cl829-nuplan-mig08-%s-a' % a)
        if d['rc'].get(a) != '0' or not p or p['device'] != RUNS['s08'][1] or p['bus'] != RUNS['s08'][2] or p['kind'] != 'segment' or p['seed'] != 20261006:
            return False
        if p['reference_backward'] != a.startswith('ref') or p['deterministic'] != (a != 'timing_non_strict'):
            return False
    return True


ROWS = [('D1', 'both formal configs resolve on 142 with the right device, bus, roots and determinism', formal_ok, lambda d: d['parsed'][RUNS['s08'][0]].update(bus='00000001:01:00.0')),
        ('D2', 'seven MIG arms resolve with the MIG device, seed 20261006, reference/determinism switches as accepted', arms_ok, lambda d: d['parsed']['cl829-nuplan-mig08-ref_b-a'].update(reference_backward=False)),
        ('D3', 'acceptance tree digests all equal (%d files)' % 145, lambda d: d['sums'] == 145, lambda d: d.update(sums=144)),
        ('D4', 'chain rehearsal: all 15 cases pass', lambda d: d.get('reh_rc') == '0' and [d['reh'].get(c) for c in CASES] == ['PASS'] * len(CASES), lambda d: d['reh'].update(G='FAIL')),
        ('D5', 'acceptance rehearsal on the stored whole-card outputs: verdicts and stopping points as planned', lambda d: d['acc'] == WANT, lambda d: d['acc'].update(resume=('0', 'PASS', 'None'))),
        ('D6', 'deploy reached its end; the two Wayformer processes were the only GPU processes', lambda d: d['done'] and len(d['apps']) == 2, lambda d: d['apps'].append('x'))]
text = open([a for a in sys.argv[1:] if not a.startswith('--')][0], encoding='utf-8', errors='replace').read()
base = load(text)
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
fail = []
for n, t, f, _ in ROWS:
    ok = f(base)
    print('PASS' if ok else 'FAIL', n, t)
    if not ok:
        fail.append(n)
print('RC', base['rc'], 'SUMS', base['sums'], 'ACC', base['acc'])
print('RESULT', 'PASS' if not fail else 'FAIL', 'fail=%s' % fail)
sys.exit(1 if fail else 0)
