"""Early-seal property tests (research 11, 2026-12-23, PC only, invented data; plan supplement rows S1-S6).
usage: test_seal36_01.py <r11q out> <r12q out> <r12q result json> <mode: good | fault> <scratch folder, must not exist>
good:
  S1 every seed sealed before its policy training: seal_log 'sealed' for the three seeds, seal_called the three seeds,
     early_seal/<seed>/ holds actions.jsonl, components.npz, seed.json, SEAL.json and compare.json; SEAL.json's digests
     are the files' digests; compare.json ok for the three seeds; seed.json of the seal has no 'controls'.
  S2 seal + controls == final, checked here independently of seal36.compare: actions.jsonl and components.npz byte
     for byte; seed.json dict: final == seal + {'controls'}.
  S3 single-field violations on scratch copies of one seed's seal, each must make seal36.compare fail: one seed.json
     key dropped (for every key in turn), one key's value changed, 'controls' added to the seal, one actions.jsonl
     line dropped, one byte of components.npz changed.
  S5 no truth coordinates, no per-frame errors: seal36.clean is True on every seal item; and False on a copy of a row
     with an added list of 30 numbers, on one with 30 number pairs, on one with a key 'gt', and on an array (30, 2).
  S6 with and without the seal: every file of the r12q output outside early_seal/ is byte-identical to the r11q output,
     and the file sets are equal.
fault:
  S4 seal_log holds the injected failure for the three seeds, no early_seal/<seed>/ folder holds seed.json, and S6.
  S7 (seal37, 2026-12-24; the r07 cause on 241): a seal row with 30 integer ids in 'slots' or in 'outside' passes
     seal37.clean_row and is refused by seal36's whole-row clean (the r07 refusal, reproduced); 'slots' with 30
     floats, with 30 pairs, or with one float among ints, a 30-number list in another row field, and a key 'gt' are
     refused by clean_row; numpy integer ids pass.
Version for seal37 (test_seal37_01.py, made by mk_test_seal37.py from test_seal36_01.py): rows S1-S6 unchanged on
seal37 and the r13q walk; S7 added.
Prints names and counts only.  RESULT: PASS or FAIL."""
import hashlib, json, shutil, sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'entry36'))
import seal36
sys.path.insert(0, str(HERE / 'entry37'))
import seal37
assert Path(seal37.__file__).resolve().parent == HERE / 'entry37' and Path(seal36.__file__).resolve().parent == HERE / 'entry36'

a, b, result_path, mode, scratch = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5])
assert mode in ('good', 'fault') and not scratch.exists()
SEEDS = ('20261006', '20261007', '20261008')
res = json.loads(result_path.read_bytes())
fails = []


def check(ok, name):
    print(name, 'ok' if ok else 'FAIL')
    if not ok:
        fails.append(name)


sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
fa = {p.relative_to(a).as_posix(): p for p in a.rglob('*') if p.is_file()}
fb = {p.relative_to(b).as_posix(): p for p in b.rglob('*') if p.is_file() and not p.relative_to(b).as_posix().startswith('early_seal/')}
check(set(fa) == set(fb) and all(fa[k].read_bytes() == fb[k].read_bytes() for k in fa),
      'S6 outside early_seal byte-identical to the run without the seal (%d files)' % len(fa))
log = res.get('seal_log', [])
if mode == 'fault':
    bad = [x for x in log if 'RuntimeError' in x[1] and 'injected seal failure' in x[2]]
    check(sorted(x[0] for x in bad) == list(SEEDS), 'S4 injected failure logged for the three seeds')
    check(not any((b / 'early_seal' / s / 'seed.json').exists() for s in SEEDS), 'S4 no seal written')
    check(res.get('result') == 'PASS', 'S4 the walk ended and the joint was accepted')
