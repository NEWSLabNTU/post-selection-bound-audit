"""Emit r5 and a focused diff without editing the bound r4 or r3 files."""
import difflib
from pathlib import Path

task = Path(__file__).resolve().parents[1]
code = task / 'code'
src = code / 'production_ledger_r3.py'
old = src.read_text(encoding='utf-8')
start = old.index('def write_packing(')
writer = old[start:]
before = """    check = json_verified(controls['path'], controls['sha256'])
    if check['status'] != 'pass' or check['cache_sha256'] != cache_sha or check['model'] != adapter.identity:
        raise ValueError('bound forward controls required for this model and cache')
    index = load_cache_index(cache, cache_sha)
"""
after = """    index = load_cache_index(cache, cache_sha)
    raw, _, permutation_hold = read_bound_controls(controls, cache_sha, adapter.identity, index['windows'])
"""
header = """                  controls_sha256=controls['sha256'])
"""
if writer.count(before) != 1 or writer.count(header) != 1:
    raise ValueError('unexpected writer control gate')
writer = writer.replace(before, after).replace(header, """                  controls_sha256=controls['sha256'], control_record_utf8=raw,
                  fixed_permutation_hold=permutation_hold)
""")
preamble = """\"\"\"Produce the original packing with the Supplement 03 control binding.\"\"\"
import os
from pathlib import Path
import shutil

from controls_r5 import read_bound_controls
from production_ledger_r3 import predict_window, verify_previous
from wfledger.history import K, SLOTS, load_cache_index, load_window
from wfledger.ledger import Ledger, PACKINGS, code_sha256
from wfledger.storage import file_sha, json_new, npz_new


"""
dest_ledger = code / 'production_ledger_r5.py'
with dest_ledger.open('x', encoding='utf-8', newline='\n') as f:
    f.write(preamble + writer)

original_cli = code / 'run_stage_b_r4.py'
source = original_cli.read_text(encoding='utf-8')
replacements = (
    ('from production_ledger_r3 import write_packing', 'from production_ledger_r5 import write_packing'),
    ('formal=142, certificate=142, compare=142, access_check=142)', 'formal=142, certificate=142, compare=142, access_check=142, i2=142)'),
    ("    elif op in ('model_check', 'formal', 'certificate'):", "    elif op in ('model_check', 'formal', 'certificate', 'i2'):"),
    ("""            model = gpu.measure(model)
            controls = request['controls']
""", """            controls = request['controls']
            if op == 'i2':
                from diagnostic_i2_r5 import diagnostic_rows
                diagnostic_rows(cache, cache_sha, model, controls, gpu, dest)
                return
            model = gpu.measure(model)
"""),
)
for before_cli, after_cli in replacements:
    if source.count(before_cli) != 1:
        raise ValueError('unexpected r4 dispatcher bytes')
    source = source.replace(before_cli, after_cli)
dest_cli = code / 'run_stage_b_r5.py'
with dest_cli.open('x', encoding='utf-8', newline='\n') as f:
    f.write(source)

def diff(a, b):
    return ''.join(difflib.unified_diff(
        a.read_text(encoding='utf-8').splitlines(keepends=True),
        b.read_text(encoding='utf-8').splitlines(keepends=True), fromfile=a.name, tofile=b.name))
with (task/'records/RUN_STAGE_B_R4_TO_R5.diff').open('x', encoding='utf-8', newline='\n') as f:
    f.write(diff(original_cli, dest_cli))
    f.write(diff(src, dest_ledger))
