"""CL471 supplement 04: file:line for each cited statement, found by a unique snippet in the local copies (SHA-identical to 142)."""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent.parent
C = [
 ('D1 condition A is file existence', 'remote/formal_daemon.py', "a = os.path.exists(LZF + '/SHA256SUMS_LZF.txt')"),
 ('D2 prepare on A and B', 'remote/formal_daemon.py', "if a and b:"),
 ('D3 products are marker names', 'remote/formal_daemon.py', "ok = sorted(os.path.basename(p)[:-3]"),
 ('D4 only count of names', 'remote/formal_daemon.py', "assert len(prods) == 20, prods"),
 ('D5 first launch', 'remote/formal_daemon.py', "launch(s, seed, card, 1)"),
 ('D6 restart', 'remote/formal_daemon.py', "launch(s, info['seed'], info['card'], info['version'] + 1)"),
 ('D7 third seed', 'remote/formal_daemon.py', "launch(s, THIRD, info['card'], 1)"),
 ('D8 generator call', 'remote/formal_daemon.py', "'/tools/make_config.py', 'formal'"),
 ('D9 runs are detached', 'remote/formal_daemon.py', "start_new_session=True)"),
 ('R1 ok only after verify', 'remote/repack_daemon.sh', "if grep -q '^verify rc=0$' $f"),
 ('R2 sums at 20 markers', 'remote/repack_daemon.sh', '[ "$n" -ge 20 ]'),
 ('F1 h_count from the data itself', 'remote/make_frozen.py', "'h_count': len(keys)"),
 ('E1 roots: nonempty list', 'entry/entry_config.py', "if not isinstance(v, list) or not v:"),
 ('E2 h_count: positive int', 'entry/entry_config.py', "if not _pos_int(row['h_count']):"),
 ('E3 total from the config', 'entry/entry_samples.py', "expected_total = sum(r['h_count'] for r in roots)"),
 ('E4 trace expectation from the config', 'entry/train_entry.py', "expected = [r['h_count'] for r in values['train_roots']]"),
 ('G1 epochs literal', 'remote/make_config.py', "'max_epochs': 150, 'remove_outliers'"),
 ('G2 batch literal', 'remote/make_config.py', "'train_batch_size': 128,"),
 ('G3 devices literal', 'remote/make_config.py', "'devices': [0], 'strategy'"),
 ('M1 fixed epochs', 'entry/entry_config.py', "FIXED_MAX_EPOCHS = 150"),
 ('M2 field check', 'entry/entry_config.py', "_fixed(FIXED_MAX_EPOCHS), ALL),"),
 ('M3 resolved check', 'entry/train_entry.py', "if cfg.method.max_epochs != entry_config.FIXED_MAX_EPOCHS:"),
 ('M4 formal check', 'entry/train_entry.py', "if short_flow or max_epochs != entry_config.FIXED_MAX_EPOCHS:"),
 ('B1 batch field', 'entry/entry_config.py', "'train_batch_size': (PENDING"),
 ('B2 batch: positive int', 'entry/entry_config.py', "_typed(_pos_int, 'must be a positive int'), ALL),"),
 ('B3 batch checked in segment only', 'entry/entry_config.py', "if values.get('train_batch_size') not in"),
 ('B4 application row fields', 'entry/entry_ledger.py', "FORMAL_ROW_FIELDS = "),
]
for tag, f, s in C:
    L = (H / f).read_text(encoding='utf-8').split('\n')
    n = [i + 1 for i, l in enumerate(L) if s in l]
    print('%-40s %s:%s  %s' % (tag, f, ','.join(map(str, n)), L[n[0] - 1].strip()[:110] if n else 'NOT FOUND'))
w = (H / 'remote/watch_launch.sh').read_text(encoding='utf-8')
print('watcher reads disk space (df):', bool(re.search(r'\bdf\b', w)), '; mentions /home:', [l[:90] for l in w.split('\n') if 'df ' in l])
roots = json.load(open(H / 'ref241/configs/formal-s20261007-v1.json', encoding='utf-8'))['fields']['train_roots']['value']
print('AutoBot reference: roots', len(roots), 'total', sum(r['h_count'] for r in roots))
print('AutoBot per batch', {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in roots})
