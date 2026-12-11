"""Check the prepared terminal reader against the completed rehearsal counts."""

import ast
from collections import Counter
import csv
import json
from pathlib import Path


RECORDS = Path(__file__).resolve().parent
READER = RECORDS / 'read_cl807_s3_cpu_terminal_142.sh'
WAVE = RECORDS / 'package_r4_a01/WAVE.json'
RATES = RECORDS.parents[1] / 'cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv'


def check(name, actual, expected):
    print(f'{name}: observed={actual!r} expected={expected!r}')
    if actual != expected:
        raise ValueError(f'disagrees with saved rehearsal counts: {name}')


shell = READER.read_text(encoding='utf-8')
source = shell.split("<<'CL807_PY'\n", 1)[1].rsplit('\nCL807_PY', 1)[0]
tree = ast.parse(source)
arith = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'expectations')
namespace = {'Counter': Counter, 'METHODS': {'N1': 4, 'N1b': 4, 'N2': 2}}
exec(compile(ast.Module(body=[arith], type_ignores=[]), str(READER), 'exec'), namespace)
with RATES.open(encoding='utf-8', newline='') as file:
    plan = {
        (r['window_id'], r['experiment'], int(r['amplitude_index'])):
        (int(r['inputs']), int(r['rank_violations'])) for r in csv.DictReader(file)
    }
windows = json.loads(WAVE.read_bytes())['windows']
measured = {}
with (RECORDS / 'CL807_CPU_RECEIPTS_142_RAW.txt').open(encoding='utf-8-sig') as file:
    for row in file:
        if row.startswith('CL807_CPU_REHEARSAL_GATE '):
            data = json.loads(row.partition(' ')[2])
            measured[data['gate']] = data['evidence']
result = namespace['expectations'](plan, windows)
check('P two-version count', result['P_rows'], measured['P']['P_rows_two_versions'])
check('zero rows', result['zero_rows'], measured['ZERO_RS']['zero_equal_rows'])
check('zero batches', result['zero_batches'], measured['ZERO_RS']['zero_equal_batches'])
check('T positive rows', result['positive_rows'], measured['T']['checked_positive_rows'])
check('T reordered rows', result['reordered'], measured['T']['reordered'])
check('K roundtrip rows', result['positive_rows'], measured['K']['rows'])
check('K batches', result['K_batches'], measured['K']['batches'])
check('K terminal batch rows', result['K_tail'], measured['K']['tail'])
check('pseudo actions', result['pseudo'], measured['PSEUDO']['inputs'])
print('CL807_S3_TERMINAL_MATH verified=9 reference=rehearsal_receipts')
