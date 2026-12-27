"""Make ndp_t1/r5/test_seal37_01.py from test_seal36_01.py (research 11, 2026-12-24, PC only): the same rows S1-S6 on
seal37 and the r13q walk, plus S7 (the r07 cause on 241): a real-shaped seal row whose 'slots' or 'outside' holds 30
integer ids must pass seal37.clean_row and must be refused by seal36's whole-row clean (the r07 failure, reproduced);
the same fields holding 30 floats, 30 pairs or a float among ints, another field holding 30 numbers, and a key 'gt' must
be refused by clean_row; numpy integer ids must pass.  Each replacement must occur exactly once; written exclusively."""
import hashlib
from pathlib import Path

R5 = Path(__file__).resolve().parent
t = (R5 / 'test_seal36_01.py').read_bytes().decode('utf-8')
SHA36 = hashlib.sha256(t.encode()).hexdigest()


def rep(old, new):
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


rep('''Prints names and counts only.  RESULT: PASS or FAIL."""''', '''  S7 (seal37, 2026-12-24; the r07 cause on 241): a seal row with 30 integer ids in 'slots' or in 'outside' passes
     seal37.clean_row and is refused by seal36's whole-row clean (the r07 refusal, reproduced); 'slots' with 30
     floats, with 30 pairs, or with one float among ints, a 30-number list in another row field, and a key 'gt' are
     refused by clean_row; numpy integer ids pass.
Version for seal37 (test_seal37_01.py, made by mk_test_seal37.py from test_seal36_01.py): rows S1-S6 unchanged on
seal37 and the r13q walk; S7 added.
Prints names and counts only.  RESULT: PASS or FAIL."""''')
rep("""sys.path.insert(0, str(HERE / 'entry36'))
import seal36""", """sys.path.insert(0, str(HERE / 'entry36'))
import seal36
sys.path.insert(0, str(HERE / 'entry37'))
import seal37
assert Path(seal37.__file__).resolve().parent == HERE / 'entry37' and Path(seal36.__file__).resolve().parent == HERE / 'entry36'""")
for old in ("check(seal36.clean(rows) and seal36.clean(doc) and all(seal36.clean(x) for x in arrays),",
            "        ok, why = seal36.compare(d, fin)",
            "check(seal36.clean(row) and not seal36.clean(bad1) and not seal36.clean(bad2) and not seal36.clean(bad3)\n          and not seal36.clean(np.zeros((30, 2))),"):
    rep(old, old.replace('seal36.', 'seal37.'))
rep("""for f in fails:
    print('FAIL', f)""", """    # S7: the r07 cause.  Rows of the seal written by this walk, with the id lists made 30 long.
    ids = list(range(1000, 1030))
    r_slots = dict(row, slots=ids)
    r_out = dict(row, outside=list(range(2000, 2030)))
    check(not seal36.clean([r_slots]) and not seal36.clean([r_out]),
          'S7 seal36 refuses a row with 30 integer ids in slots / in outside (the r07 refusal reproduced)')
    check(seal37.clean_row(r_slots) and seal37.clean_row(r_out) and seal37.clean_row(row)
          and seal37.clean_row(dict(row, slots=[np.int64(i) for i in ids])),
          'S7 seal37.clean_row passes 30 integer ids in slots / outside (int and numpy int)')
    worse = dict(slots_floats=dict(row, slots=[float(i) for i in ids]),
                 slots_pairs=dict(row, slots=[[0.1, 0.2]] * 30),
                 slots_one_float=dict(row, slots=ids[:29] + [0.5]),
                 outside_floats=dict(row, outside=[0.1] * 30),
                 other_field_30=dict(row, abstain=[0.1] * 30),
                 key_gt=dict(row, gt=1))
    caught = sorted(k for k, r in worse.items() if not seal37.clean_row(r))
    print('S7 refused by clean_row:', ', '.join(caught))
    check(caught == sorted(worse), 'S7 clean_row refuses floats, pairs, a float among ids, 30 numbers elsewhere, key gt')
    rows0 = [json.loads(x) for x in (src / 'actions.jsonl').read_bytes().splitlines()]
    check(len(rows0) > 0 and all(seal37.clean_row(r) for r in rows0), 'S7 every seal row of seed %s passes clean_row' % s)
for f in fails:
    print('FAIL', f)""")
assert '\r' not in t
with open(R5 / 'test_seal37_01.py', 'xb') as f:
    f.write(t.encode('utf-8'))
print('test_seal36_01', SHA36, 'test_seal37_01', hashlib.sha256(t.encode('utf-8')).hexdigest())
