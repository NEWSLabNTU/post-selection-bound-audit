"""Fills the template of the release with what is already known on this PC; every other field stays TO_BE_FILLED, so release41.check refuses
it. Nothing here releases a read. The digests are taken from the files named in SOURCES, not typed.
Usage: make_draft41.py <new draft.json> <new list of open fields.txt>"""
import json
import re
import sys
from hashlib import sha256
from pathlib import Path

Q = Path(__file__).resolve().parent
sys.path.insert(0, str(Q / 'code'))
import release41 as r
from store41 import wire

MT = Q.parent
T5 = Q.parents[3]
PAGE = T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
SIGN = T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md'
SOURCES = dict(origins=MT / 'receive08/origins.json', b08=MT / 'link08prod/tail08b_collect_c1.out', o07=MT / 'link08prod/order139s07_collect07_tail1.out',
               o08=MT / 'link08prod/order139s08_collect08_tail1.out',
               k07=MT / 'link08prod/ordercert07_collect07_c3.out', k08=MT / 'link08prod/ordercert08_collect08_c3.out', o06=T5 / 'cl1330_keyan10/records/primary30_high06.json',
               identity=MT.parent / 'cl1118_inputs/records/COPIES_COMPARED_01.txt', bindings=MT / 'order139s08/BINDINGS.tsv')
H = lambda p: sha256(p.read_bytes()).hexdigest()
d = r.TEMPLATE()
page, sign = PAGE.read_bytes(), SIGN.read_bytes()
code = r.manifest(Q / 'code')
assert all(code[k].encode() in page for k in r.BOUND) and H(PAGE).encode() in sign
d['registration'] = dict(page=dict(path=r.OPEN, sha256=H(PAGE)), signature=dict(path=r.OPEN, sha256=H(SIGN)), signed_by='负责人')
d['code'] = code
d['interpreter'] = dict(path='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', python='3.10.22', numpy='2.2.6',
                        sha256='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
origins = json.loads(SOURCES['origins'].read_bytes())
b08 = json.loads(next(x for x in SOURCES['b08'].read_text('utf-8').splitlines() if x.startswith('{')))['supplement']
o06 = json.loads(SOURCES['o06'].read_bytes())


def closed(p, role='formal'):
    x, = [x for x in p.read_text('utf-8').splitlines() if x.startswith(role + ' CLOSED ')]
    return dict(json.loads(x.split(' ', 3)[3]), closed=x.split(' ')[2])


a, b, c = (d['ledgers'][str(s)] for s in r.SEEDS)
for arm in ('F', 'C'):
    a[arm]['receipt'], b[arm]['receipt'] = origins['06']['receipt'], origins['07']['receipt']
    k = b08['arms'][dict(F='formal', C='certificate')[arm]]
    c[arm].update(receipt=k['receipt'], pins=k['pins'])
b['F']['pins'] = origins['07']['F_pins']
for arm in ('O', 'O_CERT'):
    a[arm].update(closed=o06[arm]['closed'], pins=o06[arm]['pins'])
for x, tag in ((b, '07'), (c, '08')):
    for arm, k, role in (('O', 'o', 'formal'), ('O_CERT', 'k', 'certificate')):
        z = closed(SOURCES[k + tag], role)
        assert z['role'] == role and z['release'] is False
        x[arm].update(closed=z['closed'], pins=z['pins'])
old = {x.split()[1]: dict(zip(x.split()[2::2], x.split()[3::2])) for x in SOURCES['identity'].read_text('utf-8').splitlines() if x.startswith('IDENTITY s0')}
for x, tag in ((a, '06'), (b, '07'), (c, '08')):
    k = old['s%s_formal' % tag]
    assert k['checkpoint'] in SOURCES['bindings'].read_text('utf-8')        # the producer of the new ledgers binds the same one
    x['checkpoint_sha256'] = k['checkpoint']
    d['inputs']['input']['sha256'], d['inputs']['selection']['sha256'] = k['input'], k['selection']
    d['tables']['202610' + tag]['origins']['sha256'] = H(SOURCES['origins'])
assert a['checkpoint_sha256'] == o06['checkpoint'] and len({(k['input'], k['selection']) for k in old.values()}) == 1
places = []


def walk(x, at):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, at + [str(k)])
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, at + [str(i)])
    elif x == r.OPEN:
        places.append('/'.join(at))


walk(d, [])
with open(sys.argv[1], 'xb') as f:
    f.write(wire(d))
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(places) + '\n')
print('page', H(PAGE), 'signature', H(SIGN), 'files of code', len(code), 'open', len(places))
for k, p in SOURCES.items():
    print(k, H(p), p)
