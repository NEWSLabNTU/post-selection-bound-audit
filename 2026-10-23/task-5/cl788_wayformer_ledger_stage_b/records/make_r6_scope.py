"""Derive frozen r6 entry points from the r5 bytes without touching science routines."""
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path


task = Path(__file__).resolve().parents[1]
root = task.parent
code = task / 'code'


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError('frozen r5 source no longer matches the one intended edit')
    return text.replace(old, new)


def new_file(path, text):
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)


def diff(before, after, old_name, new_name):
    return ''.join(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True), old_name, new_name))


manifest = task / 'SHA256SUMS_CL788_CODE_r5.txt'
raw = manifest.read_bytes()
old_sha = sha256(raw).hexdigest()
want = '5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a'
print('r5 manifest SHA-256', 'observed='+old_sha, 'expected='+want)
if old_sha != want:
    raise ValueError('base r5 manifest changed')
for line in raw.decode().splitlines():
    expected, name = line.split('  ', 1)
    if sha256((root / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f'base r5 file changed: {name}')

old_scope = """        if int(request['seed']) != 20261007:
            raise ValueError('this release permits GPU evaluation of seed 20261007')
        subset = json_verified(request['subset'], bindings['dev']['rehearsal_sha256'])
        fields = ('recording_id', 'anchor_us', 'center_id')
        released = [{name: row[name] for name in fields} for row in subset]
        actual = [row['key'] for row in load_cache_index(cache, cache_sha)['windows']]
        if len(released) != 4 or actual != released:
            raise ValueError('this release permits GPU evaluation on the four signed windows')
"""
run = (code / 'run_stage_b_r5.py').read_text(encoding='utf-8')
run6 = replace_once(run, 'from production_ledger_r5 import write_packing\n',
                    'from production_ledger_r6 import write_packing\nfrom r6_scope import require_gpu_scope\n')
run6 = replace_once(run6, old_scope, '        require_gpu_scope(request, bindings, cache_sha, load_cache_index(cache, cache_sha))\n')
writer = (code / 'production_ledger_r5.py').read_text(encoding='utf-8')
writer6 = replace_once(writer, 'from controls_r5 import read_bound_controls\n',
                       'from controls_r5 import read_bound_controls\nfrom r6_scope import control_windows\n')
writer6 = replace_once(writer6, "    raw, _, permutation_hold = read_bound_controls(controls, cache_sha, adapter.identity, index['windows'])\n",
                       "    selected = control_windows(controls, index['windows'])\n    raw, _, permutation_hold = read_bound_controls(controls, cache_sha, adapter.identity, selected)\n")
for path, data in (('run_stage_b_r6.py', run6), ('production_ledger_r6.py', writer6)):
    compile(data, path, 'exec')
    new_file(code / path, data)

new_scope = (code / 'r6_scope.py').read_text(encoding='utf-8')
new_file(task / 'records/RUN_STAGE_B_R5_TO_R6.diff',
         diff(run, run6, 'run_stage_b_r5.py', 'run_stage_b_r6.py') +
         diff(writer, writer6, 'production_ledger_r5.py', 'production_ledger_r6.py') +
         diff('', new_scope, '/dev/null', 'r6_scope.py'))
new_names = ['run_stage_b_r6.py', 'production_ledger_r6.py', 'r6_scope.py', 'test_full_scope_r6.py']
lines = []
for name in new_names:
    path = code / name
    lines.append(f'{sha256(path.read_bytes()).hexdigest()}  {path.relative_to(root).as_posix()}\n')
output = task / 'SHA256SUMS_CL788_CODE_r6.txt'
new_file(output, raw.decode() + ''.join(lines))
print('r6 manifest SHA-256', sha256(output.read_bytes()).hexdigest(), 'members', len(output.read_text().splitlines()))
for line in lines:
    print(line.rstrip())
