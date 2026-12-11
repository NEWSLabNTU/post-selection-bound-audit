"""CL1001 acceptance rows P1-runtime, P2, P3, P4 (read-only, run on 241 with the seed bundle on PYTHONPATH).
usage: python -B check_seed_241.py EXPECT.json EXPECT_SHA256 STAGE      STAGE in inputs | a1 | rehearsal
EXPECT (written on the PC from governing files): seed, root, formal_index, certificate_index, access_check, compare,
checkpoint, cache, a1_identities (S03_INPUTS 'a1', registered), a1_06_sha256, manifests {part: [[sha, name], ...]},
receipts_constructed (bool). Prints one line per check: CHECK <name> observed=<..> expected=<..> PASS|FAIL, and
'RESULT <stage> PASS|FAIL'. Writes nothing."""
import hashlib
import json
import sys
from pathlib import Path

exp_path, exp_sha, stage = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
raw = exp_path.read_bytes()
assert hashlib.sha256(raw).hexdigest() == exp_sha, 'expect file digest differs'
E = json.loads(raw)
root = Path(E['root'])
pair = root / 'pair_01'
run = pair / 'run'
ok = True


def fsha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(4 << 20), b''):
            h.update(b)
    return h.hexdigest()


def check(name, observed, expected):
    global ok
    good = observed == expected
    ok &= good
    print('CHECK', name, 'observed=' + json.dumps(observed)[:300], 'expected=' + json.dumps(expected)[:300], 'PASS' if good else 'FAIL', flush=True)


def read(p):
    return json.loads(Path(p).read_bytes())


def refusal(name, word):
    rec = read(run / f'refuse_{name}.launch.json') if (run / f'refuse_{name}.launch.json').exists() else read(root / E['production_a1_dir'] / f'refuse_{name}.launch.json')
    last = rec['stderr'].strip().splitlines()[-1] if rec['stderr'].strip() else ''
    base = Path(rec['request']['path']).parent
    check(f'mustfail_{name}_refused', [rec['rc'] != 0, word in last, (base / f'refuse_{name}.primary').exists()], [True, True, False])


if stage == 'inputs':
    from preconditions import ledger_from, window_set_sha256
    for part, dest in (('formal', root / 'ledgers'), ('certificate', pair), ('receipts', pair)):
        rows = E['manifests'].get(part)
        if rows is None:
            print('SKIP', part, 'manifest not given')
            continue
        bad = [n for s, n in rows if not (dest / n).is_file() or fsha(dest / n) != s]
        check(f'{part}_files_verified_at_receiver', [len(rows), bad], [len(rows), []])
    check('formal_index', fsha(root / 'ledgers/formal/INDEX.json'), E['formal_index'])
    check('certificate_index', fsha(pair / 'ledger/INDEX.json'), E['certificate_index'])
    check('access_check', fsha(pair / 'access_check.json'), E['access_check'])
    check('compare_receipt', fsha(pair / 'compare/RECEIPT.json'), E['compare'])
    formal = ledger_from(dict(path=str(root / 'ledgers/formal'), sha256=E['formal_index']), 'formal')
    check('formal_header_checkpoint', formal.header['model']['checkpoint_sha256'], E['checkpoint'])
    check('formal_header_cache', formal.header['cache_sha256'], E['cache'])
    disp = read(pair / 'access_check.json')
    check('disposition', [disp.get('status'), disp.get('comparison')], ['settled', 'include'])
    if not E['receipts_constructed']:
        ws = window_set_sha256(formal)
        for gate in ('RANK', 'B10'):
            d = read(pair / f'production_{gate}.json')
            b = d['binding']
            check(f'{gate}_fields', [d['gate'], d['status'], d['scope'], d['window_set_sha256'], b['seed'], b['checkpoint_sha256'],
                                     b['formal_sha256'], b['cache_sha256'], b['input_window_set_sha256'], 'constructed' in d],
                  [gate, 'pass', 'production', ws, E['seed'], E['checkpoint'], E['formal_index'], E['cache'], ws, False])
