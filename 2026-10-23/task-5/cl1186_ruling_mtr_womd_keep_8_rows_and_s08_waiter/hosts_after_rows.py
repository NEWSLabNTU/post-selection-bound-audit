"""CL1186: when 133 and 139 have no shared row left (that is when their next queue starts), by the model of the executor's plan_rows_r5.py, host by host.
The module text is executed unchanged with its own arguments; only its function end(n) is called again and the time of each host is printed. Extrapolation, no measurement.
Usage: python -B hosts_after_rows.py <plan_rows_r5.py>"""
import contextlib, hashlib, io, re, sys
from pathlib import Path

p = Path(sys.argv[1]).resolve(); raw = p.read_bytes(); print('SOURCE', hashlib.sha256(raw).hexdigest())
for a in (('660', '300', '182', '13:24'), ('600', '300', '182', '13:24'), ('660', '300', '150', '13:24'), ('600', '300', '150', '13:24')):
    g = {'__file__': str(p), '__name__': 'plan'}; sys.argv = [str(p), *a]; buf = io.StringIO()
    with contextlib.redirect_stdout(buf): exec(compile(raw.decode('utf-8'), str(p), 'exec'), g)
    for n in (8, 7, 0):
        end, last = g['end'](n); print(f'SPEED 133 {a[0]} 139 {a[1]} 241 {a[2]} | rows moved {n} | 133 free {g["hm"](last["133"])} | 139 free {g["hm"](last["139"])} | 241 {g["hm"](last["241"]) if "241" in last else "-"} | all {g["hm"](end)}')
zero = sum(sum(x) for x in g['SEG'].values()); print('ZERO passes of one seed', zero, '; hours at 205 per s', round(zero / 205 / 3600, 2))
