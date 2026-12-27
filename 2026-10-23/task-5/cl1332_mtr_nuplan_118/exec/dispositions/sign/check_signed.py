# -*- coding: utf-8 -*-
"""Independent check of the signed dispositions of one seed.  Label-free, no scoring, no reading is started.
usage: check_signed.py SEED BUNDLE BLANK_DIR SIGNED_DIR OTHER_SIGNED_DIR TRIAL_DIR RECEIPTS_DIR PACKING_RECEIPT INDEX_DIR RECORD BAD_DIR"""
import json, sys
from pathlib import Path
SEED = int(sys.argv[1]); B, BLANK, SIGNED, OTHER, TRIAL, REC, PACK, INDEX, RECORD, BAD = (Path(x) for x in sys.argv[2:12])
sys.path.insert(0, str(B))
from order_gate import settled                               # noqa: E402
from packing_gate import access_gate                         # noqa: E402
import preconditions as PC                                   # noqa: E402
from wfledger.storage import file_sha, json_new              # noqa: E402
RSHA = '3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775'
WSHA = '57a982ece3f33a85be36f7c7532f423aec3cd1cfec83b4e8c19d8593d8a5deed'
JSHA = 'a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d'
ISHA = {20261006: 'dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed', 20261007: 'cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0'}[SEED]
DELIVERED = {20261006: dict(ORDER_OWNER='4c02fabaf5e31abc94cb23cf01ff292e21fc628f3a821c2e4072aa9a93897790', ORDER_RULING='094511fb8a850be5c6e97dcc5a9bcb0414c68f5128ca4c01d381c777b8559271',
                            PACKING_OWNER='2ea2f4006be8ddf49322209d4b71669855aa9635bd6759f13250e3cdc003c27a', PACKING_RULING='9a770a00355d8cc0e41f995bf219b48f1e4e6bdc1be29a060b8fa20b5c4b1933'),
             20261007: dict(ORDER_OWNER='1180d70cd596b76d81b2047df7fd488b4cb24a57e9892ce3be1856dd70108154', ORDER_RULING='fab8eda66c74d46a7b5af19675f9d1f2e95cab26acd16a07df75f069f8cce21a',
                            PACKING_OWNER='820abbc4de0ea2b88af14f6a11b514d64cb4ebf37c2e96d996d37d00cf7dd80a', PACKING_RULING='86209817f954db1d303e4eaea59ffad5db502597a9d7335e78772eb81387eb1d')}[SEED]
load = lambda p: json.loads(Path(p).read_bytes())
ref = lambda p: dict(path=str(p), sha256=file_sha(p))
bad = []


def check(name, ok, more=''):
    print('PASS' if ok else 'FAIL', SEED, name, more)
    if not ok: bad.append(name)


def refused(f):
    try: f()
    except Exception as e: return '%s: %s' % (type(e).__name__, str(e)[:110])
    return ''


def blanks_same(table): return [k for k, v in table.items() if file_sha(BLANK / (k + '_UNSIGNED.json')) != v]


def signature_faults(folder):
    out = []
    for k in DELIVERED:
        s, d = load(folder / (k + '_SIGNED.json')), load(BLANK / (k + '_UNSIGNED.json'))
        field = 'decision' if k.startswith('ORDER') else 'comparison'
        if set(s) != set(d) | {'signed'}: out.append(k + ' fields')
        if 'constructed' in s: out.append(k + ' constructed')
        if s.get('owner') != '负责人' or s.get(field) != 'include': out.append(k + ' owner or decision')
        if k.endswith('RULING') and s.get('reviewer') != '主线总表（二）': out.append(k + ' reviewer')
        if {x: y['sha256'] for x, y in s.get('signed', {}).items()} != dict(record=RSHA, words=WSHA, judgement=JSHA): out.append(k + ' basis')
    return out


def sentences(text):
    rows = {n: [x.split('|')[3].strip() for x in text.splitlines() if x.startswith('| %s |' % n)] for n in ('句一', '句二')}
    if any(len(v) != 1 for v in rows.values()): raise SystemExit('the table of the record')
    return rows['句一'][0], rows['句二'][0]


