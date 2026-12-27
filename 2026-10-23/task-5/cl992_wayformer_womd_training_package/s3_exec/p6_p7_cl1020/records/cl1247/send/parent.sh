set -eu
date -Is
python3 -I -B -S - <<'PY'
from pathlib import Path
import stat
p=Path('/home/thsxw/wf_p7_cl1020/sets')
assert p.parent.resolve()==p.parent and p.parent.is_dir()
p.mkdir(mode=0o700)
assert p.resolve()==p and stat.S_IMODE(p.stat().st_mode)==0o700
print('CREATED',p,'0700')
PY
date -Is
