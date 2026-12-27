"""A person looks at the records of the first seed with the acceptance program, without -B. Own copy of the code folder."""
from base import *
import shutil
here = folder('byhand')
code = here / 'code'
shutil.copytree(Q / 'code', code)
rel, pin = release(here, code=code)
call(rel, pin, 'prelabel', code)
call(rel, pin, '20261006', code)
p = subprocess.run([sys.executable, '-s', str(code / 'check_records40.py'), str(here / 'root/records_20261006/stage_01')], capture_output=True, cwd=str(here))
print('by hand: check_records40.py ->', p.returncode, '| made', sorted(x.relative_to(code).as_posix() for x in code.rglob('__pycache__')))
call(rel, pin, '20261007', code)
print('  labels opened', labels(here))
for x in sorted(code.rglob('__pycache__')):
    os.rename(x, here / ('set_aside_' + x.relative_to(code).as_posix().replace('/', '_')))
print('set aside; the same line again')
call(rel, pin, '20261007', code)
