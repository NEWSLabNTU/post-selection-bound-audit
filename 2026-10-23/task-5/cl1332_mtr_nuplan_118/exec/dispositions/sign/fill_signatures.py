# -*- coding: utf-8 -*-
"""Fill the signature fields of the two dispositions of one seed from the signing record, then ask the two gates.  Label-free, no scoring.
usage: fill_signatures.py SEED BUNDLE BLANK_DIR B10 OTHER_B10 PACKING_RECEIPT OTHER_PACKING_RECEIPT RECORD RECORD_SHA WORDS WORDS_SHA JUDGEMENT JUDGEMENT_SHA OUT_DIR [--trial]"""
import json, sys
from pathlib import Path
trial = sys.argv[-1] == '--trial'
SEED, a = int(sys.argv[1]), sys.argv[2:15]
B, BLANK, B10, OB10, PACK, OPACK, REC, RSHA, WORDS, WSHA, JUD, JSHA, OUT = a
sys.path.insert(0, B)
from order_gate import settled                               # noqa: E402
from packing_gate import access_gate                         # noqa: E402
from wfledger.storage import file_sha, json_new              # noqa: E402
load = lambda p: json.loads(Path(p).read_bytes())
ref = lambda p: dict(path=str(p), sha256=file_sha(p))
SIGN = {'owner', 'decision', 'comparison', 'reviewer', 'rationale', 'owner_disposition', 'signed', 'constructed'}


def stop(why):
    print('REFUSED', SEED, why); sys.exit(3)


for name, p, want in (('record', REC, RSHA), ('words', WORDS, WSHA), ('judgement', JUD, JSHA)):
    if file_sha(p) != want: stop('digest of the %s' % name)
rec, words, jud = (Path(p).read_text(encoding='utf-8') for p in (REC, WORDS, JUD))
said = [x[2:].strip() for x in jud.splitlines() if x.startswith('> ')]
one, two = [x for x in said if '打乱次序核对超过 1 毫米线' in x], [x for x in said if '全量比较有超过 1 毫米的差' in x]
if len(one) != 1 or len(two) != 1: stop('the two sentences in the judgement')
if '句一，句二我签' not in words: stop('the words do not sign the two sentences')
if WSHA not in rec or JSHA not in rec: stop('the record does not name the words and the judgement by digest')
blank = {k: load(Path(BLANK) / (k + '_UNSIGNED.json')) for k in ('ORDER_OWNER', 'ORDER_RULING', 'PACKING_OWNER', 'PACKING_RULING')}
if any(d.get(k) for d in blank.values() for k in ('owner', 'decision', 'comparison', 'reviewer', 'rationale')): stop('a blank already carries a signature')
who = dict(owner='trial' if trial else '负责人', reviewer='trial' if trial else '主线总表（二）')
basis = dict(signed=dict(record=dict(path=REC, sha256=RSHA), words=dict(path=WORDS, sha256=WSHA), judgement=dict(path=JUD, sha256=JSHA)), **({'constructed': 'constructed for the trial of the filler; no signature'} if trial else {}))
O = Path(OUT); O.mkdir()
for kind, field, text in (('ORDER', 'decision', one[0]), ('PACKING', 'comparison', two[0])):
    o = dict(blank[kind + '_OWNER'], owner=who['owner'], **{field: 'include'}, **basis)
    json_new(O / (kind + '_OWNER_SIGNED.json'), o)
    r = dict(blank[kind + '_RULING'], reviewer=who['reviewer'], owner=who['owner'], rationale=text, owner_disposition=ref(O / (kind + '_OWNER_SIGNED.json')), **{field: 'include'}, **basis)
    json_new(O / (kind + '_RULING_SIGNED.json'), r)
bad = []


def check(name, ok, more=''):
    print('PASS' if ok else 'FAIL', SEED, name, more)
    if not ok: bad.append(name)


def refused(f):
    try: f()
    except Exception as e: return '%s: %s' % (type(e).__name__, str(e)[:90])
    return ''


for k, d in blank.items():
    s = load(O / (k + '_SIGNED.json'))
    check('S3 %s differs from the blank in the signature fields only' % k, {x for x in set(s) | set(d) if s.get(x) != d.get(x)} <= SIGN)
R, P = ref(O / 'ORDER_RULING_SIGNED.json'), ref(O / 'PACKING_RULING_SIGNED.json')
b, ob, p, op = ref(B10), ref(OB10), load(PACK), load(OPACK)
w = refused(lambda: settled(b, load(B10), R)); check('S4 the order gate takes it with the receipt of this seed', not w, w)
w = refused(lambda: settled(ob, load(OB10), R)); check('S4 the order gate refuses it with the receipt of the other seed', bool(w), w)
gate = lambda path, d: access_gate(path, file_sha(path), d['formal_sha256'], d['certificate_sha256'], P)
w = refused(lambda: gate(PACK, p)); check('S4 the packing gate takes it with the receipt of this seed', not w, w)
w = refused(lambda: gate(OPACK, op)); check('S4 the packing gate refuses it with the receipt of the other seed', bool(w), w)
check('S5 the reasons are the two sentences of the judgement', load(R['path'])['rationale'] == one[0] and load(P['path'])['rationale'] == two[0])
for f in sorted(O.glob('*.json')): print('FILE', SEED, file_sha(f), f.name)
print('SIGN', SEED, 'TRIAL' if trial else 'REAL', 'PASS' if not bad else 'FAIL')
sys.exit(bool(bad))
