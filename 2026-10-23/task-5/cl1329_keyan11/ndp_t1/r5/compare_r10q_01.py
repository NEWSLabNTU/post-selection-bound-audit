"""Compare a walk r10q output folder with the r8q output (research 11, 2026-12-23, PC only; plan rows W1, W2, W6).
usage: compare_r10q_01.py <r8q out folder> <r10q out folder> <mode: values | missing>
W1: same file set; every file byte-identical except <seed>/actions.jsonl and <seed>/seed.json; each actions.jsonl
    line equal to the r8q line after the four win35 fields are removed from its F0-29 dict and the row is encoded again
    with the reader's encode; seed.json equal as a dict except 'rows', and its 'rows' the digest of its own actions.jsonl.
W2: every row's F0-29 dict holds exactly the four fields; F0-36-weight6 holds none; mode 'values': the four values are
    numbers (float, or the strings inf/-inf/nan) exactly on the rows with a replacement menu and None elsewhere; mode
    'missing': all four None on every row.
W6: no file other than actions.jsonl contains any of the four field names.
Prints counts and names only, never a value.  RESULT: PASS or FAIL."""
import hashlib, json, sys
from pathlib import Path

FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')
a, b, mode = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
assert mode in ('values', 'missing')


def enc(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode('utf8')


fa = {p.relative_to(a).as_posix(): p for p in a.rglob('*') if p.is_file()}
fb = {p.relative_to(b).as_posix(): p for p in b.rglob('*') if p.is_file()}
fails = []
if set(fa) != set(fb):
    fails.append('file sets differ: only a %s, only b %s' % (sorted(set(fa) - set(fb)), sorted(set(fb) - set(fa))))
special = {k for k in fa if k.endswith('/actions.jsonl') or k.endswith('/seed.json')}
same = [k for k in sorted(set(fa) & set(fb) - special) if fa[k].read_bytes() == fb[k].read_bytes()]
differ = [k for k in sorted(set(fa) & set(fb) - special) if fa[k].read_bytes() != fb[k].read_bytes()]
print('W1 plain files byte-identical: %d; differ: %s' % (len(same), differ))
if differ:
    fails.append('W1 bytes differ ' + str(differ))
rows_total = valued = 0
for k in sorted(special):
    if k.endswith('/actions.jsonl'):
        la = fa[k].read_bytes().splitlines()
        lb = fb[k].read_bytes().splitlines()
        if len(la) != len(lb):
            fails.append('W1 %s line count' % k)
            continue
        bad = w2 = 0
        for x, y in zip(la, lb):
            row = json.loads(y)
            v0, v1 = row['F0-29'], row['F0-36-weight6']
            if set(FIELDS) - set(v0) or set(FIELDS) & set(v1):
                w2 += 1
                continue
            vals = [v0.pop(f) for f in FIELDS]
            if enc(row) != x:
                bad += 1
            menu = len(row['outside']) >= 1
            ok_num = all(type(z) is float or z in ('inf', '-inf', 'nan') for z in vals)
            if mode == 'values':
                if (menu and not ok_num) or (not menu and any(z is not None for z in vals)):
                    w2 += 1
                valued += menu and ok_num
            elif any(z is not None for z in vals):
                w2 += 1
            rows_total += 1
        print('%s: rows %d, W1 lines not equal after removal %d, W2 rows failing %d' % (k, len(lb), bad, w2))
        if bad:
            fails.append('W1 ' + k)
        if w2:
            fails.append('W2 ' + k)
    else:
        da, db = json.loads(fa[k].read_bytes()), json.loads(fb[k].read_bytes())
        rows_digest = hashlib.sha256(fb[k].with_name('actions.jsonl').read_bytes()).hexdigest()
        ra, rb = da.pop('rows'), db.pop('rows')
        eq = da == db and rb == rows_digest
        print('%s: dict equal except rows %s; rows digest is its own actions.jsonl %s' % (k, da == db, rb == rows_digest))
        if not eq:
            fails.append('W1 ' + k)
print('W2 rows %d, rows with four numbers %d (mode %s)' % (rows_total, valued, mode))
leak = [k for k, p in fb.items() if not k.endswith('/actions.jsonl') and any(f.encode() in p.read_bytes() for f in FIELDS)]
print('W6 files other than actions.jsonl naming a field: %s' % leak)
if leak:
    fails.append('W6 ' + str(leak))
for f in fails:
    print('FAIL', f)
print('RESULT:', 'FAIL' if fails else 'PASS')
sys.exit(1 if fails else 0)