else:
    check(sorted(x[0] for x in log if x[1] == 'sealed') == list(SEEDS), 'S1 sealed for the three seeds')
    check(res.get('seal_called') == [int(s) for s in SEEDS], 'S1 seal ran inside policies.run for each seed')
    for s in SEEDS:
        f = b / 'early_seal' / s
        names = sorted(p.name for p in f.iterdir())
        seal = json.loads((f / 'SEAL.json').read_bytes())
        cmp_ = json.loads((f / 'compare.json').read_bytes())
        doc = json.loads((f / 'seed.json').read_bytes())
        check(names == ['SEAL.json', 'actions.jsonl', 'compare.json', 'components.npz', 'seed.json']
              and all(seal['files'][n] == sha(f / n) for n in ('actions.jsonl', 'components.npz', 'seed.json'))
              and cmp_['ok'] is True and 'controls' not in doc and seal['stage'] == 'before policy training',
              'S1 seed %s seal files, digests, compare.json ok, no controls' % s)
        fin = b / s
        same_bytes = all((f / n).read_bytes() == (fin / n).read_bytes() for n in ('actions.jsonl', 'components.npz'))
        final = json.loads((fin / 'seed.json').read_bytes())
        check(same_bytes and final == dict(doc, controls=final['controls']), 'S2 seed %s seal + controls == final' % s)
        rows = [json.loads(x) for x in (f / 'actions.jsonl').read_bytes().splitlines()]
        with np.load(f / 'components.npz', allow_pickle=False) as z:
            arrays = [z[k] for k in z.files]
        check(seal37.clean(rows) and seal37.clean(doc) and all(seal37.clean(x) for x in arrays),
              'S5 seed %s items hold no coordinates and no per-frame errors' % s)
    s = SEEDS[0]
    src, fin = b / 'early_seal' / s, b / s
    doc = json.loads((src / 'seed.json').read_bytes())
    n_case = n_caught = 0

    def case(name, edit):
        global n_case, n_caught
        n_case += 1
        d = scratch / ('c%02d' % n_case)
        shutil.copytree(src, d)
        edit(d)
        ok, why = seal37.compare(d, fin)
        n_caught += not ok
        if ok:
            print('  NOT CAUGHT', name)
    for k in sorted(doc):
        def drop(d, k=k):
            x = json.loads((d / 'seed.json').read_bytes()); del x[k]
            (d / 'seed.json').write_bytes(json.dumps(x).encode())
        case('drop ' + k, drop)

    def change(d):
        x = json.loads((d / 'seed.json').read_bytes()); x['checked'] = x['checked'] + 1
        (d / 'seed.json').write_bytes(json.dumps(x).encode())
    case('change checked', change)

    def add_controls(d):
        x = json.loads((d / 'seed.json').read_bytes()); x['controls'] = json.loads((fin / 'seed.json').read_bytes())['controls']
        (d / 'seed.json').write_bytes(json.dumps(x).encode())
    case('controls in the seal', add_controls)

    def drop_line(d):
        lines = (d / 'actions.jsonl').read_bytes().splitlines(keepends=True)
        (d / 'actions.jsonl').write_bytes(b''.join(lines[1:]))
    case('one row dropped', drop_line)

    def flip_byte(d):
        raw = bytearray((d / 'components.npz').read_bytes()); raw[len(raw) // 2] ^= 1
        (d / 'components.npz').write_bytes(bytes(raw))
    case('one npz byte', flip_byte)
    print('S3 cases %d, caught %d (keys in seed.json: %d)' % (n_case, n_caught, len(doc)))
    check(n_case == n_caught == len(doc) + 4, 'S3 every single-field violation caught')
    row = json.loads((src / 'actions.jsonl').read_bytes().splitlines()[0])
    bad1 = dict(row, extra=[0.1] * 30)
    bad2 = dict(row, extra=[[0.1, 0.2]] * 30)
    bad3 = dict(row, gt=1)
    check(seal37.clean(row) and not seal37.clean(bad1) and not seal37.clean(bad2) and not seal37.clean(bad3)
          and not seal37.clean(np.zeros((30, 2))), 'S5 clean refuses 30 numbers, 30 pairs, key gt, array (30, 2)')
    # S7: the r07 cause.  Rows of the seal written by this walk, with the id lists made 30 long.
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
    print('FAIL', f)
print('RESULT:', 'FAIL' if fails else 'PASS')
sys.exit(1 if fails else 0)