said = lambda: (load(SIGNED / 'ORDER_RULING_SIGNED.json')['rationale'], load(SIGNED / 'PACKING_RULING_SIGNED.json')['rationale'])
BAD.mkdir()
check('R1 the blanks are the delivered ones', not blanks_same(DELIVERED))
check('R1 must-fail: one digit of the table changed', blanks_same(dict(DELIVERED, ORDER_OWNER='0' + DELIVERED['ORDER_OWNER'][1:])) == ['ORDER_OWNER'])
f = signature_faults(SIGNED); check('R2 names, decision, basis and fields', not f, f or '')
f = signature_faults(TRIAL); check('R2 must-fail: the trial files', len(f) >= 4, '%d faults' % len(f))
text = RECORD.read_text(encoding='utf-8')
check('R3 the record is the signed one', file_sha(RECORD) == RSHA)
check('R3 the reasons equal the table of the record', said() == sentences(text), 'characters %d %d' % tuple(len(x) for x in said()))
check('R3 must-fail: one character of the table changed', said() != sentences(text.replace('我已知悉', '我已知道')))
b10, rank, pack = ref(REC / 'B10.json'), ref(REC / 'RANK.json'), load(PACK)
R, P = ref(SIGNED / 'ORDER_RULING_SIGNED.json'), ref(SIGNED / 'PACKING_RULING_SIGNED.json')
order = lambda d: settled(b10, load(b10['path']), d)
gate = lambda d: access_gate(str(PACK), file_sha(PACK), pack['formal_sha256'], pack['certificate_sha256'], d)
check('R4 the order gate takes it', order(R) is True)
g = gate(P); check('R4 the packing gate takes it', g['status'] == 'settled' and g['comparison'] == 'include' and g['decision_sha256'] == P['sha256'])
check('R4 the packing receipt belongs to the formal ledger of this seed', pack['formal_sha256'] == ISHA)
formal = PC.ledger_from(dict(path=str(INDEX), sha256=ISHA), 'formal')
entry = lambda d: PC.check_preconditions(dict(split='matched', receipts=dict(RANK=rank, B10=b10), **({'order_decision': d} if d else {})), formal, BAD, False)
w = refused(lambda: entry(R)); check('R4 the whole precondition check of the entry takes it, no scoring', not w, w)


def must(name, call, why):
    w = refused(call); check('must refuse: ' + name, bool(w) and why in w, w)


must('R4 order gate, no disposition', lambda: entry(None), 'needs the investigation and the owner disposition')
must('R4 packing gate, no disposition', lambda: gate(None), 'needs the reviewer record and owner disposition')
must('R4 order gate, unsigned blank', lambda: entry(ref(BLANK / 'ORDER_RULING_UNSIGNED.json')), 'ownership is incomplete')
must('R4 packing gate, unsigned blank', lambda: gate(ref(BLANK / 'PACKING_RULING_UNSIGNED.json')), 'ownership is incomplete')
must('R4 order gate, disposition of the other seed', lambda: entry(ref(OTHER / 'ORDER_RULING_SIGNED.json')), 'ownership is incomplete')
must('R4 packing gate, disposition of the other seed', lambda: gate(ref(OTHER / 'PACKING_RULING_SIGNED.json')), 'ownership is incomplete')
WORD = 'constructed for a must-refuse case; no signature'
for kind, field, call in (('ORDER', 'decision', order), ('PACKING', 'comparison', gate)):
    name = kind + '_RULING_SIGNED.json'
    d, o = load(SIGNED / name), load(SIGNED / (kind + '_OWNER_SIGNED.json'))
    changed = BAD / (kind + '_text.json'); json_new(changed, dict(d, rationale=d['rationale'][:-1] + '，', constructed=WORD))
    must('R5 %s, a character changed after signing' % kind, lambda: call(dict(path=str(changed), sha256=file_sha(SIGNED / name))), 'JSON digest differs')
    no = BAD / (kind + '_no.json'); json_new(no, dict(d, **{field: 'exclude'}, constructed=WORD))
    must('R5 %s, the decision turned to exclude' % kind, lambda: call(ref(no)), 'ownership is incomplete' if kind == 'ORDER' else 'do not bind this rule')
    who = BAD / (kind + '_owner.json'); json_new(who, dict(o, owner='another person', constructed=WORD))
    r2 = BAD / (kind + '_owner_ruling.json'); json_new(r2, dict(d, owner_disposition=ref(who), constructed=WORD))
    must('R5 %s, the owner document names someone else' % kind, lambda: call(ref(r2)), 'does not bind' if kind == 'ORDER' else 'do not bind this rule')
check('R1 the blanks are still the delivered ones', not blanks_same(DELIVERED))
for f in sorted(SIGNED.glob('*.json')): print('SIGNED_FILE', SEED, file_sha(f), f.name)
print('CHECK', SEED, 'PASS' if not bad else 'FAIL', bad or '')
sys.exit(bool(bad))
