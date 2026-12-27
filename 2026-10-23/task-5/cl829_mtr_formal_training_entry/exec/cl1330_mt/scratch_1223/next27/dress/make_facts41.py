"""On the PC: what the release of the label-free pass on the twelve real ledgers names, from files, nothing typed but folders. Every digest of a ledger is
taken from two records that must agree where both exist: the first draft of the release and the plan of the transfer (07, 08), the acceptance receipts read
on 241 and 139 (06 F and C, 07 C and F). Usage: make_facts41.py <new facts.json>"""
import json
import re
import sys
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parents[1]
MT = R.parent
sys.path.insert(0, str(R / 'code'))
from store41 import wire

draft = json.loads((MT / 'first_read_parent/RELEASE_DRAFT_MTR_WOMD_20261223.json').read_bytes())
plan = json.loads((R / 'transfer/PLAN_TRANSFER_r1.json').read_bytes())
HOME = plan['home']
SITE = {'20261006': dict(F='/home/thsxw/cl1284_mtr06_gpu0/formal', C='/home/thsxw/cl1286_mtr06_gpu0/certificate',
                         O='/home/thsxw/MT_CL1330_ORDER_HIGH_06/formal/ledger', O_CERT='/home/thsxw/MT_CL1330_ORDER_HIGH_06/certificate/ledger')}
moved = {}
for x in plan['ledgers']:
    tag, arm = x['name'].split('_', 1)
    moved.setdefault('202610' + tag, {})[arm] = x
seen = {}
for f in (R / 'transfer/t01_241.view', R / 'transfer/records/t01_139.out'):
    for a, b, c in re.findall(r'^PINS (\d\d) (F|C) (\{.*\})$', f.read_text('utf-8'), re.M):
        seen[a, b] = json.loads(c)
OPEN, count = 'TO_BE_FILLED', 0
for s, arms in draft['ledgers'].items():
    tag = s[-2:]
    for arm in ('F', 'C', 'O', 'O_CERT'):
        a, others = arms[arm], []
        if s in moved:
            x = moved[s][arm]
            others.append(x['pins'])
            a['root'] = HOME + '/' + x['name'] + ('/' + x['inner'] if x['inner'] else '')
            if 'closed' in a:
                assert x['closed'] == {'CLOSED': a['closed']}, (s, arm)
        else:
            a['root'] = SITE[s][arm]
        if (tag, arm) in seen:
            others.append(seen[tag, arm])
        for name, pin in a['pins'].items():
            values = {o[name] for o in others if name in o} | ({pin} - {OPEN})
            assert len(values) == 1, (s, arm, name, values)
            a['pins'][name], = values
            count += 1
assert OPEN not in json.dumps(draft['ledgers'])
T = '/home/thsxw/mtr_formal_241/mt_cl1308_a02/%s_pair'
I = '/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209'
stage = re.search(r'windows\.jsonl.{0,200}?([0-9a-f]{64})', (MT.parents[2] / 'cl1341_mtr_first_read_prep/DISPATCH_MTR_FIRST_READ_PREP_20261223.md').read_text('utf-8'), re.S)
origins = MT / 'receive08/origins.json'
facts = dict(ledgers=draft['ledgers'], interpreter=draft['interpreter'],
             inputs=dict(input=dict(path=I + '/INPUT.json', sha256=draft['inputs']['input']['sha256']), selection=dict(path=I + '/SELECTION.json', sha256=draft['inputs']['selection']['sha256']),
                         stage=dict(path='/mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl', sha256='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'), npz_root=I),
             pairs={s: T % s for s in draft['ledgers']}, origins=origins.read_text('utf-8'), origins_sha256=sha256(origins.read_bytes()).hexdigest())
assert facts['origins_sha256'] == draft['tables']['20261006']['origins']['sha256'] and facts['origins'].encode() == origins.read_bytes()
with open(sys.argv[1], 'xb') as f:
    f.write(wire(facts))
print('digests of ledgers', count, 'agree; facts', sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
for s, arms in facts['ledgers'].items():
    for arm in ('F', 'C', 'O', 'O_CERT'):
        print(s, arm, arms[arm]['root'], sorted(arms[arm]['pins']))
print('stage digest stands in the dispatch or the Wayformer program:', '968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac' in (MT.parents[2] / 'cl1316_wf_main/bound.py').read_text('utf-8'))
