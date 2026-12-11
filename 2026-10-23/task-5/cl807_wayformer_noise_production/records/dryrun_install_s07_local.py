"""Local dry run of install_s07_roots_142.sh's Python part on the built archives (stand-in roots in a temporary folder).
Replaces only: the two root paths, the volume path, and the 1 TB reserve (the PC has less free space). Prints the
install output; removes the temporary folder at the end.
usage: python -B dryrun_install_s07_local.py WORK_PARENT
"""
from pathlib import Path
import re
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
script = (HERE / 'install_s07_roots_142.sh').read_text(encoding='utf-8')
code = re.search(r"<<'CL807_PY'\n(.*?)\nCL807_PY", script, re.S).group(1)
base = Path(tempfile.mkdtemp(prefix='s07_install_dryrun_', dir=sys.argv[1])).resolve()
try:
    roots = [base / 's07_gates_r1', base / 's07_shard_test_r1']
    for r in roots:
        (r / 'inbox').mkdir(parents=True)
        for name in ('s07gates.tar.gz', 's07tools.tar.gz'):
            shutil.copyfile(HERE / 'package_s07_gates_r1' / name, r / 'inbox' / name)
    replaced = code
    for old, new in (("Path('/tmp3/thsxw_wf/cl807/s07_gates_r1')", f'Path({str(roots[0])!r})'),
                     ("Path('/tmp3/thsxw_wf/cl807/s07_shard_test_r1')", f'Path({str(roots[1])!r})'),
                     ("Path('/tmp3')", f'Path({str(base)!r})'),
                     ('reserve = 10**12', 'reserve = 0')):
        n = replaced.count(old)
        if n < 1:
            raise SystemExit(f'stand-in replacement not found: {old}')
        replaced = replaced.replace(old, new)
    exec(compile(replaced, 'install_s07_roots_142.sh[python]', 'exec'), {'__name__': '__main__'})
    print('DRYRUN files', sum(1 for _ in base.rglob('*') if _.is_file()))
    print('DRYRUN RESULT PASS')
finally:
    shutil.rmtree(base)
