"""Create an r4 dispatcher with changes confined to the released GPU branch."""
from pathlib import Path
import difflib
import textwrap

code = Path(__file__).resolve().parent.parent / 'code'
old = code / 'run_stage_b_r3.py'
dst = code / 'run_stage_b_r4.py'
source = old.read_text(encoding='utf-8')
begin = source.index("    elif op in ('model_check', 'formal', 'certificate'):\n")
end = source.index("    elif op == 'compare':\n", begin)
branch = source[begin:end]
start_model = branch.index("        if op == 'certificate':\n")
original_compute = branch[start_model:]
change = """    elif op in ('model_check', 'formal', 'certificate'):
        from gpu_rehearsal_r4 import GPURehearsal
        if int(request['seed']) != 20261007:
            raise ValueError('this release permits GPU evaluation of seed 20261007')
        subset = json_verified(request['subset'], bindings['dev']['rehearsal_sha256'])
        fields = ('recording_id', 'anchor_us', 'center_id')
        released = [{name: row[name] for name in fields} for row in subset]
        actual = [row['key'] for row in load_cache_index(cache, cache_sha)['windows']]
        if len(released) != 4 or actual != released:
            raise ValueError('this release permits GPU evaluation on the four signed windows')
        with GPURehearsal(op, request) as gpu:
"""
measure_here = "        controls = request['controls']\n"
if original_compute.count(measure_here) != 1:
    raise ValueError('the r3 adapter measurement site changed')
original_compute = original_compute.replace(measure_here, "        model = gpu.measure(model)\n" + measure_here)
final = source[:begin] + change + textwrap.indent(original_compute, '    ') + source[end:]
with dst.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(final)
diff = ''.join(difflib.unified_diff(source.splitlines(keepends=True), final.splitlines(keepends=True),
                                   fromfile=old.name, tofile=dst.name))
with (code.parent / 'records' / 'RUN_STAGE_B_R3_TO_R4.diff').open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(diff)
