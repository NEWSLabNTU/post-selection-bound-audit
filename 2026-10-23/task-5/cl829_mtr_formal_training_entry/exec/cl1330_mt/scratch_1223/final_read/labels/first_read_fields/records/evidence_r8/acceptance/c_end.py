"""The C stream fails at its very end: every window of the C journal is written, but it is never sealed, so no C_product and no
C_profile exist and staged_r8 has nothing left to finish. Usage: c_end.py <order|seal> . 25 windows, good gate, through staged_r8.seed_stage."""
import sys, json
from pathlib import Path
sys.path.insert(0, r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import made35 as d
import staged_r8 as staged, check_records38 as K
mode = sys.argv[1]; folder = Path(__file__).resolve().parent / ('cend_' + mode)
view, cert, order, binding = d.seed_inputs(d.SEEDS[0], 6, True, {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}, 'raw')
class Box(d.Folder):
    def begin_exclusive(self, seed, arm):
        o = super().begin_exclusive(seed, arm)
        if arm == 'C' and mode == 'seal':
            def no(token): raise OSError('made-up: the store does not confirm the digest')
            o.seal_and_verify = no
        return o
if mode == 'order':
    import itertools
    order = itertools.chain(order, [('one more', [], None)])
box = Box(folder)
z = staged.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, cert, order, box, binding)
print(mode, '| C failure', z.failure, '| receipts', sorted(z.receipts), '| unfinished', staged.unfinished(z), '| held', z.held is not None)
print('files', sorted(p.name for p in folder.iterdir()))
print('check_records38', K.verdict(folder)[:4])
