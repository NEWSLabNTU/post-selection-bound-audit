"""The same, with the variables of a plain shell: the acceptance of the joint step's kind, by hand, in the run of byhand_01."""
from base import *
here = ME / 'byhand_01'
code = here / 'code'
rel = here / 'issue/issue_01/RELEASE.json'
pin = sha(rel.read_bytes())
env = {k: v for k, v in os.environ.items() if not k.startswith('PYTHON')}
p = subprocess.run([sys.executable, '-s', str(code / 'check_records40.py'), str(here / 'root/records_20261006/stage_01')], capture_output=True, cwd=str(here), env=env)
print('by hand: check_records40.py ->', p.returncode, '| made', sorted(x.relative_to(code).as_posix() for x in code.rglob('__pycache__')))
call(rel, pin, '20261008', code)
print('  labels opened', labels(here))
for x in sorted(code.rglob('__pycache__')):
    os.rename(x, here / ('set_aside_' + x.relative_to(code).as_posix().replace('/', '_')))
print('set aside; the same line again')
call(rel, pin, '20261008', code)
