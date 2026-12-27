"""RANK.json and B10.json in the form the scoring entry checks, bound to the ledger index.  Label-free; RANK must be a full pass; B10 keeps the status it was measured with, 'pass' or 'over_line'.
usage: python -B make_receipts_mtr.py BUNDLE_DIR FORMAL_INDEX_DIR FORMAL_INDEX_SHA RANK_RAW.json B10_DIR OUT_DIR"""
import ast
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

B, INDEX, ISHA, RAW, B10, OUT = (Path(x) if n != 2 else x for n, x in enumerate(sys.argv[1:7]))
sys.path.insert(0, str(B))
from wfledger.ledger import Ledger  # noqa: E402
from wfledger.storage import canonical, digest, json_new  # noqa: E402

ORDINAL_SOURCE = '2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d'


def need(c, m):
    if not c:
        raise SystemExit('REFUSED: ' + m)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


led = Ledger(INDEX, ISHA)
src = (B / 'cl807_forward.py').read_bytes()
need(digest(src) == ORDINAL_SOURCE, 'ordinal source')
fn, = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'window_ordinals']
ns = {}
exec(compile(ast.Module(body=[fn], type_ignores=[]), 'cl807_forward.py', 'exec'), ns)
ws = digest(canonical(list(ns['window_ordinals'](led.windows))))
rank, b10 = json.loads(RAW.read_text(encoding='utf-8')), json.loads((B10 / 'SUMMARY.json').read_text(encoding='utf-8'))
counts = dict(Counter(a['kind'] for w in led.windows for a in w['actions']))
m = led.header['model']
need(rank['status'] == 'pass' and rank['windows'] == rank['windows_total'] == len(led.windows) and rank['evidence'] == counts, 'RANK is not a full pass')
need(rank['ledger_jsonl_sha256'] == led.header['ledger_jsonl_sha256'] and rank['checkpoint_sha256'] == m['checkpoint_sha256'], 'RANK belongs to another ledger')
need(b10['status'] in ('pass', 'over_line') and b10['facts']['windows'] == 100 and b10['facts']['actions'] == 3200 and b10['checkpoint_sha256'] == m['checkpoint_sha256'], 'B10 is not a complete run of the registered support')
need(b10['detail_sha256'] == sha(B10 / 'DETAIL.json') and rank['program_sha256'] == b10['program_sha256'], 'evidence files or programs differ')
binding = dict(seed=m['seed'], checkpoint_sha256=m['checkpoint_sha256'], formal_sha256=ISHA, cache_sha256=led.header['cache_sha256'], input_window_set_sha256=ws, code_sha256=rank['program_sha256'])
OUT.mkdir()
json_new(OUT / 'RANK.json', dict(gate='RANK', status='pass', scope='production', window_set_sha256=ws, binding=binding, evidence=counts, raw_sha256=sha(RAW)))
json_new(OUT / 'B10.json', dict(gate='B10', status=b10['status'], scope='production', window_set_sha256=ws, binding=binding,
         evidence=dict(informative=b10['facts']['informative'], order_sha256=b10['orders_sha256'], raw_sha256=b10['detail_sha256'])))
print('RECEIPTS', m['seed'], 'RANK', sha(OUT / 'RANK.json'), 'B10', sha(OUT / 'B10.json'), 'windows', ws)
