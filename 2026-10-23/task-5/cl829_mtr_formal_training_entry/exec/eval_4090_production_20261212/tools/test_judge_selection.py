"""Judge on constructed documents: one that meets all criteria and the five single-field violations.  usage: python -B test_judge_selection.py TMPDIR"""
import json
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
t = Path(sys.argv[1])
t.mkdir(parents=True, exist_ok=True)
row = lambda **k: dict({'window': 'w', 'row': 0, 'listed_over': False, 'A_is_stored_formal': True, 'B_is_stored_certificate': True, 'AB_mm': 0.03, 'CA_mm': 0.03, 'DB_mm': 0.03,
                        'swapped_layer_query': [], 'n_swapped': 0, 'first_layer': None, 'margin_at_swaps_m': [], 'AB_worst_query': 1}, **k)
doc = {'actions': [row(), row(listed_over=True, AB_mm=5.0, swapped_layer_query=[[2, 7]], n_swapped=1, first_layer=2, margin_at_swaps_m=[1e-6]), row(swapped_layer_query=[[5, 3]], n_swapped=1, first_layer=5, margin_at_swaps_m=[2e-6])]}
(t / 'good.json').write_text(json.dumps(doc))
g = subprocess.run([sys.executable, '-B', str(H / 'judge_selection.py'), str(t / 'good.json'), '--selftest'], capture_output=True, text=True)
print(g.stdout, g.stderr)
doc['actions'][2]['DB_mm'] = 0.3
(t / 'bad.json').write_text(json.dumps(doc))
b = subprocess.run([sys.executable, '-B', str(H / 'judge_selection.py'), str(t / 'bad.json')], capture_output=True, text=True)
ok = g.returncode == 0 and 'SELFTEST 5/5' in g.stdout and b.returncode == 1 and 'cause NOT established' in b.stdout
print('JUDGE_TEST', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
