"""Supersedes check_partition.py, which is kept unchanged (note 02 r2 B, supplement 01 item 1).

Why, from diag_partition_rehearsal.py's raw output, written before this runs and before any seed-08 partition is read:
runtime_at_launch is recorded before torch is imported, so it has no torch / cuda / cudnn keys; the same launch record
holds those three in adapter_env.identity.  Change: those three are taken from there.  The expected values, from gate V's
runtime, are the same; still three items; numpy, python and tools_sha256 stay where they were.  The diff is printed.

usage: check_partition_02.py SEED METHOD A      as check_partition.py
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'check_partition.py').read_text(encoding='utf-8')
a = """for key in ('numpy', 'python', 'tools_sha256', 'torch', 'cuda', 'cudnn'):
    check('launch runtime ' + key, L['runtime_at_launch'][key], v['bindings']['runtime'][key])
"""
b = """for key in ('numpy', 'python', 'tools_sha256', 'torch', 'cuda', 'cudnn'):
    src = L['adapter_env']['identity'] if key in ('torch', 'cuda', 'cudnn') else L['runtime_at_launch']
    check('launch runtime ' + key, src[key], v['bindings']['runtime'][key])
"""
if old.count(a) != 1:
    sys.exit('STOP: change does not apply exactly once')
new = old.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'check_partition.py',
                                           'check_partition.py as amended by _02', n=0))
sys.stdout.flush()
exec(compile(new, 'check_partition.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'check_partition.py')})
