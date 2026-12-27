"""Investigation records and unsigned disposition templates for seeds 06 and 07, then the entry's own gates on the real receipts.  Label-free.
usage: python -B dispositions.py SEED BUNDLE_DIR FORMAL_INDEX_DIR RECEIPTS_DIR NEAR_JUDGEMENT CAUSE_SUMMARY PACKING_DIR PACKING_JUDGE OTHER_RECEIPTS_DIR OUT_DIR MODE
MODE gates: the two gate functions alone (118 has no access module); MODE entry: the order cases go through the entry's whole precondition check (241)"""
import copy
import json
import re
import sys
from pathlib import Path

SEED, B, INDEX, REC, NEAR, CAUSE, PACK, PJUDGE, OTHER, OUT = int(sys.argv[1]), *(Path(x) for x in sys.argv[2:11])
sys.path.insert(0, str(B))
from order_gate import settled  # noqa: E402
from packing_gate import access_gate  # noqa: E402
MODE = sys.argv[11]
assert MODE in ('gates', 'entry')
if MODE == 'entry':
    import preconditions as PC  # noqa: E402
from wfledger.storage import file_sha, json_new  # noqa: E402

ISHA = {20261006: 'dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed', 20261007: 'cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0'}[SEED]
OUT.mkdir()
load = lambda p: json.loads(Path(p).read_bytes())
ref = lambda p: dict(path=str(p), sha256=file_sha(p))


def new(p, doc):
    json_new(p, doc)
    return ref(p)


results = []


def expect(name, refuse, call, why=''):
    try:
        value, error = call(), ''
    except Exception as e:                                   # the gate's own refusal, whatever its class
        value, error = None, '%s: %s' % (type(e).__name__, e)
    ok = (bool(error) and why in error) if refuse else (not error)
    results.append(ok)
    print('PASS' if ok else 'FAIL', SEED, name, '| refused: ' + error[:170] if error else '| accepted ' + str(value)[:80])


# ---------------------------------------------------------------- order over the line
b10, rank = ref(REC / 'B10.json'), ref(REC / 'RANK.json')
bdoc, near, cause = load(b10['path']), load(NEAR), load(CAUSE)
assert bdoc['binding']['seed'] == SEED and near['cause_sha256'] and near['labels_read'] is False
order_inv = new(OUT / 'ORDER_INVESTIGATION.json', dict(
    schema='cl1332-order-investigation-v1', b10_sha256=b10['sha256'], status='complete' if near['status'] == 'pass' else 'open', cause_resolved=near['status'] == 'pass', rules=near['rules'], seed=SEED,
    checkpoint_sha256=bdoc['binding']['checkpoint_sha256'], judgement_sha256=file_sha(NEAR), geometry_sha256=near['geometry_sha256'], forward_sha256=near['forward_sha256'], cause_sha256=near['cause_sha256'],
    facts=near['facts'], cause='equal distances among map polylines at the seventh nearest neighbour are broken by input order; with the original neighbours put back the difference goes away', labels_read=False))
order_owner = dict(owner='', decision='', b10_sha256=b10['sha256'], investigation_sha256=order_inv['sha256'])
json_new(OUT / 'ORDER_OWNER_UNSIGNED.json', order_owner)
order_ruling = dict(schema='cl1332-order-disposition-v1', b10_sha256=b10['sha256'], decision='', reviewer='', owner='', rationale='', investigation=order_inv, owner_disposition=ref(OUT / 'ORDER_OWNER_UNSIGNED.json'))
json_new(OUT / 'ORDER_RULING_UNSIGNED.json', order_ruling)

# ---------------------------------------------------------------- packing over the line
pack = ref(PACK / 'RECEIPT.json')
pdoc, judge = load(pack['path']), PJUDGE.read_text(encoding='utf-8')
rules = re.findall(r'^(PASS|FAIL) (F[1-5])', judge, re.M)
verdict = [x for x in judge.splitlines() if x.startswith('VERDICT')]
assert pdoc['formal_sha256'] == ISHA and [r[1] for r in rules] == ['F1', 'F2', 'F3', 'F4', 'F5'] and len(verdict) == 1, (rules, verdict)
good = all(r[0] == 'PASS' for r in rules) and 'cause established' in verdict[0]
pack_inv = new(OUT / 'PACKING_INVESTIGATION.json', dict(status='complete' if good else 'open', cause_resolved=good, packing_sha256=pack['sha256'], seed=SEED, rules={k: v == 'PASS' for v, k in rules}, verdict=verdict[0],
               judgement_sha256=file_sha(PJUDGE), max_xy_mm=pdoc['max_xy_mm'], top1_flips=pdoc['top1_flips'], actions=pdoc['actions'], labels_read=False))
json_new(OUT / 'PACKING_OWNER_UNSIGNED.json', dict(owner='', comparison='', packing_sha256=pack['sha256'], investigation_sha256=pack_inv['sha256']))
pack_ruling = dict(schema='cl788-packing-disposition-v1', packing_sha256=pack['sha256'], formal_sha256=pdoc['formal_sha256'], certificate_sha256=pdoc['certificate_sha256'], differences_sha256=pdoc['differences_sha256'],
                   comparison='', reviewer='', owner='', rationale='', investigation=pack_inv, owner_disposition=ref(OUT / 'PACKING_OWNER_UNSIGNED.json'))
