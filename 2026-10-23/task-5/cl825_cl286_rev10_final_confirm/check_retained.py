from pathlib import Path
from check_inputs import TASK
folder = TASK / 'amendment04_revision10_cl822_small/local_F1/task/access_log_pending'
names = sorted(p.name for p in folder.glob('*/*.json'))
expected = [f'{n:06}.json' for n in range(47, 62)]
print('F1 retained transactions observed=', names, 'expected=', expected)
assert names == expected
print('RESULT: PASS')
