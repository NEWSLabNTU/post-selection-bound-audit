"""The original seed program (orig/staged.py) on the same made-up seed, into a new scratch folder. Usage: c_original.py seed folder gate"""
import sys
from pathlib import Path
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path.insert(0, str(HERE))
import made35 as d
import staged
assert Path(staged.__file__).resolve() == (HERE / 'orig/staged.py').resolve(), staged.__file__
seed, folder, good = int(sys.argv[1]), Path(sys.argv[2]), sys.argv[3] == 'good'
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(seed, 6, good, reads, 'raw')
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(folder), binding)
print(staged.__file__, seed, 'gate', z.product.gate['pass'], z.receipts, 'C failure', z.failure, reads)
