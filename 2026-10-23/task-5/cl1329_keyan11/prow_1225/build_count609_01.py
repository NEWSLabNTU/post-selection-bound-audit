"""Write l241/count609_01.sh: count609_01.py embedded verbatim as a heredoc (research 11, 2026-12-25).
The shell part prints the host and time, runs the counter on research 11's cores at nice 19 with the production
interpreter, and prints the time again.  Nothing is written on 241.  New file only.
usage: python -I -B build_count609_01.py"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
py = (HERE / 'count609_01.py').read_text(encoding='utf-8')
assert 'PYEOF' not in py and '\r' not in py
ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
sh = f"""# NDPNet WOMD T1, main board note d814078a item 2: non-finite N6_threshold of seed 20261008 by kind and by fold.
# Coordinator 12-25: read only {ROOT}/restricted/20261008/actions.jsonl, counts only, no per-window value, no truth,
# nothing written in the original root.  Embedded program: count609_01.py sha256 {hashlib.sha256(py.encode()).hexdigest()}
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - "{ROOT}/restricted/20261008/actions.jsonl" "{ROOT}" <<'PYEOF'
{py}PYEOF
echo "RC $?"
date '+DATE %F %T %z'
"""
p = HERE / 'l241' / 'count609_01.sh'
with open(p, 'x', encoding='utf-8', newline='\n') as f:
    f.write(sh)
print('WROTE', p.name, hashlib.sha256(p.read_bytes()).hexdigest())
