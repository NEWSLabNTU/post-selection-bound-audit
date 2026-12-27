"""test_ndp_job.py: one number per card for PROCS."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'test_ndp_job.py'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (
    ("    for k in (1, 3): C = make(f'procs{k}', procs=f'{k}\\n', done=(*CARDS, *ALL[:36])); go(C); case(f'10_{k}_at_once_per_card', {G0: k, G1: k}, most(C))\n",
     "    for k in (1, 3): C = make(f'procs{k}', procs=f'{k}\\n', done=(*CARDS, *ALL[:36])); go(C); case(f'10_{k}_at_once_per_card', {G0: k, G1: k}, most(C))\n    for i, k in ((1, 2), (2, 1), (1, 3)): C = make(f'procs{i}{k}', procs=f'{i} {k}\\n', done=(*CARDS, *ALL[:36])); rc, o = go(C); case(f'10b_{i}_on_card_0_and_{k}_on_card_1', ({G0: i, G1: k}, GOOD, True), (most(C), end(o), f'processes on card 0 {i} on card 1 {k}' in o))\n"),
    ("('odd_procs', dict(procs='8\\n'), (25, '-')),", "('odd_procs', dict(procs='8\\n'), (25, '-')), ('odd_second', dict(procs='1 8\\n'), (25, '-')), ('three_numbers', dict(procs='1 2 1\\n'), (25, '-')), ('two_digits', dict(procs='12\\n'), (25, '-')), ('empty_procs', dict(procs=''), (25, '-')),"),
): assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
