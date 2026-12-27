"""Reads only. The draft field by field against the release the label-free pass ran with, and the pins against the other records in the task's own folder."""
import json
import re
from hashlib import sha256
from pathlib import Path

R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
T5 = R.parents[3]
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
J = lambda p: json.loads(Path(p).read_bytes())
a, b = J(R / 'dress/receipts_4/RELEASE.json'), J(R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json')
got = R / 'dress/receipts_4'
print('release of the pass', H(got / 'RELEASE.json'))
for s in (20261006, 20261007, 20261008):
    x = J(got / ('PRELABEL_%d.json' % s))
    print(s, 'receipt names that release', x['release'] == H(got / 'RELEASE.json'), 'below', x['below_a_hundredth'], 'unequal', x['unequal'],
          'largest apart', max(x['apart_mm'].values()), max(x['apart_mm'], key=x['apart_mm'].get), 'N6', x['apart_mm']['threshold_N6'], 'm =', x['apart_mm']['threshold_N6'] * 1000, 'mm', 'feature', x['apart_feature'])


def flat(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, at + '/' + str(k))
    elif isinstance(x, list) and at != '/labels/closed':
        for i, v in enumerate(x):
            yield from flat(v, at + '/%d' % i)
    else:
        yield at, x


A, B = dict(flat(a)), dict(flat(b))
print('\nleaves: pass', len(A), 'draft', len(B), 'same', sum(k in B and B[k] == v and type(B[k]) is type(v) for k, v in A.items()))
for k in sorted(set(A) | set(B)):
    if A.get(k, '(none)') != B.get(k, '(none)'):
        print(k, '|', str(A.get(k, '(none)'))[:120], '->', str(B.get(k, '(none)'))[:150])
print('\nwhole blocks the same:', {k: a[k] == b[k] for k in ('interpreter', 'inputs', 'ledgers', 'tables', 'code', 'code_root', 'poll_seconds', 'counts', 'seeds', 'science', 'order_control', 'conditions', 'disclosures', 'host', 'uid', 'attempt', 'status', 'mode', 'version')})

facts = J(R / 'dress/FACTS_1.json')
print('facts the same as the draft: ledgers', facts['ledgers'] == b['ledgers'], 'inputs', facts['inputs'] == b['inputs'], 'interpreter', facts['interpreter'] == b['interpreter'])
origins = json.loads(facts['origins'])
print('origins digest', sha256(facts['origins'].encode()).hexdigest() == b['tables']['20261006']['origins']['sha256'], '| the same origins for the three', len({json.dumps(b['tables'][s]['origins']) for s in b['tables']}))
plan = {x['name']: x for x in J(R / 'transfer/PLAN_TRANSFER_r1.json')['ledgers']}
home = J(R / 'transfer/PLAN_TRANSFER_r1.json')['home']
seen = {}
for f in (R / 'transfer/t01_241.view', R / 'transfer/t01_139.view'):
    t = f.read_text('utf-8')
    for p, q, c in re.findall(r'^PINS (\d\d) (F|C) (\{.*\})$', t, re.M):
        seen[p, q] = json.loads(c)
for s, arms in b['ledgers'].items():
    tag = s[-2:]
    for arm in ('F', 'C', 'O', 'O_CERT'):
        x, line = arms[arm], []
        n = '%s_%s' % (tag, arm)
        if n in plan:
            y = plan[n]
            line.append('plan pins %s root %s' % (y['pins'] == x['pins'], home + '/' + n + ('/' + y['inner'] if y['inner'] else '') == x['root']))
            if 'closed' in x:
                line.append('closed %s' % (y['closed']['CLOSED'] == x['closed']))
            r = J(got / ('ACCEPTED_%s.json' % n))
            line.append('accepted on 241 %s, root the same %s, wrong %s, windows %s' % (r['accepted'], r['root'] == x['root'], r['wrong'], r['windows']))
        if (tag, arm) in seen:
            line.append('acceptance receipt on the host lists the same pins %s' % (seen[tag, arm] == x['pins']))
        if 'receipt' in x and tag in origins and 'receipt' in origins[tag]:
            line.append('receipt as in origins %s' % (origins[tag]['receipt'] == x['receipt']))
        elif 'receipt' in x:
            line.append('receipt %s: no second record of it looked at here' % x['receipt'][:8])
        print(s, arm, ' | '.join(line) or 'no second record in the named folder')
print('disclosure 07 as in origins:', {k: origins['07'].get(k) for k in ('exception', 'C_exit', 'C_original_readback')}, b['disclosures']['20261007'])
sys_ = __import__('sys')
sys_.path.insert(0, str(R / 'code'))
sys_.dont_write_bytecode = True
import release41 as r
print('labels: kind attached', b['labels']['kind'] in r.ATTACHED, 'places', {k: b['labels'][k]['path'] == r.PLACES[k] and b['labels'][k]['sha256'] == v for k, v in r.FIRST_READ.items()}, b['labels']['converted_root'] == r.PLACES['converted_root'])
print('the two label places are the ones the pass had closed', a['labels']['closed'] == [b['labels']['annotations']['path'], b['labels']['converted_root']])
D = (T5 / 'cl1341_mtr_first_read_prep/DISPATCH_MTR_FIRST_READ_PREP_20261223.md').read_text('utf-8')
for k, v in (('stage', b['inputs']['stage']['sha256']), ('stage path', b['inputs']['stage']['path']), ('bindings', b['labels']['bindings']['sha256']), ('bindings path', b['labels']['bindings']['path']),
             ('annotations path', b['labels']['annotations']['path']), ('converted', b['labels']['converted_root']), ('cv', b['science']['cv_rule']), ('absent', b['science']['annotation_absent']), ('access log', b['access_log']['path'])):
    print('in the dispatch:', k, v in D)
