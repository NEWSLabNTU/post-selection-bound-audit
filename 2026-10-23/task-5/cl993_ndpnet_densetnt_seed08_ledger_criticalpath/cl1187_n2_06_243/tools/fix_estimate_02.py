"""estimate_02.py: the subset of four arms is scaled by rows from N1 like N2 is; before, 98.4 h at 34.69 forwards per s was mixed with the draw-weighted hours of N1."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'estimate_02.py'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (("sub = 98.4  # card hours of one process on 118 for the 0.1 m reading subset of one seed (estimate.py, CL1180)\n", "rows = 2 * 2996460 + 2 * 3150786  # the 0.1 m reading subset of one seed: N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m\n"), ("('subset_01m', sub)", "('subset_01m', total * rows / 2996460)"), ("out.append(f'SEED06 {name} hours", "out.append(f'SEED06 {name} one_process_118_hours {w:.1f} hours")):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
