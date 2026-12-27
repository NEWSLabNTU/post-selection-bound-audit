"""CL1091: one row per ledger with full digests, taken from the saved receipts and the raw records. Usage: python -B make_table.py <out tsv>"""
import hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; REC = H.parent / 'n0_entry/records'
rows = [['seed', 'host', 'ledger_path', 'ledger_bytes', 'ledger_mtime', 'ledger_sha256', 'hash_started', 'hash_ended', 'receipt_sha256', 'receipt_bytes', 'receipt_copy_on_pc', 'rows', 'checkpoint_sha256', 'adapter_sha256']]
for s in ('20261006', '20261007', '20261008'):
    t = (REC / f'cl1091_sha133_{s}_01.txt').read_text(encoding='utf-8'); g = lambda rx: re.findall(rx, t, re.M)[0]
    b = (H / f'receipts/receipt_{s}.json').read_bytes(); r = json.loads(b); digest, path = g(r'^SHA (\S+)  (\S+)$'); size, day, clock, zone = g(r'^AFTER (\d+) (\S+) (\S+) (\S+) ')
    assert digest == r['prediction_sha256'] and int(size) == r['sqlite_bytes']
    rows.append([s, '133', path, size, f'{day}T{clock}{zone}', digest, g(r'^NOW (\S+) '), g(r'^END (\S+)$'), hashlib.sha256(b).hexdigest(), str(len(b)),
                 f'receipts_cl1091/receipts/receipt_{s}.json', str(r['predictions']), r['checkpoint_sha256'], r['adapter_sha256']])
with Path(sys.argv[1]).open('xb') as f: f.write(('\n'.join('\t'.join(x) for x in rows) + '\n').encode())
print('\n'.join('\t'.join(x) for x in rows))