json_new(OUT / 'PACKING_RULING_UNSIGNED.json', pack_ruling)

# ---------------------------------------------------------------- the entry's gates.  "constructed" documents live only in OUT/trial and carry the word
T = OUT / 'trial'
T.mkdir()
WORD = 'constructed for the trial of the gate; no signature'


def order_case(name, inv=None, owner=None, ruling=None):
    d = T / ('order_' + name)
    d.mkdir()
    i = new(d / 'investigation.json', dict(load(order_inv['path']), constructed=WORD, **(inv or {})))
    o = new(d / 'owner.json', dict(dict(order_owner, owner='trial', decision='include', investigation_sha256=i['sha256'], constructed=WORD), **(owner or {})))
    return new(d / 'ruling.json', dict(dict(order_ruling, decision='include', reviewer='trial', owner='trial', rationale=WORD, investigation=i, owner_disposition=o, constructed=WORD), **(ruling or {})))


def pack_case(name, inv=None, owner=None, ruling=None):
    d = T / ('packing_' + name)
    d.mkdir()
    i = new(d / 'investigation.json', dict(load(pack_inv['path']), constructed=WORD, **(inv or {})))
    o = new(d / 'owner.json', dict(dict(owner='trial', comparison='include', packing_sha256=pack['sha256'], investigation_sha256=i['sha256'], constructed=WORD), **(owner or {})))
    return new(d / 'ruling.json', dict(dict(pack_ruling, comparison='include', reviewer='trial', owner='trial', rationale=WORD, investigation=i, owner_disposition=o, constructed=WORD), **(ruling or {})))


formal = PC.ledger_from(dict(path=str(INDEX), sha256=ISHA), 'formal') if MODE == 'entry' else None
entry = (lambda decision, b=b10: settled(b, load(b['path']), decision)) if MODE == 'gates' else lambda decision, b=b10: PC.check_preconditions(dict(split='matched', receipts=dict(RANK=rank, B10=b), **({'order_decision': decision} if decision else {})), formal, OUT, False)
signed = order_case('signed')
expect('P1 P4 order: real receipts, disposition filled in, ' + MODE, False, lambda: entry(signed) or 'entry preconditions hold')
expect('P2 order: no disposition', True, lambda: entry(None), 'needs the investigation and the owner disposition')
expect('P3 order: disposition as delivered, unsigned', True, lambda: entry(ref(OUT / 'ORDER_RULING_UNSIGNED.json')), 'ownership is incomplete')
other = ref(OTHER / 'B10.json')
expect('P1 order: receipt of the other seed', True, lambda: entry(order_case('other_receipt', ruling=dict(b10_sha256=other['sha256'])), other))
expect('P4 order: this disposition with the receipt of the other seed', True, lambda: settled(other, load(other['path']), signed), 'ruling identity')
expect('P5 order: investigation open', True, lambda: entry(order_case('open', inv=dict(status='open'))), 'does not resolve the cause')
expect('P5 order: cause not resolved', True, lambda: entry(order_case('unresolved', inv=dict(cause_resolved=False))), 'does not resolve the cause')
expect('P5 order: one rule failed', True, lambda: entry(order_case('rule', inv=dict(rules=dict(N1=True, N2=True, N3=False, N4=True)))), 'does not resolve the cause')
expect('P5 order: investigation digest', True, lambda: entry(order_case('digest', ruling=dict(investigation=dict(order_inv, sha256='0' * 64)))))
gate = lambda decision, p=pack, f=pdoc: access_gate(p['path'], p['sha256'], f['formal_sha256'], f['certificate_sha256'], decision)
psigned = pack_case('signed')
expect('P4 packing: real receipt, disposition filled in', False, lambda: gate(psigned)['comparison'])
expect('P2 packing: no disposition', True, lambda: gate(None), 'needs the reviewer record and owner disposition')
expect('P3 packing: disposition as delivered, unsigned', True, lambda: gate(ref(OUT / 'PACKING_RULING_UNSIGNED.json')), 'ownership is incomplete')
expect('P5 packing: cause not resolved', True, lambda: gate(pack_case('unresolved', inv=dict(cause_resolved=False))), 'requires a resolved cause')
expect('P5 packing: investigation open', True, lambda: gate(pack_case('open', inv=dict(status='open'))), 'do not bind this rule')
expect('P5 packing: investigation digest', True, lambda: gate(pack_case('digest', ruling=dict(investigation=dict(pack_inv, sha256='0' * 64)))))
expect('P4 packing: ruling of another comparison', True, lambda: gate(pack_case('other', ruling=dict(packing_sha256='1' * 64))), 'identity or ownership')
for p in sorted(OUT.glob('*.json')):
    print('FILE', SEED, file_sha(p), p.name)
print('ORDER_INVESTIGATION', SEED, json.dumps({k: load(order_inv['path'])[k] for k in ('status', 'cause_resolved', 'rules')}, sort_keys=True))
print('PACKING_INVESTIGATION', SEED, json.dumps({k: load(pack_inv['path'])[k] for k in ('status', 'cause_resolved', 'rules', 'max_xy_mm', 'top1_flips')}, sort_keys=True))
print('DISPOSITIONS', SEED, 'PASS' if all(results) else 'FAIL', '%d/%d' % (sum(results), len(results)))
