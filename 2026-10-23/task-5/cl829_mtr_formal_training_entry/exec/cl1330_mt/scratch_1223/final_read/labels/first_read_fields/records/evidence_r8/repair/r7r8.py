"""Same made-up seed through staged_r7 and staged_r8: every record's bytes, receipts, order of sink calls, stream reads.
Usage: r7r8.py <good|bad> <modes or -> <refuse: comma list or -> <C: yes|no|broken>"""
import sys, time
from pathlib import Path
import made38 as d
import staged_r7, staged_r8
good, modes, refuse, C = sys.argv[1] == 'good', [x for x in sys.argv[2].split(',') if x != '-'], [x for x in sys.argv[3].split(',') if x != '-'], sys.argv[4]
if modes: d.window, d.certificate, d.seed_inputs = d.change(modes)
base = Path(__file__).resolve().parent / 'runs' / ('r7r8_%s_%d' % ('_'.join(a.replace(',', '+') for a in sys.argv[1:]), int(time.time())))
got = []
for s in (staged_r7, staged_r8):
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, c, order, binding = d.seed_inputs(d.SEEDS[0], 6, good, reads)
    if C == 'broken': c.stream = d.broken(c.stream)
    box = d.Folder(base / s.__name__, refuse)
    z = s.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, None if C == 'no' else c, order, box, binding)
    got.append((z.receipts, z.unrecorded, z.failure, box.log, reads, s.unfinished(z), z.held is not None, s.handed(z),
                {p.name: d.H(p.read_bytes()) for p in (base / s.__name__).iterdir()}))
print(sys.argv[1:], 'identical in receipts, faults, order of the sink calls, reads, open list, held, handed, bytes:', [a == b for a, b in zip(*got)], '| open', got[1][5], '| files', len(got[1][8]))
