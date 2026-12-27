"""check_dev_chain.py = the reference functions of check_apply_r4.py, cut out unchanged except for the two speed edits listed here, under a new driver for the development ledgers"""
import ast
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
src = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/tools/check_apply_r4.py').read_text(encoding='utf-8')
tree = ast.parse(src)
fn = {n.name: ast.get_source_segment(src, n) for n in tree.body if isinstance(n, ast.FunctionDef)}
ref = fn['reference']
for a, b in (("gain = [size_of(ebar) - size_of(Y[i] - Y[0] + ebar) for i in swaps]", "gain = size_of(ebar) - size_of(Y[swaps] - Y[0] + ebar)"),                               # one call for all rows
             ("            rec, stem = references[str(s)][policy], '%s_s%d' % (policy, s)\n            sd, state = final_arrays(stem + '_standardizer'), final_arrays(stem + '_weights')\n            pred = 100.0 * forward(state, standard(x[table].copy(), sd['mean'], sd['sd'], sd['mask'].astype(bool))).astype(np.float64)\n",
              "            rec, stem = references[str(s)][policy], '%s_s%d' % (policy, s)\n            if (stem, w) not in MEMO:                                       # the same for every handoff of a seed\n                sd, state = final_arrays(stem + '_standardizer'), final_arrays(stem + '_weights')\n                MEMO[stem, w] = 100.0 * forward(state, standard(x[table].copy(), sd['mean'], sd['sd'], sd['mask'].astype(bool))).astype(np.float64)\n            pred = MEMO[stem, w]\n")):
    assert ref.count(a) == 1, a[:80]
    ref = ref.replace(a, b)
final = fn['final_arrays'].replace("def final_arrays(stem):", "@lru_cache(None)\ndef final_arrays(stem):")
cut = '\n\n\n'.join([fn['parse_handoff'], fn['sigmoid'], fn['forward'], fn['standard'], final, fn['count_le'], ref, 'DIFFER = {}\n\n\n' + fn['compare'], fn['patched']])
out = (H / 'check_dev_head.py').read_text(encoding='utf-8') + '\n\n' + cut + '\n\n\n' + (H / 'check_dev_tail.py').read_text(encoding='utf-8')
compile(out, 'check_dev_chain.py', 'exec')
(H / 'check_dev_chain.py').write_bytes(out.encode('utf-8'))
print(hashlib.sha256(out.encode('utf-8')).hexdigest(), 'check_dev_chain.py')