elif stage == 'a1':
    d = root / E['production_a1_dir']
    a1 = read(d / 'A1.primary/A1.json')
    check('production_a1_identities', a1['identities_sha256'], E['a1_identities'])
    print('INFO production A1 sha256', fsha(d / 'A1.primary/A1.json'), '06 production A1', E['a1_06_sha256'],
          'equal' if fsha(d / 'A1.primary/A1.json') == E['a1_06_sha256'] else 'DIFFERENT')
    check('production_a1_no_h5_access_file', (d / 'A1.primary/ACCESS.json').exists(), False)
    refusal('06_formal', 'production requires the registered')
elif stage == 'rehearsal':
    base = read(run / 'base.json')
    check('fixture_a1_equals_production', base['a1']['sha256'], fsha(root / E['production_a1_dir'] / 'A1.primary/A1.json'))
    f3 = read(run / 'F3.primary/F3.json')
    check('f3_passed_synthetic', [f3['passed'], f3['split'], f3['formal_sha256'], f3['identities_sha256']], [True, 'synthetic', E['formal_index'], E['a1_identities']])
    check('f3_primary_equals_backup', fsha(run / 'F3.primary/F3.json'), fsha(run / 'F3.backup/F3.json'))
    sp, sb = run / 'score.primary', run / 'score.backup'
    order = [json.loads(l)['stage'] for l in (sp / 'ORDER.jsonl').read_text().splitlines()]
    check('order', order, ['formal_committed', 'formal_radii_completed', 'certificate_committed', 'certificate_f3_committed'])
    check('no_failure_files', sorted(p.name for p in sp.glob('*FAILURE*.json')), [])
    counts = read(sp / 'READ_COUNTS.json')
    check('read_counts', [counts['count'], len(set(counts['windows']))], [2915, 2915])
    for role, ledger_sha in (('formal', E['formal_index']), ('certificate', E['certificate_index'])):
        rec = read(sp / role / 'RECEIPT.json')
        check(f'{role}_receipt', [rec['status'], rec['ledger_sha256'], rec['actions_sha256'] == fsha(sp / role / 'ACTIONS.jsonl'),
                                  rec['windows_sha256'] == fsha(sp / role / 'WINDOWS.jsonl')], ['passed', ledger_sha, True, True])
        same = [fsha(sp / role / n) == fsha(sb / role / n) for n in ('RECEIPT.json', 'ACTIONS.jsonl', 'WINDOWS.jsonl')]
        check(f'{role}_primary_equals_backup', same, [True, True, True])
        wins = [json.loads(l) for l in (sp / role / 'WINDOWS.jsonl').read_text().splitlines()]
        check(f'{role}_window_coverage', [len(wins), len({w['window_id'] for w in wins}), sorted({w['window_id'] for w in wins}) == sorted(counts['windows'])], [2915, 2915, True])
        rad = read(sp / f'{role.upper()}_RADII_RECEIPT.json')
        check(f'{role}_radii', [rad['status'], rad['scoring_receipt_sha256'], rad.get('ledger_sha256')], ['passed', fsha(sp / role / 'RECEIPT.json'), ledger_sha])
        print('INFO', role, 'receipt sha256', fsha(sp / role / 'RECEIPT.json'), 'radii receipt sha256', fsha(sp / f'{role.upper()}_RADII_RECEIPT.json'))
    acc = read(sp / 'ACCESS.json')
    check('synthetic_access', [acc['opened'], acc['usable'], acc['purpose']], [True, True, 'scoring'])
    cf3 = read(sp / 'CERTIFICATE_F3.json')
    print('INFO certificate F3 (synthetic, descriptive)', json.dumps(cf3['comparisons']))
    print('INFO formal F3 (synthetic)', json.dumps(f3['comparisons']))
    for name, word in (('rank06_with_this_formal', 'RANK'), ('f3_passed_false', 'F3 pass'), ('certificate_of_seed06', 'packing')):
        refusal(name, word)
print('RESULT', stage, 'PASS' if ok else 'FAIL')
