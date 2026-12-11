"""Read the existing CL135 fixed-permutation diagnostics without running a predictor."""

import json
from hashlib import sha256
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
CL135 = 'cl135_seed2_formal_labelfree/'
RECORD = CL135 + 'results/s4_invariants.json'
WINDOWS = CL135 + 'THROUGHPUT_7bT_WINDOWS.txt'
REQUEST = CL135 + 's4.sh'
CKPT = 'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'


def check(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(label)


def read(path, expected):
    raw = (ROOT / path).read_bytes()
    check(path + ' SHA-256', sha256(raw).hexdigest(), expected)
    return raw


def main():
    raw = read(RECORD, '95482a7bfe24e9ad72394c6efb11aaaeb5ed65c0545dc7be82cf1458fabf983e')
    windows = read(WINDOWS, 'cc7d9d5d92180c753437182d5f1b7a50d487d17f9de88b421e8d4b2b694217de')
    request = read(REQUEST, 'd5f0f820d1cfcfd8e6fec298f88f163ad0b6ae50f628d80d2720878552296e63')
    data = json.loads(raw)
    checkpoint = data['model']
    check('checkpoint and completed epoch', (checkpoint['checkpoint_sha256'], checkpoint['epoch_completed']), (CKPT, 100))
    check('checkpoint is the one requested by CL135 step 4',
          bool(re.search(rb'(?m)^CK=\$C/ckpt/epoch=100-b32f9d9371c094e85\.ckpt; CS=' + CKPT.encode() + rb'\r?$', request)), True)
    fixed = data['permutation']
    ids = [line.strip() for line in windows.decode('utf-8').splitlines() if line.strip()]
    check('exact 100 CL135 7b-T native windows', (len(fixed), len(set(ids)), set(fixed) == set(ids)), (100, 100, True))
    check('all permutation interventions applicable', sum(row['applicable'] for row in fixed.values()), 100)
    check('four permutations per window', {len(row['results']) for row in fixed.values()}, {4})
    check('historical permutation seed', {row['seed'] for row in fixed.values()}, {20261111})
    orders = {tuple(tuple(record['perm']) for record in row['results']) for row in fixed.values()}
    check('same four fixed permutations in all windows', len(orders), 1)
    order, = orders
    check('first order reverses non-target slots', order[0], (0, *range(14, 0, -1)))
    check('target kept in slot zero and all input slots present', all(
        arr[0] == 0 and sorted(arr) == list(range(15)) for arr in order), True)
    flattened = [(wid, i + 1, rec) for wid, row in fixed.items() for i, rec in enumerate(row['results'])]
    check('interventions and changed Top-1', (len(flattened), sum(not rec['top1_same'] for _, _, rec in flattened)),
          (400, 0))
    worst_wid, worst_index, worst = max(flattened, key=lambda item: item[2]['max_xy_m'])
    check('max difference rounded to the CL135 report precision', round(worst['max_xy_m'], 7), 2.29e-5)
    lines = raw.decode('utf-8').splitlines()
    row_spans = {name: i for i, line in enumerate(lines, 1) for name in
                 ('model', 'checkpoint_path', 'checkpoint_sha256', 'permutation', 'summary', 'windows')
                 if line.startswith((' ' * (2 if name.startswith('checkpoint') else 1)) + '\"' + name + '\":')}
    start, end = row_spans['permutation'], row_spans['summary']
    worst_line = next(i for i in range(start + 1, end) if f'"max_xy_m": {worst["max_xy_m"]}' in lines[i-1])
    print('S07_CL135_FIXED_PERMUTATION', json.dumps(dict(file=RECORD, lines=row_spans, max_xy_line=worst_line,
          checkpoint=checkpoint['checkpoint_path'], checkpoint_sha256=checkpoint['checkpoint_sha256'],
          windows=100, permutations=400, top1_changes=0, max_xy_m=worst['max_xy_m'], max_window=worst_wid,
          permutation_number=worst_index), sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
